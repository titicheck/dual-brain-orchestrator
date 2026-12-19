from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys
import textwrap
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_MD = REPO_ROOT / "skills" / "orchestrator" / "SKILL.md"
EXECUTION_PROTOCOL_MD = REPO_ROOT / "skills" / "orchestrator" / "references" / "execution-protocol.md"
HARNESSES_MD = REPO_ROOT / "skills" / "orchestrator" / "references" / "harnesses.md"
SYNC_MEMORY_PY = REPO_ROOT / "skills" / "orchestrator" / "scripts" / "sync_memory.py"
PLUGIN_JSON = REPO_ROOT / "plugin.json"
README_MD = REPO_ROOT / "README.md"
README_ZH_MD = REPO_ROOT / "README.zh-CN.md"
SCRIPTS_DIR = SYNC_MEMORY_PY.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import sync_memory  # noqa: E402


def _github_heading_slugs(md_text: str) -> set[str]:
    slugs: set[str] = set()
    seen: dict[str, int] = {}
    in_fence = False
    for line in md_text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^#{1,6}[ \t]+(.+?)[ \t]*#*$", line)
        if not m:
            continue
        title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m.group(1)).replace("`", "").lower().strip()
        base = "".join("-" if ch == " " else ch for ch in title if ch == " " or ch in "-_" or ch.isalnum())
        count = seen.get(base, 0)
        seen[base] = count + 1
        slugs.add(base if count == 0 else f"{base}-{count}")
    return slugs


def _parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.DOTALL)
    if not match:
        raise AssertionError("SKILL.md missing YAML frontmatter")
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, match.group(2)


def _extract_fenced_blocks(text: str) -> list[str]:
    blocks: list[str] = []
    in_fence, lang, buf = False, "", []
    for line in text.splitlines():
        stripped = line.lstrip()
        if not in_fence and stripped.startswith("```"):
            in_fence, lang, buf = True, stripped[3:].strip().lower(), []
        elif in_fence and line.strip() == "```":
            in_fence = False
            if lang in {"", "markdown", "md", "text"}:
                blocks.append("\n".join(buf))
        elif in_fence:
            buf.append(line)
    return blocks


def _is_historical_snapshot(rel: str) -> bool:
    m_res = re.fullmatch(r"docs/research/(\d{2})-.*\.md", rel)
    if m_res and int(m_res.group(1)) <= 15:
        return True
    m_iss = re.fullmatch(r"\.scratch/orchestrator-v1/issues/(\d{2})-.*\.md", rel)
    return bool(m_iss and int(m_iss.group(1)) <= 28)


class PackageContractTests(unittest.TestCase):
    def test_manifest_and_zero_forbidden_bundles(self) -> None:
        self.assertTrue(PLUGIN_JSON.is_file(), "plugin.json must exist at repo root")
        data = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
        self.assertEqual(data.get("name"), "orchestrator")
        self.assertEqual(data.get("version"), "2.1.0")
        self.assertNotIn("skills", data)
        self.assertLessEqual(set(data.keys()), {"name", "version", "description", "repository"})
        self.assertIsInstance(data.get("description"), str)
        self.assertTrue(data["description"].strip())
        self.assertTrue(SKILL_MD.is_file(), "skills/orchestrator/SKILL.md must exist")
        for rel in ("rules", "hooks", "hooks.json", "mcp_config.json", ".claude-plugin", ".codex-plugin"):
            self.assertFalse((REPO_ROOT / rel).exists(), f"Forbidden top-level path exists: {rel}")

    def test_skill_frontmatter_and_non_spontaneous_triggers(self) -> None:
        meta, _ = _parse_frontmatter(SKILL_MD.read_text(encoding="utf-8"))
        self.assertEqual(meta.get("name"), "orchestrator")
        self.assertNotIn("disable-model-invocation", meta)
        desc = meta.get("description", "")
        self.assertNotIn("names orchestrator", desc.lower())
        for token in ("AGENTS.md", "/orchestrator", "Approve-First", "bound_subagent_id"):
            self.assertIn(token, desc)

    def test_repo_hygiene_and_relative_markdown_links(self) -> None:
        cjk_re = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")
        link_re = re.compile(r"\[[^\]]+\]\(([^)#\s]+)?(?:#([^)\s]+))?\)")
        zh_switcher = "[\u7b80\u4f53\u4e2d\u6587](README.zh-CN.md)"
        slug_cache: dict[pathlib.Path, set[str]] = {}
        files = subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "ls-files", "--others", "--cached", "--exclude-standard"],
            text=True,
            encoding="utf-8",
        ).splitlines()
        for rel in files:
            p = REPO_ROOT / rel
            if not p.is_file():
                continue
            raw = p.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM detected in {rel}")
            self.assertNotIn(b"\r", raw, f"CRLF/CR line ending detected in {rel}")
            txt = raw.decode("utf-8")
            if rel != "README.zh-CN.md":
                check_txt = txt.replace(zh_switcher, "", 1) if rel == "README.md" else txt
                self.assertFalse(cjk_re.findall(check_txt), f"CJK characters detected in {rel}")
            if p.suffix != ".md":
                continue
            for target, fragment in link_re.findall(txt):
                if (not target and not fragment) or target.startswith(("http://", "https://")):
                    continue
                self.assertFalse(
                    re.match(r"^(?:[A-Za-z]:|file:)", target),
                    f"Machine-local path link detected in {rel}: {target}",
                )
                resolved = (p.parent / target).resolve() if target else p.resolve()
                self.assertTrue(resolved.exists(), f"Broken relative link in {rel}: {target}")
                if not fragment or not resolved.is_file():
                    continue
                line_match = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
                if line_match:
                    start_line = int(line_match.group(1))
                    end_line = int(line_match.group(2) or start_line)
                    self.assertGreaterEqual(start_line, 1, f"Out-of-bounds line anchor in {rel}: {target}#{fragment}")
                    self.assertLessEqual(start_line, end_line, f"Inverted line anchor in {rel}: {target}#{fragment}")
                    if not _is_historical_snapshot(rel):
                        total_lines = len(resolved.read_text(encoding="utf-8").splitlines())
                        self.assertLessEqual(end_line, total_lines, f"Out-of-bounds line anchor in {rel}: {target}#{fragment}")
                    continue
                if resolved.suffix == ".md":
                    if resolved not in slug_cache:
                        slug_cache[resolved] = _github_heading_slugs(resolved.read_text(encoding="utf-8"))
                    self.assertIn(fragment, slug_cache[resolved], f"Broken anchor in {rel}: {target}#{fragment}")

    def test_thin_pointer_adoption_snippets_and_seam_2b(self) -> None:
        zh_switcher = "[\u7b80\u4f53\u4e2d\u6587](README.zh-CN.md)"
        en_text = README_MD.read_text(encoding="utf-8")
        zh_text = README_ZH_MD.read_text(encoding="utf-8")
        self.assertIn(zh_switcher, en_text)
        self.assertIn("[English](README.md)", zh_text)

        for label, text in (("README.md", en_text), ("README.zh-CN.md", zh_text)):
            self.assertIn("Seam 2B", text)
            self.assertNotIn("orchestrator-tier:", text, f"{label} still mentions legacy orchestrator-tier:")
            fenced = _extract_fenced_blocks(text)
            adoption_blocks = [b for b in fenced if "## Orchestrator" in b and "orchestrator-model:" in b]
            self.assertTrue(adoption_blocks, f"{label} missing ## Orchestrator adoption snippet")
            for block in adoption_blocks:
                self.assertLess(len(block.encode("utf-8")), 1000, f"{label} adoption snippet >= 1,000 bytes")
                lower = block.lower()
                for req in ("skill.md", "exit_plan_mode", "enter_plan_mode", "/swarm", "execution subagent"):
                    self.assertIn(req, lower, f"{label} adoption snippet missing: {req}")
                for leak in (
                    "bound_subagent_id",
                    "[plan review]",
                    "invoke_subagent",
                    "send_message",
                    "check-origin",
                    "--tier",
                    "isolated subagent",
                    "orchestrator-tier:",
                ):
                    self.assertNotIn(leak, lower, f"{label} adoption snippet leaks internal token: {leak}")
            if label == "README.md":
                self.assertTrue(all("conversational" in b.lower() and "never override" in b.lower() for b in adoption_blocks))
            else:
                self.assertTrue(all("\u53e3\u5934" in b and "\u7edd\u4e0d\u8986\u76d6" in b for b in adoption_blocks))

    def test_core_protocol_and_harness_invariants(self) -> None:
        skill_text = SKILL_MD.read_text(encoding="utf-8")
        protocol_text = EXECUTION_PROTOCOL_MD.read_text(encoding="utf-8")
        harnesses_text = HARNESSES_MD.read_text(encoding="utf-8")
        sync_src = SYNC_MEMORY_PY.read_text(encoding="utf-8")

        legacy_tokens = (
            "orchestrator-tier:", "RESUME_EXISTING", "--force-spawn", "--tier", "egm-",
            "Future Client Adapter Seam", "_STATE_LEGACY_KEYS", "_PENDING_LEGACY_KEYS",
            "should_rotate_for_cost", "trunk_ctx_tokens",
        )
        for name, body in (
            ("SKILL.md", skill_text),
            ("harnesses.md", harnesses_text),
            ("execution-protocol.md", protocol_text),
            ("sync_memory.py", sync_src),
        ):
            for legacy in legacy_tokens:
                self.assertNotIn(legacy.lower(), body.lower(), f"Legacy token {legacy} remained in {name}")

        skill_lower = skill_text.lower()
        for token in (
            "gate 0", "gate 1", "gate 2", "gate 3(a)", "gate 3(b)", "three-way inbound",
            "route 1", "route 2", "route 3", "direct answer gate fast-path",
            "static execution model resolution", "orchestrator-model:", "invoke_subagent.model",
            "enum", "orchestrator (*)", "read-discipline",
            "git status --short", "git diff --stat", "git log --stat",
        ):
            self.assertIn(token, skill_lower, f"SKILL.md missing invariant token: {token}")
        self.assertRegex(
            skill_text,
            re.compile(r"never[^\n]*read_file[^\n]*sync_memory\.py[^\n]*execution-protocol\.md", re.IGNORECASE),
        )
        gate3b = skill_text.split("Gate 3(b)", 1)[1].split("## Static Execution Model Resolution", 1)[0].lower()
        for marker in ("once per compacted epoch", "check-origin", "sync", "kill", "reset"):
            self.assertIn(marker, gate3b, f"Gate 3(b) missing origin-guard token: {marker}")

        model_sec = skill_text.split("## Static Execution Model Resolution", 1)[1].split("## `Trunk Session`", 1)[0]
        self.assertIn("Orchestrator` or `Orchestrator (*)", model_sec)
        self.assertIn("halt dispatch", model_sec.lower())

        planning_turn = skill_text.split("## `Trunk Session` Planning Turn", 1)[1].split("## Planner Review Gate", 1)[0]
        idx_list = planning_turn.index('manage_subagents(Action="list")')
        idx_depth = planning_turn.index("Depth Matching & Read-Only Investigation")
        idx_sync = planning_turn.index("run `sync`")
        self.assertTrue(idx_list < idx_depth < idx_sync, "Ordering invariant violated: list < Depth Matching < sync")

        for leaked in (
            "fastkit", "batch_search", "outline", "powershell", "py -3 -b -c", "python3 -b -c",
            "output.txt", "startline", "endline", "waitmsbeforeasync", "10000", "manage_task",
            "schedule", "timercondition",
        ):
            self.assertNotIn(leaked, skill_lower, f"SKILL.md leaked harness/tool token: {leaked}")

        protocol_lower = protocol_text.lower()
        for forbidden_proto in (
            "waitmsbeforeasync", "10000", "manage_task", "notificationtimeoutseconds",
            "timercondition", "run_command", "schedule", "invoke_subagent", "send_message",
            "manage_subagents", "transcript.jsonl",
        ):
            self.assertNotIn(forbidden_proto, protocol_lower, f"execution-protocol.md leaked host token: {forbidden_proto}")
        proto_sec5 = protocol_lower.split("## 5.", 1)[1]
        for marker in ("<=15 verbatim lines", "child subagent", "never directly to"):
            self.assertIn(marker, proto_sec5, f"execution-protocol.md §5 missing: {marker}")

        self.assertTrue(harnesses_text.startswith("# Antigravity Runtime Bindings"))
        sec1 = harnesses_text.split("## 2.", 1)[0]
        for marker in ("dirname", "skills/orchestrator", "WaitMsBeforeAsync <= 10000"):
            self.assertIn(marker, sec1)
        sec2 = harnesses_text.split("## 2.", 1)[1].split("## 3.", 1)[0]
        for cli_block in _extract_fenced_blocks(sec2):
            self.assertIn("py -3 -X utf8", cli_block)
        self.assertIn("corrupt state.json", harnesses_text)

        spawn_match = re.search(
            r"## 3\. Antigravity Dispatch Handshake.*?```text\r?\n(.*?)\r?\n\s*```",
            harnesses_text,
            re.DOTALL,
        )
        self.assertIsNotNone(spawn_match, "Dispatch Handshake fenced envelope missing")
        envelope = textwrap.dedent(spawn_match.group(1)).replace(
            "<SkillDir>",
            "/users/example-user/.gemini/config/plugins/orchestrator/skills/orchestrator-dir",
        )
        reread_marker = "if not yet re-read since that summary)."
        self.assertIn(reread_marker, envelope)
        self.assertLess(
            len(envelope[: envelope.index(reread_marker) + len(reread_marker)].encode("utf-8")),
            650,
            "SPAWN_NEW compaction re-read clause offset >= 650 B",
        )
        for marker in ("NotificationTimeoutSeconds", "ProcessPoolExecutor", "<ArtifactDir>/scratch/"):
            self.assertIn(marker, envelope, f"SPAWN_NEW envelope missing: {marker}")

        sec3 = harnesses_text.split("## 3. Antigravity Dispatch Handshake", 1)[1].split("## 4. Recovery", 1)[0]
        for marker in ("Model=<resolved_static_model>", "DurationSeconds=2880", "<conversationId>"):
            self.assertIn(marker, sec3)

        sec4 = harnesses_text.split("## 4. Recovery", 1)[1].lower()
        for marker in ("waiting_for_dependents", "never respawn", 'manage_task(action="kill")'):
            self.assertIn(marker, sec4)
        sec4_bullets = harnesses_text.split("- **Mid-flight", 1)[1].lower()
        self.assertLess(sec4_bullets.index("kill"), sec4_bullets.index("reset"))

    def test_conditional_host_transcript_schema_probe(self) -> None:
        brain_root = pathlib.Path.home() / ".gemini" / "antigravity" / "brain"
        if not brain_root.is_dir():
            self.skipTest("No local Antigravity transcripts found for conditional host schema probe")
        candidates = [
            p
            for p in brain_root.glob("*/.system_generated/logs/transcript.jsonl")
            if p.is_file() and p.stat().st_size > 0
        ]
        if not candidates:
            self.skipTest("No local Antigravity transcripts found for conditional host schema probe")
        candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
        for tpath in candidates[:5]:
            folded = sync_memory.fold_jsonl_file(tpath)
            self.assertGreater(len(folded), 0, f"Zero valid JSONL records in {tpath}")
            self.assertIn(sync_memory.classify_origin(folded), {"TRUNK", "SUBAGENT", "UNKNOWN"})


if __name__ == "__main__":
    unittest.main()
