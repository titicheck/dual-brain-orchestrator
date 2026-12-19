#!/usr/bin/env python3
"""Antigravity Living Memory Window synchronization CLI for Orchestrator."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys
import tempfile
import time
from typing import Any, NoReturn

MAX_PAGE_BYTES = 40000
MAX_PAGE_LINES = 750
MESSAGE_HEADER_RE = re.compile(
    r"^\[Message\][ \t]+timestamp=\S+[ \t]+sender=(\S+)[ \t]+priority=\S+[ \t]+content=(.*)$",
    re.DOTALL,
)
SUBAGENT_USER_PREFIXES = (
    "[swarm]",
    "[board]",
    "[EXECUTION SUBAGENT — SINGLE PHASE]",
)
_STATE_REQUIRED_KEYS = frozenset(
    {
        "bound_subagent_id",
        "execution_subagent_ids",
        "retired_subagent_max_step",
        "pending_sync",
    }
)


class CliError(Exception):
    """Structured CLI error mapped to deterministic exit codes."""

    def __init__(self, exit_code: int, message: str) -> None:
        super().__init__(message)
        self.exit_code = exit_code


class CliArgumentParser(argparse.ArgumentParser):
    """ArgumentParser subclass overriding parser error exit code from 2 to 1."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault("allow_abbrev", False)
        super().__init__(*args, **kwargs)

    def error(self, message: str) -> NoReturn:
        sys.stderr.write(f"error: {message}\n")
        raise SystemExit(1)


def normalize_lf(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _retry_on_permission_error(
    fn: Any, attempts: int = 3, delay_s: float = 0.015
) -> Any:
    for idx in range(attempts):
        try:
            return fn()
        except PermissionError:
            if idx + 1 >= attempts:
                raise
            time.sleep(delay_s)


def _is_strict_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def default_state() -> dict[str, Any]:
    return {
        "bound_subagent_id": None,
        "execution_subagent_ids": [],
        "retired_subagent_max_step": {},
        "pending_sync": None,
    }


def _validate_pending_sync(pending: Any) -> dict[str, Any] | None:
    if pending is None:
        return None
    if not isinstance(pending, dict):
        raise CliError(1, "invalid state.json: pending_sync must be an object or null")
    for key in pending:
        if key != "synced_through":
            raise CliError(1, f"invalid state.json: unexpected pending_sync key {key!r}")
    if "synced_through" not in pending:
        raise CliError(1, "invalid state.json: missing pending_sync.synced_through")
    if not _is_strict_int(pending["synced_through"]) or pending["synced_through"] < -1:
        raise CliError(1, "invalid state.json: invalid pending_sync.synced_through")
    return {"synced_through": pending["synced_through"]}


def validate_state(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise CliError(1, "invalid state.json: root must be a JSON object")
    for key in data:
        if key not in _STATE_REQUIRED_KEYS:
            raise CliError(1, f"invalid state.json: unexpected key {key!r}")
    for key in _STATE_REQUIRED_KEYS:
        if key not in data:
            raise CliError(1, f"invalid state.json: missing key {key!r}")

    bid = data["bound_subagent_id"]
    if bid is not None and (not isinstance(bid, str) or not bid.strip()):
        raise CliError(1, "invalid state.json: bound_subagent_id must be non-empty str or null")

    exec_ids = data["execution_subagent_ids"]
    if not isinstance(exec_ids, list) or not all(isinstance(x, str) and x.strip() for x in exec_ids):
        raise CliError(1, "invalid state.json: execution_subagent_ids must be list[non-empty str]")

    retired = data["retired_subagent_max_step"]
    if not isinstance(retired, dict) or not all(
        isinstance(k, str) and k.strip() and _is_strict_int(v) and v >= -1
        for k, v in retired.items()
    ):
        raise CliError(1, "invalid state.json: invalid retired_subagent_max_step")

    if bid is not None and bid not in exec_ids:
        raise CliError(
            1, "invalid state.json: bound_subagent_id must appear in execution_subagent_ids"
        )

    pending = _validate_pending_sync(data["pending_sync"])
    return {
        "bound_subagent_id": bid,
        "execution_subagent_ids": list(exec_ids),
        "retired_subagent_max_step": dict(retired),
        "pending_sync": pending,
    }


def load_state_if_exists(state_path: pathlib.Path) -> tuple[bool, dict[str, Any]]:
    if not state_path.exists():
        return False, default_state()
    try:
        raw = _retry_on_permission_error(
            lambda: state_path.read_text(encoding="utf-8")
        )
        data = json.loads(raw)
    except OSError as exc:
        raise CliError(2, f"unable to read state.json: {exc}") from exc
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
        raise CliError(1, f"corrupt state.json: {exc}") from exc
    return True, validate_state(data)


def atomic_write_text(path: pathlib.Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp_", suffix=".tmp")
    tmp_path = pathlib.Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(content.encode("utf-8"))
        _retry_on_permission_error(lambda: os.replace(tmp_path, path))
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


def write_state(state_path: pathlib.Path, state: dict[str, Any]) -> None:
    atomic_write_text(state_path, json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def clear_stale_pages(
    pages_dir: pathlib.Path, keep: frozenset[str] = frozenset()
) -> None:
    if pages_dir.is_dir():
        for item in pages_dir.glob("page_*.md"):
            if item.is_file() and item.name not in keep:
                _retry_on_permission_error(lambda p=item: p.unlink())


def _require_state_dir(raw: str) -> pathlib.Path:
    if not raw.strip():
        raise CliError(1, "--state-dir must not be empty")
    p = pathlib.Path(raw)
    if p.exists() and not p.is_dir():
        raise CliError(2, f"--state-dir is not a directory: {raw}")
    return p


def fold_jsonl_file(path: pathlib.Path) -> dict[int, tuple[int, dict[str, Any]]]:
    """Read and fold an append-only Antigravity JSONL log by step_index."""
    try:
        raw_bytes = _retry_on_permission_error(path.read_bytes)
    except OSError as exc:
        raise CliError(2, f"unable to read log {path}: {exc}") from exc

    raw_lines = raw_bytes.splitlines(keepends=True)

    folded: dict[int, tuple[int, dict[str, Any]]] = {}
    folded_keys: list[int] = []
    for line_idx, raw_line in enumerate(raw_lines):
        is_unterminated_eof = (
            line_idx == len(raw_lines) - 1
            and not raw_line.endswith((b"\n", b"\r"))
        )
        try:
            line = raw_line.decode("utf-8")
        except UnicodeDecodeError as exc:
            if is_unterminated_eof:
                break
            raise CliError(2, f"invalid UTF-8 in {path}: {exc}") from exc

        stripped = line.strip()
        if not stripped:
            continue
        try:
            record = json.loads(stripped)
        except (json.JSONDecodeError, ValueError, RecursionError) as exc:
            if is_unterminated_eof and isinstance(exc, json.JSONDecodeError):
                break
            raise CliError(
                2, f"corrupt JSONL in {path} line {line_idx + 1}: {exc}"
            ) from exc

        if not isinstance(record, dict):
            raise CliError(2, f"non-object JSONL record at line {line_idx}")

        step_index = record.get("step_index")
        if not _is_strict_int(step_index) or step_index < 0:
            raise CliError(2, f"invalid step_index at line {line_idx}: {step_index!r}")

        rec_type = record.get("type")
        if not isinstance(rec_type, str):
            raise CliError(2, f"missing or non-string type at line {line_idx}")

        trunc = record.get("truncated_fields")
        if trunc is not None and not isinstance(trunc, list):
            raise CliError(2, f"non-list truncated_fields at line {line_idx}")

        while folded_keys and folded_keys[-1] >= step_index:
            del folded[folded_keys.pop()]
        folded[step_index] = (line_idx, record)
        folded_keys.append(step_index)

    return folded


def _clean_additional_metadata(body: str) -> str:
    kept = [
        line
        for line in body.split("\n")
        if not line.strip().startswith("The current local time is:")
    ]
    return "\n".join(kept).strip()


_OUTER_ENVELOPE_TAGS = ("<USER_SETTINGS_CHANGE>", "<ADDITIONAL_METADATA>")
_CLOSE_TO_OPEN_TAG = {f"</{tag[1:]}": tag for tag in _OUTER_ENVELOPE_TAGS}
_EXTRACTABLE_TYPES = frozenset(
    {
        "CHECKPOINT",
        "USER_INPUT",
        "PLANNER_RESPONSE",
        "SYSTEM_MESSAGE",
        "EPHEMERAL_MESSAGE",
    }
)


def _pop_leading_envelope(lines: list[str], start: int, end: int) -> tuple[int, str] | None:
    first_idx = start
    while first_idx < end and lines[first_idx].strip(" \t") == "":
        first_idx += 1
    if first_idx >= end:
        return None
    open_tag = lines[first_idx].strip(" \t")
    if open_tag not in _OUTER_ENVELOPE_TAGS:
        return None
    close_tag = f"</{open_tag[1:]}"
    depth = 1
    for i in range(first_idx + 1, end):
        tok = lines[i].strip(" \t")
        if tok == open_tag:
            depth += 1
        elif tok == close_tag:
            depth -= 1
            if depth == 0:
                inner = "\n".join(lines[first_idx + 1 : i])
                cleaned = (
                    _clean_additional_metadata(inner)
                    if open_tag == "<ADDITIONAL_METADATA>"
                    else ""
                )
                return i + 1, cleaned
    return None


def _pop_trailing_envelope(lines: list[str], start: int, end: int) -> tuple[int, str] | None:
    last_idx = end - 1
    while last_idx >= start and lines[last_idx].strip(" \t") == "":
        last_idx -= 1
    if last_idx < start:
        return None
    close_tag = lines[last_idx].strip(" \t")
    open_tag = _CLOSE_TO_OPEN_TAG.get(close_tag)
    if open_tag is None:
        return None
    depth = 1
    for i in range(last_idx - 1, start - 1, -1):
        tok = lines[i].strip(" \t")
        if tok == close_tag:
            depth += 1
        elif tok == open_tag:
            depth -= 1
            if depth == 0:
                inner = "\n".join(lines[i + 1 : last_idx])
                cleaned = (
                    _clean_additional_metadata(inner)
                    if open_tag == "<ADDITIONAL_METADATA>"
                    else ""
                )
                return i, cleaned
    return None


def extract_user_input(raw_content: str, *, include_metadata: bool = True) -> str:
    """Strip outer envelopes structurally while preserving non-timestamp metadata."""
    lines = normalize_lf(raw_content).split("\n")
    start, end = 0, len(lines)
    leading_meta: list[str] = []
    trailing_meta_rev: list[str] = []

    while (popped := _pop_leading_envelope(lines, start, end)) is not None:
        start, cleaned = popped
        if cleaned:
            leading_meta.append(cleaned)

    while (popped := _pop_trailing_envelope(lines, start, end)) is not None:
        end, cleaned = popped
        if cleaned:
            trailing_meta_rev.append(cleaned)

    core = "\n".join(lines[start:end]).strip()
    if core.startswith("<USER_REQUEST>") and core.endswith("</USER_REQUEST>"):
        core = core[len("<USER_REQUEST>") : -len("</USER_REQUEST>")].strip()

    if not include_metadata:
        return core

    parts = [p for p in [core, *leading_meta, *reversed(trailing_meta_rev)] if p]
    return "\n\n".join(parts)


def _extract_outer_system_message_body(raw_content: str) -> tuple[str, str]:
    """Return (kind, candidate) for outermost SYSTEM_MESSAGE envelopes."""
    s = normalize_lf(raw_content).lstrip(" \t\n")
    if s.startswith("[Message] "):
        return "message", s
    if s.startswith("<SYSTEM_MESSAGE>\n"):
        candidate = s[len("<SYSTEM_MESSAGE>\n") :]
    elif s.startswith("The following is a <SYSTEM_MESSAGE>"):
        lines = s.split("\n")
        i = 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        if (
            i < len(lines)
            and lines[i].rstrip(" \t") == "<SYSTEM_MESSAGE>"
            and i + 1 < len(lines)
        ):
            candidate = "\n".join(lines[i + 1 :])
        else:
            return "", ""
    else:
        return "", ""

    if candidate.startswith("[Message] "):
        return "message", candidate
    return "headerless", candidate


def classify_origin(folded: dict[int, tuple[int, dict[str, Any]]]) -> str:
    """Classify session origin from folded records: TRUNK, SUBAGENT, or UNKNOWN."""
    if not folded:
        return "UNKNOWN"

    has_unexpanded_trunc_sys = False
    for _, rec in folded.values():
        if rec.get("type") != "SYSTEM_MESSAGE":
            continue
        is_trunc = "content" in (rec.get("truncated_fields") or [])
        raw = rec.get("content")
        if not isinstance(raw, str):
            if is_trunc:
                has_unexpanded_trunc_sys = True
            continue
        kind, candidate = _extract_outer_system_message_body(raw)
        if (
            kind == "headerless"
            and candidate.startswith("You are @")
            and "Everything before this turn is @" in candidate
        ):
            return "SUBAGENT"
        if is_trunc and kind != "message":
            has_unexpanded_trunc_sys = True

    _, rec = folded[min(folded)]
    if rec.get("type") != "USER_INPUT":
        return "SUBAGENT"
    if rec.get("source") not in (None, "USER_EXPLICIT"):
        return "SUBAGENT"
    content = rec.get("content")
    if not isinstance(content, str):
        return "UNKNOWN"
    extracted = extract_user_input(content, include_metadata=False).lstrip()
    is_first_trunc = "content" in (rec.get("truncated_fields") or [])
    if is_first_trunc and extracted.startswith("<USER_REQUEST>"):
        extracted = extracted[len("<USER_REQUEST>") :].lstrip()
    if any(extracted.startswith(prefix) for prefix in SUBAGENT_USER_PREFIXES):
        return "SUBAGENT"
    if is_first_trunc or has_unexpanded_trunc_sys:
        return "UNKNOWN"
    return "TRUNK"


def _created_at_compatible(primary: dict[str, Any], companion: dict[str, Any]) -> bool:
    p_ts = primary.get("created_at")
    c_ts = companion.get("created_at")
    if p_ts is None and c_ts is None:
        return True
    return (
        isinstance(p_ts, str)
        and isinstance(c_ts, str)
        and bool(p_ts.strip())
        and p_ts == c_ts
    )


def _origin_expansion_steps(
    folded: dict[int, tuple[int, dict[str, Any]]],
) -> set[int]:
    steps: set[int] = set()
    first_step = min(folded)
    first_rec = folded[first_step][1]
    if first_rec.get("type") == "USER_INPUT" and "content" in (
        first_rec.get("truncated_fields") or []
    ):
        steps.add(first_step)
    for step_idx, (_, rec) in folded.items():
        if rec.get("type") != "SYSTEM_MESSAGE":
            continue
        if "content" not in (rec.get("truncated_fields") or []):
            continue
        raw = rec.get("content")
        if (
            not isinstance(raw, str)
            or _extract_outer_system_message_body(raw)[0] != "message"
        ):
            steps.add(step_idx)
    return steps


def expand_with_companion(
    folded: dict[int, tuple[int, dict[str, Any]]],
    companion_path: pathlib.Path,
    min_step: int,
    extra_steps: set[int] | None = None,
) -> dict[int, tuple[int, dict[str, Any]]]:
    """Expand truncated extractable content from folded companion full-log."""
    candidate_steps = {
        step_idx
        for step_idx, (_, rec) in folded.items()
        if (step_idx >= min_step or (extra_steps and step_idx in extra_steps))
        and rec["type"] in _EXTRACTABLE_TYPES
        and "content" in (rec.get("truncated_fields") or [])
    }
    if not candidate_steps or not companion_path.is_file():
        return folded

    comp_folded = fold_jsonl_file(companion_path)
    expanded = dict(folded)

    for step_idx in candidate_steps:
        line_idx, rec = folded[step_idx]
        cand = comp_folded.get(step_idx)
        if (
            cand is None
            or cand[1]["type"] != rec["type"]
            or "content" in (cand[1].get("truncated_fields") or [])
            or not _created_at_compatible(rec, cand[1])
        ):
            continue
        comp_content = cand[1].get("content")
        if isinstance(comp_content, str) and comp_content.strip():
            copied = dict(rec)
            copied["content"] = comp_content
            tf = [f for f in (copied.get("truncated_fields") or []) if f != "content"]
            if tf:
                copied["truncated_fields"] = tf
            else:
                copied.pop("truncated_fields", None)
            expanded[step_idx] = (line_idx, copied)

    return expanded


def extract_system_report(
    raw_content: str,
    step_idx: int,
    state: dict[str, Any],
) -> str:
    """Strictly parse only outermost Antigravity [Message] headers and quarantine retired senders."""
    kind, candidate = _extract_outer_system_message_body(raw_content)
    if kind != "message":
        return ""

    match = MESSAGE_HEADER_RE.match(candidate)
    if not match:
        return ""
    sender, raw_body = match.group(1), match.group(2)
    if sender not in state["execution_subagent_ids"]:
        return ""
    if sender != state["bound_subagent_id"]:
        max_allowed = state["retired_subagent_max_step"].get(sender, -1)
        if step_idx > max_allowed:
            return ""

    cleaned = raw_body.rstrip()
    cleaned = cleaned.removesuffix("</SYSTEM_MESSAGE>")
    cleaned = cleaned.strip()
    if not cleaned:
        return ""

    open_idx = cleaned.find("<report>")
    close_idx = cleaned.rfind("</report>")
    if open_idx != -1 and close_idx > open_idx:
        return cleaned[open_idx : close_idx + len("</report>")]
    return cleaned


def render_page(page_num: int, chunks: list[str]) -> str:
    header = f"# Living Memory Window — Page {page_num:03d}\n\n"
    return header + "\n\n---\n\n".join(chunks) + "\n"


def _page_fits(page_num: int, chunks: list[str]) -> bool:
    if sum(len(chunk) for chunk in chunks) >= MAX_PAGE_BYTES:
        return False
    rendered = render_page(page_num, chunks)
    return (
        len(rendered.encode("utf-8")) < MAX_PAGE_BYTES
        and (rendered.count("\n") + 1) <= MAX_PAGE_LINES
    )


def _max_fitting_line_end(
    page_num: int, heading: str, lines: list[str], start: int
) -> int:
    hi = start
    running_chars = len(heading)
    limit_lines = min(len(lines), start + MAX_PAGE_LINES)
    while hi < limit_lines:
        running_chars += len(lines[hi]) + (1 if hi > start else 0)
        if running_chars >= MAX_PAGE_BYTES:
            break
        hi += 1

    lo, best = start + 1, start
    while lo <= hi:
        mid = (lo + hi) // 2
        candidate = heading + "\n".join(lines[start:mid])
        if _page_fits(page_num, [candidate]):
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def _max_fitting_char_end(
    page_num: int, heading: str, line: str, start: int
) -> int:
    base_bytes = len(render_page(page_num, [heading]).encode("utf-8"))
    max_body_bytes = MAX_PAGE_BYTES - 1 - base_bytes
    if max_body_bytes <= 0:
        return min(len(line), start + 1)
    lo = start + 1
    hi = min(len(line), start + max_body_bytes)
    if len(line[start:hi].encode("utf-8")) <= max_body_bytes:
        return hi
    best = start
    while lo <= hi:
        mid = (lo + hi) // 2
        if len(line[start:mid].encode("utf-8")) <= max_body_bytes:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return max(min(len(line), start + 1), best)


def paginate_blocks(blocks: list[tuple[int, str, str]]) -> list[str]:
    """Render blocks into LF UTF-8 pages under both byte and line caps."""
    if not blocks:
        return []
    pages: list[str] = []
    current_chunks: list[str] = []

    for step_idx, role, body in blocks:
        full_chunk = f"## [Step {step_idx}] {role}\n{body}"
        if _page_fits(len(pages) + 1, current_chunks + [full_chunk]):
            current_chunks.append(full_chunk)
            continue

        if current_chunks:
            pages.append(render_page(len(pages) + 1, current_chunks))
            current_chunks = []

            if _page_fits(len(pages) + 1, [full_chunk]):
                current_chunks = [full_chunk]
                continue

        lines = body.split("\n")
        pos = 0
        char_pos = 0
        is_cont = False
        while pos < len(lines):
            pnum = len(pages) + 1
            cont_suffix = " (cont.)" if is_cont else ""
            heading = f"## [Step {step_idx}] {role}{cont_suffix}\n"
            if char_pos > 0:
                line = lines[pos]
                if len(line) - char_pos >= MAX_PAGE_BYTES:
                    end = pos
                else:
                    lines[pos] = line[char_pos:]
                    char_pos = 0
                    end = _max_fitting_line_end(pnum, heading, lines, pos)
            else:
                end = _max_fitting_line_end(pnum, heading, lines, pos)

            if end > pos:
                piece = heading + "\n".join(lines[pos:end])
                pos = end
                char_pos = 0
            else:
                split_end = _max_fitting_char_end(
                    pnum, heading, lines[pos], char_pos
                )
                piece = heading + lines[pos][char_pos:split_end]
                if split_end < len(lines[pos]):
                    char_pos = split_end
                else:
                    pos += 1
                    char_pos = 0

            if pos < len(lines):
                pages.append(render_page(pnum, [piece]))
                is_cont = True
            else:
                current_chunks = [piece]

    if current_chunks:
        pages.append(render_page(len(pages) + 1, current_chunks))
    return pages


def _extract_blocks(
    expanded: dict[int, tuple[int, dict[str, Any]]],
    window_start: int,
    state: dict[str, Any],
) -> list[tuple[int, str, str]]:
    blocks: list[tuple[int, str, str]] = []
    for step_idx in sorted(expanded):
        if step_idx < window_start:
            continue
        rec = expanded[step_idx][1]
        rec_type = rec["type"]
        raw = rec.get("content")
        if rec_type == "CHECKPOINT" and isinstance(raw, str):
            text = normalize_lf(raw).strip()
            if text:
                blocks.append((step_idx, "Checkpoint Summary", text))
        elif rec_type == "USER_INPUT" and isinstance(raw, str):
            text = extract_user_input(raw)
            if text:
                blocks.append((step_idx, "User", text))
        elif rec_type == "PLANNER_RESPONSE" and isinstance(raw, str):
            text = normalize_lf(raw).strip()
            if text:
                blocks.append((step_idx, "Planner", text))
        elif rec_type in ("SYSTEM_MESSAGE", "EPHEMERAL_MESSAGE") and isinstance(
            raw, str
        ):
            text = extract_system_report(raw, step_idx, state)
            if text:
                blocks.append((step_idx, "Execution Report", text))
    return blocks


def _emit_action(
    action: str,
    checkpoint_step: int,
    synced_through: int,
    pages: list[str],
) -> None:
    payload = {
        "action": action,
        "checkpoint_step": checkpoint_step,
        "synced_through": synced_through,
        "pages": pages,
    }
    print(json.dumps(payload, ensure_ascii=False))


def _load_and_classify_origin(
    raw_transcript: str, *, expand_window: bool = False
) -> tuple[str, dict[int, tuple[int, dict[str, Any]]], int, int]:
    transcript_path = pathlib.Path(raw_transcript)
    if not raw_transcript.strip() or not transcript_path.is_file():
        raise CliError(2, f"missing transcript file: {raw_transcript}")
    folded = fold_jsonl_file(transcript_path)
    if not folded:
        return "UNKNOWN", {}, -1, -1
    max_folded_step = max(folded)
    latest_ckpt = (
        max(
            (idx for idx, (_, rec) in folded.items() if rec["type"] == "CHECKPOINT"),
            default=-1,
        )
        if expand_window
        else -1
    )
    min_step = max(0, latest_ckpt) if expand_window else max_folded_step + 1
    expanded = expand_with_companion(
        folded,
        transcript_path.with_name("transcript_full.jsonl"),
        min_step=min_step,
        extra_steps=_origin_expansion_steps(folded),
    )
    return classify_origin(expanded), expanded, latest_ckpt, max_folded_step


def cmd_check_origin(args: argparse.Namespace) -> int:
    origin, *_ = _load_and_classify_origin(args.transcript, expand_window=False)
    print(json.dumps({"origin": origin}))
    return 0


def cmd_sync(args: argparse.Namespace) -> int:
    state_dir = _require_state_dir(args.state_dir)
    origin, expanded, latest_ckpt, max_folded_step = _load_and_classify_origin(
        args.transcript, expand_window=True
    )
    if origin != "TRUNK":
        _emit_action("SKIP_SUBAGENT_SESSION", -1, -1, [])
        return 0

    state_path = state_dir / "state.json"
    _, state = load_state_if_exists(state_path)
    window_start = max(0, latest_ckpt)

    pages_dir = state_dir / "pages"
    blocks = _extract_blocks(expanded, window_start, state)
    rendered_pages = paginate_blocks(blocks)

    page_names: list[str] = []
    page_paths: list[str] = []
    for page_num, rendered in enumerate(rendered_pages, start=1):
        page_name = f"page_{page_num:03d}.md"
        page_file = (pages_dir / page_name).resolve()
        atomic_write_text(page_file, rendered)
        page_names.append(page_name)
        page_paths.append(str(page_file))

    state["pending_sync"] = {"synced_through": max_folded_step}
    write_state(state_path, state)
    clear_stale_pages(pages_dir, keep=frozenset(page_names))
    _emit_action("SPAWN_NEW", latest_ckpt, max_folded_step, page_paths)
    return 0


def cmd_bind(args: argparse.Namespace) -> int:
    subagent_id = args.subagent_id.strip()
    if not subagent_id:
        raise CliError(1, "--subagent-id must be non-empty")
    state_path = _require_state_dir(args.state_dir) / "state.json"
    _, state = load_state_if_exists(state_path)
    if state["pending_sync"] is None:
        raise CliError(1, "bind requires non-null pending_sync in state.json")

    pending = state["pending_sync"]
    prev_id = state["bound_subagent_id"]
    if prev_id is not None and prev_id != subagent_id:
        retired = state["retired_subagent_max_step"]
        retired[prev_id] = max(retired.get(prev_id, -1), pending["synced_through"])

    state["bound_subagent_id"] = subagent_id
    if subagent_id not in state["execution_subagent_ids"]:
        state["execution_subagent_ids"].append(subagent_id)
    state["retired_subagent_max_step"].pop(subagent_id, None)
    state["pending_sync"] = None
    write_state(state_path, state)
    result: dict[str, Any] = {"status": "bound", "subagent_id": subagent_id}
    if prev_id is not None and prev_id != subagent_id:
        result["retired_subagent_id"] = prev_id
    print(json.dumps(result))
    return 0


def cmd_reset(args: argparse.Namespace) -> int:
    state_dir = _require_state_dir(args.state_dir)
    state_path = state_dir / "state.json"
    pages_dir = state_dir / "pages"
    if args.purge:
        if state_path.exists():
            _retry_on_permission_error(state_path.unlink)
    else:
        exists, state = load_state_if_exists(state_path)
        if exists:
            prev_id = state["bound_subagent_id"]
            if prev_id is not None:
                state["retired_subagent_max_step"][prev_id] = -1
            state["bound_subagent_id"] = None
            state["pending_sync"] = None
            write_state(state_path, state)

    clear_stale_pages(pages_dir)
    print(json.dumps({"status": "reset"}))
    return 0


def build_parser() -> CliArgumentParser:
    parser = CliArgumentParser(prog="sync_memory.py")
    subparsers = parser.add_subparsers(
        dest="command", required=True, parser_class=CliArgumentParser
    )

    p_origin = subparsers.add_parser("check-origin")
    p_origin.add_argument("--transcript", required=True)

    p_sync = subparsers.add_parser("sync")
    p_sync.add_argument("--transcript", required=True)
    p_sync.add_argument("--state-dir", required=True)

    p_bind = subparsers.add_parser("bind")
    p_bind.add_argument("--state-dir", required=True)
    p_bind.add_argument("--subagent-id", required=True)

    p_reset = subparsers.add_parser("reset")
    p_reset.add_argument("--state-dir", required=True)
    p_reset.add_argument("--purge", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "check-origin":
            return cmd_check_origin(args)
        if args.command == "sync":
            return cmd_sync(args)
        if args.command == "bind":
            return cmd_bind(args)
        return cmd_reset(args)
    except CliError as exc:
        sys.stderr.write(f"error: {exc}\n")
        return exc.exit_code
    except OSError as exc:
        sys.stderr.write(f"error: I/O error: {exc}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
