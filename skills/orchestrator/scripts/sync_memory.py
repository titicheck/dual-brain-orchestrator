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


def _retry_on_permission_error(fn: Any) -> Any:
    for idx in range(3):
        try:
            return fn()
        except PermissionError:
            if idx + 1 >= 3:
                raise
            time.sleep(0.015)


def _is_strict_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_valid_id(val: Any) -> bool:
    if not isinstance(val, str) or not val or any(ch.isspace() for ch in val):
        return False
    try:
        val.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def _utf8_bytes(text: str) -> bytes:
    return text.encode("utf-8", errors="replace")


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
    if bid is not None and not _is_valid_id(bid):
        raise CliError(
            1,
            "invalid state.json: bound_subagent_id must be a non-empty UTF-8 str without whitespace, or null",
        )

    exec_ids = data["execution_subagent_ids"]
    if not isinstance(exec_ids, list) or not all(_is_valid_id(x) for x in exec_ids):
        raise CliError(
            1,
            "invalid state.json: execution_subagent_ids must be list[non-empty UTF-8 str without whitespace]",
        )
    exec_id_set = set(exec_ids)
    if len(exec_id_set) != len(exec_ids):
        raise CliError(
            1, "invalid state.json: duplicate entries in execution_subagent_ids"
        )

    retired = data["retired_subagent_max_step"]
    if not isinstance(retired, dict) or not all(
        _is_strict_int(v) and v >= -1 for v in retired.values()
    ):
        raise CliError(1, "invalid state.json: invalid retired_subagent_max_step")
    if not retired.keys() <= exec_id_set:
        raise CliError(
            1,
            "invalid state.json: retired_subagent_max_step keys must appear in execution_subagent_ids",
        )

    if bid is not None and bid not in exec_id_set:
        raise CliError(
            1, "invalid state.json: bound_subagent_id must appear in execution_subagent_ids"
        )
    if bid is not None and bid in retired:
        raise CliError(
            1,
            "invalid state.json: bound_subagent_id must not appear in retired_subagent_max_step",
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
        return False, {
            "bound_subagent_id": None,
            "execution_subagent_ids": [],
            "retired_subagent_max_step": {},
            "pending_sync": None,
        }
    try:
        raw = _retry_on_permission_error(
            lambda: state_path.read_text(encoding="utf-8")
        )
        data = json.loads(raw)
    except OSError as exc:
        raise CliError(2, f"unable to read state.json: {exc}") from exc
    except (ValueError, RecursionError) as exc:
        raise CliError(1, f"corrupt state.json: {exc}") from exc
    return True, validate_state(data)


def atomic_write_text(
    path: pathlib.Path, content: str, *, errors: str = "strict"
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp_", suffix=".tmp")
    tmp_path = pathlib.Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(content.encode("utf-8", errors=errors))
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


def _ensure_dir_or_absent(path: pathlib.Path, label: str) -> None:
    if (path.exists() or path.is_symlink()) and not path.is_dir():
        raise CliError(2, f"{label} is not a directory: {path}")


def _require_state_dir(raw: str) -> pathlib.Path:
    if not raw.strip():
        raise CliError(1, "--state-dir must not be empty")
    p = pathlib.Path(raw)
    _ensure_dir_or_absent(p, "--state-dir")
    return p


def fold_jsonl_file(path: pathlib.Path) -> dict[int, dict[str, Any]]:
    """Read and fold an append-only Antigravity JSONL log by step_index."""
    try:
        raw_bytes = _retry_on_permission_error(path.read_bytes)
    except OSError as exc:
        raise CliError(2, f"unable to read log {path}: {exc}") from exc

    raw_lines = raw_bytes.splitlines(keepends=True)

    folded: dict[int, dict[str, Any]] = {}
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
            raise CliError(
                2, f"invalid UTF-8 in {path} line {line_idx + 1}: {exc}"
            ) from exc

        stripped = line.strip(" \t\r\n")
        if not stripped:
            continue
        try:
            record = json.loads(stripped)
        except (ValueError, RecursionError) as exc:
            if is_unterminated_eof and isinstance(exc, json.JSONDecodeError):
                break
            raise CliError(
                2, f"corrupt JSONL in {path} line {line_idx + 1}: {exc}"
            ) from exc

        if not isinstance(record, dict):
            raise CliError(2, f"non-object JSONL record at line {line_idx + 1}")

        step_index = record.get("step_index")
        if not _is_strict_int(step_index) or step_index < 0:
            raise CliError(
                2, f"invalid step_index at line {line_idx + 1}: {step_index!r}"
            )

        rec_type = record.get("type")
        if not isinstance(rec_type, str):
            raise CliError(2, f"missing or non-string type at line {line_idx + 1}")

        trunc = record.get("truncated_fields")
        if trunc is not None and not isinstance(trunc, list):
            raise CliError(2, f"non-list truncated_fields at line {line_idx + 1}")

        while folded_keys and folded_keys[-1] >= step_index:
            del folded[folded_keys.pop()]
        folded[step_index] = record
        folded_keys.append(step_index)

    return folded


_OUTER_ENVELOPE_TAGS = ("<USER_SETTINGS_CHANGE>", "<ADDITIONAL_METADATA>")
_CLOSE_TO_OPEN_TAG = {f"</{tag[1:]}": tag for tag in _OUTER_ENVELOPE_TAGS}


def _pop_envelope(
    lines: list[str], start: int, end: int, *, leading: bool
) -> tuple[int, str] | None:
    if start >= end:
        return None
    if leading:
        idx, step, stop = start, 1, end
        match_tags: Any = _OUTER_ENVELOPE_TAGS
    else:
        idx, step, stop = end - 1, -1, start - 1
        match_tags = _CLOSE_TO_OPEN_TAG

    while idx != stop and lines[idx].strip(" \t") == "":
        idx += step
    if idx == stop:
        return None
    outer_tok = lines[idx].strip(" \t")
    if outer_tok not in match_tags:
        return None
    if leading:
        open_tag, match_opp = outer_tok, f"</{outer_tok[1:]}"
    else:
        open_tag = match_opp = _CLOSE_TO_OPEN_TAG[outer_tok]

    depth = 1
    for i in range(idx + step, stop, step):
        tok = lines[i].strip(" \t")
        if tok == outer_tok:
            depth += 1
        elif tok == match_opp:
            depth -= 1
            if depth == 0:
                lo, hi = (idx + 1, i) if leading else (i + 1, idx)
                cleaned = ""
                if open_tag == "<ADDITIONAL_METADATA>":
                    kept = [
                        line
                        for line in lines[lo:hi]
                        if not line.strip().startswith("The current local time is:")
                    ]
                    cleaned = "\n".join(kept).strip()
                return (i + 1 if leading else i), cleaned
    return None


def extract_user_input(raw_content: str, *, include_metadata: bool = True) -> str:
    """Strip outer envelopes structurally while preserving non-timestamp metadata."""
    lines = normalize_lf(raw_content).split("\n")
    start, end = 0, len(lines)
    leading_meta: list[str] = []
    trailing_meta_rev: list[str] = []

    while (popped := _pop_envelope(lines, start, end, leading=True)) is not None:
        start, cleaned = popped
        if cleaned:
            leading_meta.append(cleaned)

    while (popped := _pop_envelope(lines, start, end, leading=False)) is not None:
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


def _extract_outer_system_message_body(
    raw_content: str,
) -> tuple[re.Match[str] | None, str]:
    """Return (match, headerless) for outermost SYSTEM_MESSAGE envelopes."""
    s = normalize_lf(raw_content).lstrip(" \t\n")
    if s.startswith(("[Message] ", "[Message]\t")):
        match = MESSAGE_HEADER_RE.match(s)
        return (match, "") if match else (None, s)

    lines = s.split("\n")
    if lines[0].rstrip(" \t") == "<SYSTEM_MESSAGE>":
        i = 1
    elif s.startswith("The following is a <SYSTEM_MESSAGE>"):
        i = 1
        while i < len(lines) and not lines[i].strip(" \t"):
            i += 1
        if i >= len(lines) or lines[i].rstrip(" \t") != "<SYSTEM_MESSAGE>":
            return None, ""
        i += 1
    else:
        return None, ""

    candidate = (
        "\n".join(lines[i:])
        .lstrip(" \t\n")
        .rstrip()
        .removesuffix("</SYSTEM_MESSAGE>")
    )
    if not candidate:
        return None, ""
    match = MESSAGE_HEADER_RE.match(candidate)
    return (match, "") if match else (None, candidate)


def classify_origin(folded: dict[int, dict[str, Any]]) -> str:
    """Classify session origin from folded records: TRUNK, SUBAGENT, or UNKNOWN."""
    if not folded:
        return "UNKNOWN"

    has_trunc_origin_sys = False
    for rec in folded.values():
        if rec.get("type") not in ("SYSTEM_MESSAGE", "EPHEMERAL_MESSAGE"):
            continue
        is_trunc = "content" in (rec.get("truncated_fields") or [])
        raw = rec.get("content")
        if not isinstance(raw, str):
            if is_trunc:
                has_trunc_origin_sys = True
            continue
        match, headerless = _extract_outer_system_message_body(raw)
        if (
            headerless.startswith("You are @")
            and "Everything before this turn is @" in headerless
        ):
            return "SUBAGENT"
        if is_trunc and match is None:
            has_trunc_origin_sys = True

    rec = next(iter(folded.values()))
    if rec.get("type") != "USER_INPUT":
        return "SUBAGENT"
    if rec.get("source") not in (None, "USER_EXPLICIT"):
        return "SUBAGENT"
    content = rec.get("content")
    if not isinstance(content, str):
        return "UNKNOWN"
    extracted = extract_user_input(content, include_metadata=False).lstrip()
    is_first_trunc = "content" in (rec.get("truncated_fields") or [])
    if any(extracted.startswith(prefix) for prefix in SUBAGENT_USER_PREFIXES):
        return "SUBAGENT"
    if is_first_trunc or has_trunc_origin_sys:
        return "UNKNOWN"
    return "TRUNK"


def extract_system_report(
    raw_content: str,
    step_idx: int,
    state: dict[str, Any],
    *,
    is_truncated: bool = False,
) -> str:
    """Strictly parse only outermost Antigravity [Message] headers and quarantine retired senders."""
    match, _ = _extract_outer_system_message_body(raw_content)
    if match is None:
        return ""
    sender, raw_body = match.group(1), match.group(2)
    if sender not in state["execution_subagent_ids"]:
        return ""
    if sender != state["bound_subagent_id"]:
        max_allowed = state["retired_subagent_max_step"].get(sender, -1)
        if step_idx > max_allowed:
            return ""
    if is_truncated:
        raise CliError(2, "truncated content in transcript; pass transcript_full.jsonl")

    return raw_body.strip()


def render_page(page_num: int, chunks: list[str]) -> str:
    header = f"# Living Memory Window — Page {page_num:03d}\n\n"
    return header + "\n\n---\n\n".join(chunks) + "\n"


def _page_fits(page_num: int, chunks: list[str]) -> bool:
    if sum(len(chunk) for chunk in chunks) >= MAX_PAGE_BYTES:
        return False
    rendered = render_page(page_num, chunks)
    return (
        len(_utf8_bytes(rendered)) < MAX_PAGE_BYTES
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
    base_bytes = len(_utf8_bytes(render_page(page_num, [heading])))
    max_body_bytes = MAX_PAGE_BYTES - 1 - base_bytes
    if max_body_bytes <= 0:
        return min(len(line), start + 1)
    lo = start + 1
    hi = min(len(line), start + max_body_bytes)
    if len(_utf8_bytes(line[start:hi])) <= max_body_bytes:
        return hi
    best = start
    while lo <= hi:
        mid = (lo + hi) // 2
        if len(_utf8_bytes(line[start:mid])) <= max_body_bytes:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return max(min(len(line), start + 1), best)


def paginate_blocks(blocks: list[tuple[int, str, str]]) -> list[str]:
    """Render blocks into LF UTF-8 pages under both byte and line caps."""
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
    folded: dict[int, dict[str, Any]],
    window_start: int,
    state: dict[str, Any],
) -> list[tuple[int, str, str]]:
    blocks: list[tuple[int, str, str]] = []
    for step_idx, rec in folded.items():
        if step_idx < window_start:
            continue
        rec_type = rec["type"]
        raw = rec.get("content")
        is_trunc = "content" in (rec.get("truncated_fields") or [])
        if rec_type in ("CHECKPOINT", "USER_INPUT", "PLANNER_RESPONSE"):
            if is_trunc:
                raise CliError(
                    2, "truncated content in transcript; pass transcript_full.jsonl"
                )
            if not isinstance(raw, str):
                continue
            if rec_type == "CHECKPOINT":
                role, text = "Checkpoint Summary", normalize_lf(raw).strip()
            elif rec_type == "USER_INPUT":
                role, text = "User", extract_user_input(raw)
            else:
                role, text = "Planner", normalize_lf(raw).strip()
            if text:
                blocks.append((step_idx, role, text))
        elif rec_type in ("SYSTEM_MESSAGE", "EPHEMERAL_MESSAGE") and isinstance(
            raw, str
        ):
            text = extract_system_report(
                raw, step_idx, state, is_truncated=is_trunc
            )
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
    raw_transcript: str,
) -> tuple[str, dict[int, dict[str, Any]]]:
    transcript_path = pathlib.Path(raw_transcript)
    if not raw_transcript.strip() or not transcript_path.is_file():
        raise CliError(2, f"missing transcript file: {raw_transcript}")
    folded = fold_jsonl_file(transcript_path)
    return classify_origin(folded), folded


def cmd_check_origin(args: argparse.Namespace) -> int:
    origin, _ = _load_and_classify_origin(args.transcript)
    print(json.dumps({"origin": origin}))
    return 0


def cmd_sync(args: argparse.Namespace) -> int:
    state_dir = _require_state_dir(args.state_dir)
    origin, folded = _load_and_classify_origin(args.transcript)
    if origin != "TRUNK":
        _emit_action("SKIP_SUBAGENT_SESSION", -1, -1, [])
        return 0

    state_path = state_dir / "state.json"
    _, state = load_state_if_exists(state_path)
    pages_dir = state_dir / "pages"
    _ensure_dir_or_absent(pages_dir, "pages directory")

    max_folded_step = next(reversed(folded))
    latest_ckpt = max(
        (idx for idx, rec in folded.items() if rec["type"] == "CHECKPOINT"),
        default=-1,
    )
    window_start = max(0, latest_ckpt)
    blocks = _extract_blocks(folded, window_start, state)
    rendered_pages = paginate_blocks(blocks)

    page_names: list[str] = []
    page_paths: list[str] = []
    for page_num, rendered in enumerate(rendered_pages, start=1):
        page_name = f"page_{page_num:03d}.md"
        page_file = (pages_dir / page_name).resolve()
        atomic_write_text(page_file, rendered, errors="replace")
        page_names.append(page_name)
        page_paths.append(str(page_file))

    state["pending_sync"] = {"synced_through": max_folded_step}
    write_state(state_path, state)
    clear_stale_pages(pages_dir, keep=frozenset(page_names))
    _emit_action("SPAWN_NEW", latest_ckpt, max_folded_step, page_paths)
    return 0


def cmd_bind(args: argparse.Namespace) -> int:
    subagent_id = args.subagent_id
    if not _is_valid_id(subagent_id):
        raise CliError(
            1, "--subagent-id must be a non-empty UTF-8 str without whitespace"
        )
    state_path = _require_state_dir(args.state_dir) / "state.json"
    _, state = load_state_if_exists(state_path)
    if state["pending_sync"] is None:
        raise CliError(1, "bind requires non-null pending_sync in state.json")
    if subagent_id in state["execution_subagent_ids"]:
        raise CliError(
            1, f"subagent_id {subagent_id!r} was already bound in this session"
        )

    pending = state["pending_sync"]
    prev_id = state["bound_subagent_id"]
    if prev_id is not None:
        state["retired_subagent_max_step"][prev_id] = pending["synced_through"]

    state["bound_subagent_id"] = subagent_id
    state["execution_subagent_ids"].append(subagent_id)
    state["pending_sync"] = None
    write_state(state_path, state)
    result: dict[str, Any] = {"status": "bound", "subagent_id": subagent_id}
    if prev_id is not None:
        result["retired_subagent_id"] = prev_id
    print(json.dumps(result))
    return 0


def cmd_reset(args: argparse.Namespace) -> int:
    state_dir = _require_state_dir(args.state_dir)
    state_path = state_dir / "state.json"
    pages_dir = state_dir / "pages"
    _ensure_dir_or_absent(pages_dir, "pages directory")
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


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = build_parser()
    args = parser.parse_args()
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
