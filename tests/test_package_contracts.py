from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys
import textwrap
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_MD = REPO_ROOT / "skills" / "orchestrator" / "SKILL.md"
EXECUTION_PROTOCOL_MD = REPO_ROOT / "skills" / "orchestrator" / "references" / "execution-protocol.md"
HARNESSES_MD = REPO_ROOT / "skills" / "orchestrator" / "references" / "harnesses.md"
SYNC_MEMORY_PY = REPO_ROOT / "skills" / "orchestrator" / "scripts" / "sync_memory.py"
PLUGIN_JSON = REPO_ROOT / "plugin.json"
CHANGELOG_MD = REPO_ROOT / "CHANGELOG.md"
README_MD = REPO_ROOT / "README.md"
README_ZH_MD = REPO_ROOT / "README.zh-CN.md"
HERO_SVG = REPO_ROOT / "docs" / "assets" / "hero-banner.svg"
ARCH_SVG = REPO_ROOT / "docs" / "assets" / "architecture-vs-official.svg"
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
        version = data.get("version", "")
        self.assertIsInstance(version, str)
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        changelog_text = CHANGELOG_MD.read_text(encoding="utf-8")
        first_ver = re.search(r"^## \[(\d+\.\d+\.\d+)\]", changelog_text, re.M)
        self.assertIsNotNone(first_ver, "CHANGELOG.md missing top SemVer heading")
        self.assertEqual(first_ver.group(1), version)
        esc_v = re.escape(version)
        install_re = re.compile(rf"^### 1\. [^\n]*`v{esc_v}`", re.M)
        table_hdr_re = re.compile(rf"^\|[^\n]*Dual-Brain Orchestrator[^\n]*v{esc_v}", re.M)
        for label, doc_path in (("README.md", README_MD), ("README.zh-CN.md", README_ZH_MD)):
            doc_text = doc_path.read_text(encoding="utf-8")
            tag_matches = re.findall(r"releases/tag/v(\d+\.\d+\.\d+)", doc_text)
            self.assertTrue(tag_matches, f"{label} missing releases/tag/vX.Y.Z link")
            self.assertTrue(all(m == version for m in tag_matches), f"{label} tag version mismatch: {tag_matches}")
            badge_matches = re.findall(r"badge/release-v(\d+\.\d+\.\d+)-", doc_text)
            self.assertTrue(badge_matches, f"{label} missing release badge version")
            self.assertTrue(all(m == version for m in badge_matches), f"{label} badge version mismatch: {badge_matches}")
            self.assertIn(f"releases/download/v{version}/orchestrator-v{version}.zip", doc_text)
            zip_matches = re.findall(r"orchestrator-v(\d+\.\d+\.\d+)\.zip", doc_text)
            self.assertTrue(all(m == version for m in zip_matches), f"{label} zip version mismatch: {zip_matches}")
            self.assertRegex(doc_text, install_re, f"{label} install heading missing v{version}")
            self.assertRegex(doc_text, table_hdr_re, f"{label} comparison header missing v{version}")
        hero_text = HERO_SVG.read_text(encoding="utf-8")
        self.assertRegex(hero_text, rf"\|\s+v{esc_v}\s+\|", f"hero-banner.svg missing | v{version} | pill")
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
        for token in ("AGENTS.md", "target-workspace", "/orchestrator", "Approve-First", "bound_subagent_id"):
            self.assertIn(token, desc)

    def test_svg_well_formed_and_no_timeless_version_stamps(self) -> None:
        ver_re = re.compile(r"\bv\d+\.\d+\.\d+\b")
        for svg_path in (HERO_SVG, ARCH_SVG):
            ET.fromstring(svg_path.read_text(encoding="utf-8"))
        arch_text = ARCH_SVG.read_text(encoding="utf-8")
        self.assertEqual(
            ver_re.findall(arch_text),
            [],
            "architecture-vs-official.svg must not carry timeless vX.Y.Z stamps",
        )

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
            "gate 1", "gate 2", "gate 3(a)", "three-way inbound",
            "route 1", "route 2", "route 3", "direct answer gate fast-path",
            "orchestrator-model:", "invoke_subagent.model",
            "enum", "read-discipline",
            "git status --short", "git diff --stat", "git log --stat", "-c <target>",
        ):
            self.assertIn(token, skill_lower, f"SKILL.md missing invariant token: {token}")
        self.assertRegex(
            skill_text,
            re.compile(r"never[^\n]*read_file[^\n]*sync_memory\.py[^\n]*execution-protocol\.md", re.IGNORECASE),
        )
        gate0 = skill_text.split("Gate 0", 1)[1].split("Gate 1", 1)[0].lower()
        for marker in ("target workspace set", "empty or undetermined", "split independent targets", "coupled", "plugins/*/rules/"):
            self.assertIn(marker, gate0, f"Gate 0 missing target-scoping token: {marker}")

        route1 = skill_text.split("**Route 1", 1)[1].split("**Route 2", 1)[0].lower()
        self.assertIn("gate 3(b)", route1, "Route 1 missing Gate 3(b) guard")
        self.assertNotIn("before dispatching", route1, "Route 1 must satisfy Gate 3(b) before [plan review]")

        route2 = skill_text.split("**Route 2", 1)[1].split("**Route 3", 1)[0].lower()
        self.assertIn("gate 3(b)", route2, "Route 2 missing Gate 3(b) symmetry clause")

        gate3b = skill_text.split("Gate 3(b)", 1)[1].split("## Static Execution Model Resolution", 1)[0].lower()
        for marker in ("once per compacted epoch", "check-origin", "sync", "kill", "reset", "route 2"):
            self.assertIn(marker, gate3b, f"Gate 3(b) missing origin-guard token: {marker}")

        model_sec = skill_text.split("## Static Execution Model Resolution", 1)[1].split("## `Trunk Session`", 1)[0]
        model_lower = model_sec.lower()
        self.assertIn("Orchestrator` or `Orchestrator (*)", model_sec)
        for marker in (
            "stage 1", "standalone non-fenced",
            "empty or malformed values fail closed in stage 2",
            "<rule[user_global]>", "sibling-workspace",
            "plugins/*/rules/", "distinct", "sequential single-target waves",
            "coupled", "unavailable/empty", "halt dispatch",
            "target-workspace overrides apply automatically",
        ):
            self.assertIn(marker, model_lower, f"Static Execution Model Resolution missing: {marker}")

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
        bind_sec = sec2.split("### Two-Phase Commit", 1)[1].split("### Recovery Reset", 1)[0]
        for marker in ("\u00a71", "auto-backgrounded", "bound_subagent_id == <conversationId>", "sync_memory.py reset"):
            self.assertIn(marker, bind_sec, f"harnesses.md Section 2 bind failure missing: {marker}")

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
        for marker in ("waiting_for_dependents", "never respawn", 'manage_task(action="kill")', "-c <target>", "static `orchestrator-model:`"):
            self.assertIn(marker, sec4)
        bullets = [ln.lower() for ln in harnesses_text.split("## 4. Recovery", 1)[1].splitlines() if ln.startswith("- **")]
        self.assertEqual(len(bullets), 5, f"Expected 5 §4 recovery bullets, got {len(bullets)}")
        for idx, bullet in enumerate(bullets):
            self.assertIn("kill", bullet, f"§4 bullet {idx} missing kill")
            self.assertIn("reset", bullet, f"§4 bullet {idx} missing reset")
            if idx == 3:
                before_split = bullet.split("before salvaging or respawning", 1)[0]
                self.assertIn("idle", before_split)
                self.assertIn("stopped", before_split)
                self.assertIn("kill", before_split)
                self.assertIn("reset", before_split)
                self.assertLess(before_split.index("kill"), before_split.index("reset"))
                self.assertLess(bullet.index("reset"), bullet.index("sync -> invoke_subagent -> bind"))
            else:
                self.assertLess(bullet.index("kill"), bullet.index("reset"), f"§4 bullet {idx} must order kill < reset")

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
        origins = []
        for tpath in candidates[:5]:
            origin, expanded, _, _ = sync_memory._load_and_classify_origin(str(tpath))
            self.assertGreater(len(expanded), 0, f"Zero valid JSONL records in {tpath}")
            self.assertIn(origin, {"TRUNK", "SUBAGENT", "UNKNOWN"})
            origins.append(origin)
        self.assertTrue(
            any(o in {"TRUNK", "SUBAGENT"} for o in origins),
            f"All {len(origins)} sampled host transcripts collapsed to UNKNOWN",
        )


if __name__ == "__main__":
    unittest.main()
