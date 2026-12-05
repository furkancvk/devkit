"""Tests for bin/kit.py, the session-start hook and the kit's manifests.

Standard library only, so the same file runs on Windows, macOS and Linux:
    python -m unittest discover -s tests -v
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
KIT_PY = KIT / "bin" / "kit.py"
HOOKS = KIT / "plugins" / "core" / "hooks"
TEMPLATES = KIT / "plugins" / "core" / "skills"
COPIES = {
    "memory/README.md": TEMPLATES / "repo-setup" / "templates" / "memory" / "README.md",
    "docs/specs/README.md": TEMPLATES / "architecture" / "templates" / "specs-README.md",
}
# Revision and sha256 prefix of each piece of the kit's text that lives in repositories.
KIT_TEXT = {
    "team rules": ("r2", "5d55e9106364"),
    "memory/README.md": ("r1", "82abe6221e59"),
    "docs/specs/README.md": ("r1", "3438de1dc977"),
}
MARKET = json.loads((KIT / "kit.json").read_text(encoding="utf-8"))["marketplace"]
DEFAULTS = json.loads((KIT / "kit.json").read_text(encoding="utf-8"))["default_packages"]
KNOWN = [p["name"] for p in json.loads(
    (KIT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["plugins"]]


def run_kit(*args: str, cwd: Path | None = None, program: Path = KIT_PY,
            answers: str | None = None) -> subprocess.CompletedProcess:
    # Tests are not a terminal, so nothing is asked unless a test supplies answers.
    env = dict(os.environ, DEVKIT_ASK="1" if answers is not None else "0")
    return subprocess.run([sys.executable, str(program), *args], input=answers, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", cwd=cwd, env=env)


def run_hook(project_dir: Path, script: str = "progress-context", payload: dict | None = None) -> subprocess.CompletedProcess:
    wrapper = str(HOOKS / "run-hook.cmd")
    command = ["cmd", "/c", wrapper, script] if os.name == "nt" else ["sh", wrapper, script]
    env = dict(os.environ, CLAUDE_PROJECT_DIR=str(project_dir))
    # Claude Code sends hook input as compact JSON on stdin.
    stdin = json.dumps(payload, separators=(",", ":")) if payload is not None else ""
    return subprocess.run(command, input=stdin, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", env=env)


class RepoCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name).resolve() / "repo"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        self.source = f"path:{KIT}"

    def settings(self) -> dict:
        return json.loads((self.repo / ".claude" / "settings.json").read_text(encoding="utf-8"))

    def ignored(self, path: str) -> bool:
        return subprocess.run(["git", "-C", str(self.repo), "check-ignore", "-q", path]).returncode == 0


class PlugTests(RepoCase):
    def test_plug_writes_marketplace_and_default_packages(self) -> None:
        result = run_kit("plug", str(self.repo), "--source", self.source)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.settings()
        self.assertEqual(data["extraKnownMarketplaces"][MARKET]["source"],
                         {"source": "directory", "path": str(KIT)})
        self.assertEqual(data["enabledPlugins"], {f"core@{MARKET}": True, f"superpowers@{MARKET}": True})

    def test_placeholder_source_is_refused(self) -> None:
        config = json.loads((KIT / "kit.json").read_text(encoding="utf-8"))
        if "OWNER" not in json.dumps(config["source"]):
            self.skipTest("kit.json already has a real source")
        result = run_kit("plug", str(self.repo))
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.repo / ".claude").exists())

    def test_unknown_package_is_refused(self) -> None:
        result = run_kit("plug", str(self.repo), "--packages", "nope", "--source", self.source)
        self.assertNotEqual(result.returncode, 0)

    def test_settings_file_uses_lf_and_cli_key_order(self) -> None:
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude" / "settings.json").write_text('{"permissions": {"allow": ["Bash(ls:*)"]}}',
                                                              encoding="utf-8")
        run_kit("plug", str(self.repo), "--source", self.source)
        raw = (self.repo / ".claude" / "settings.json").read_bytes()
        self.assertNotIn(b"\r\n", raw)
        self.assertEqual(list(self.settings()), ["permissions", "enabledPlugins", "extraKnownMarketplaces"])

    def test_unplug_one_package_then_all_keeps_other_settings(self) -> None:
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude" / "settings.json").write_text('{"permissions": {"allow": ["Bash(ls:*)"]}}',
                                                              encoding="utf-8")
        run_kit("plug", str(self.repo), "--packages", "core,ui", "--source", self.source)
        run_kit("unplug", str(self.repo), "--packages", "ui")
        self.assertEqual(self.settings()["enabledPlugins"], {f"core@{MARKET}": True})
        run_kit("unplug", str(self.repo))
        self.assertEqual(self.settings(), {"permissions": {"allow": ["Bash(ls:*)"]}})

    def test_unplug_removes_file_that_only_held_the_kit(self) -> None:
        run_kit("plug", str(self.repo), "--source", self.source)
        run_kit("unplug", str(self.repo))
        self.assertFalse((self.repo / ".claude" / "settings.json").exists())

    def test_status_reports_package_the_kit_does_not_have(self) -> None:
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude" / "settings.json").write_text(
            json.dumps({"enabledPlugins": {f"gone@{MARKET}": True}}), encoding="utf-8")
        result = run_kit("status", str(self.repo))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("gone", result.stdout)
        self.assertIn("no such package", result.stdout)


class CommandTests(RepoCase):
    DEVKIT = KIT / "bin" / "devkit"

    def test_repository_defaults_to_the_one_you_are_standing_in(self) -> None:
        inside = self.repo / "src" / "deep"
        inside.mkdir(parents=True)
        result = run_kit("plug", "--source", self.source, cwd=inside, program=self.DEVKIT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"core@{MARKET}", self.settings()["enabledPlugins"])
        self.assertIn("devkit install", result.stdout)
        self.assertIn("on", run_kit("status", cwd=inside, program=self.DEVKIT).stdout)
        self.assertEqual(run_kit("unplug", cwd=inside, program=self.DEVKIT).returncode, 0)
        self.assertFalse((self.repo / ".claude" / "settings.json").exists())

    def test_outside_a_repository_it_says_so(self) -> None:
        outside = Path(self._tmp.name).resolve() / "plain"
        outside.mkdir()
        result = run_kit("status", cwd=outside, program=self.DEVKIT)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not inside a git repository", result.stderr)

    @unittest.skipIf(os.name == "nt", "on Windows the command is found through PATH, not a link")
    def test_link_puts_the_command_on_path_and_refuses_to_replace_another(self) -> None:
        folder = Path(self._tmp.name).resolve() / "bin"
        result = run_kit("link", "--dir", str(folder))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((folder / "devkit").resolve(), self.DEVKIT.resolve())
        self.assertIn("Already linked", run_kit("link", "--dir", str(folder)).stdout)
        linked = subprocess.run([str(folder / "devkit"), "status", str(self.repo)], capture_output=True, text=True)
        self.assertEqual(linked.returncode, 0, linked.stderr)
        other = Path(self._tmp.name).resolve() / "other"
        other.mkdir()
        (other / "devkit").write_text("not ours", encoding="utf-8")
        self.assertNotEqual(run_kit("link", "--dir", str(other)).returncode, 0)
        self.assertEqual((other / "devkit").read_text(encoding="utf-8"), "not ours")


class QuestionTests(RepoCase):
    """plug asks only about the packages kit.json lists under "ask", then about downloading.
    Everything else follows the kit's defaults and what the repository is."""
    ASKED = json.loads((KIT / "kit.json").read_text(encoding="utf-8"))["ask"]

    def answers(self, **on: bool) -> str:
        # One line per asked package, then "n" so that no test ever starts a download.
        return "".join(("y" if on[p] else "n") + "\n" if p in on else "\n" for p in self.ASKED) + "n\n"

    def enabled(self) -> set:
        return {k.split("@")[0] for k in self.settings()["enabledPlugins"]}

    def plug(self, answers: str, *extra: str) -> subprocess.CompletedProcess:
        return run_kit("plug", str(self.repo), "--source", self.source, *extra, answers=answers)

    def test_enter_takes_the_defaults_and_only_optional_packages_are_asked(self) -> None:
        result = self.plug(self.answers())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.enabled(), set(DEFAULTS))
        self.assertEqual(re.findall(r"Turn on (\w+)\?", result.stdout), self.ASKED)
        # Whoever is asked is also told what the package does and what it costs.
        self.assertIn("Shorter replies", result.stdout)
        self.assertIn("2,000 tokens", result.stdout)

    def test_a_yes_turns_the_package_on_and_a_second_run_turns_it_off(self) -> None:
        self.plug(self.answers(caveman=True))
        self.assertEqual(self.enabled(), set(DEFAULTS) | {"caveman"})
        # The second run offers what the repository has now; Enter keeps it, "n" turns it off.
        self.plug(self.answers())
        self.assertEqual(self.enabled(), set(DEFAULTS) | {"caveman"})
        result = self.plug(self.answers(caveman=False))
        self.assertEqual(self.enabled(), set(DEFAULTS))
        self.assertIn("Turned off: caveman", result.stdout)

    def test_ui_is_turned_on_when_the_repository_has_a_user_interface(self) -> None:
        (self.repo / "src").mkdir()
        (self.repo / "src" / "App.tsx").write_text("export const App = () => null;\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.repo), "add", "-A"], check=True)
        result = self.plug(self.answers())
        self.assertEqual(self.enabled(), set(DEFAULTS) | {"ui"})
        self.assertIn("src/App.tsx", result.stdout)
        self.assertNotIn("Turn on ui?", result.stdout)
        # The same holds when nothing is asked at all.
        run_kit("unplug", str(self.repo))
        run_kit("plug", str(self.repo), "--source", self.source, "--yes")
        self.assertEqual(self.enabled(), set(DEFAULTS) | {"ui"})

    def test_a_package_turned_on_by_hand_is_kept(self) -> None:
        run_kit("plug", str(self.repo), "--source", self.source, "--packages", "core,ui")
        self.plug("h\nh\n")  # Turkish "no" is understood
        self.assertEqual(self.enabled(), set(DEFAULTS) | {"ui"})

    def test_yes_and_packages_ask_nothing(self) -> None:
        for extra in (["--yes"], ["--packages", "core"]):
            result = self.plug("", *extra)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn("Turn on", result.stdout)

    def test_no_answer_never_starts_a_download(self) -> None:
        result = self.plug("")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("install", result.stdout)

    def test_every_package_has_its_explanation_and_asked_ones_are_not_defaults(self) -> None:
        config = json.loads((KIT / "kit.json").read_text(encoding="utf-8"))
        self.assertEqual(set(config["packages"]), set(KNOWN))
        for what, cost in config["packages"].values():
            self.assertTrue(what and cost)
        self.assertTrue(set(self.ASKED) <= set(KNOWN))
        self.assertFalse(set(self.ASKED) & set(DEFAULTS))


class GitignoreTests(RepoCase):
    def test_blanket_ignore_is_narrowed(self) -> None:
        (self.repo / ".gitignore").write_text("node_modules/\n.claude/\n", encoding="utf-8")
        run_kit("plug", str(self.repo), "--source", self.source)
        self.assertFalse(self.ignored(".claude/settings.json"))
        self.assertTrue(self.ignored(".claude/settings.local.json"))
        self.assertTrue(self.ignored("apps/mobile/.claude/settings.local.json"))
        self.assertIn("node_modules/", (self.repo / ".gitignore").read_text(encoding="utf-8"))

    def test_crlf_line_endings_are_kept(self) -> None:
        (self.repo / ".gitignore").write_bytes(b"dist/\r\n.claude/\r\n")
        run_kit("plug", str(self.repo), "--source", self.source)
        raw = (self.repo / ".gitignore").read_bytes()
        self.assertIn(b"\r\n", raw)
        self.assertNotIn(b"\n", raw.replace(b"\r\n", b""))

    def test_existing_comment_above_the_rule_is_kept_and_not_doubled(self) -> None:
        (self.repo / ".gitignore").write_text("dist/\n# local agent files\n.claude/\n", encoding="utf-8")
        run_kit("plug", str(self.repo), "--source", self.source)
        lines = (self.repo / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[1:3], ["# local agent files", "**/.claude/*"])
        self.assertFalse(self.ignored(".claude/settings.json"))

    def test_gitignore_untouched_when_settings_not_ignored(self) -> None:
        (self.repo / ".gitignore").write_text("dist/\n", encoding="utf-8")
        run_kit("plug", str(self.repo), "--source", self.source)
        self.assertEqual((self.repo / ".gitignore").read_text(encoding="utf-8"), "dist/\n")


class HookTests(RepoCase):
    def set_up_repo(self, revision: int = 999) -> None:
        (self.repo / "AGENTS.md").write_text(
            f"# App\n\n## Team rules\n\n<!-- kit:team-rules r{revision}: x -->\n- A rule.\n<!-- kit:team-rules end -->\n",
            encoding="utf-8")

    def test_offers_an_update_when_the_kits_text_in_the_repository_is_older(self) -> None:
        self.set_up_repo(revision=1)
        (self.repo / "memory").mkdir()
        (self.repo / "memory" / "README.md").write_text("# Memory\n\n<!-- kit:file r0: x -->\n", encoding="utf-8")
        out = run_hook(self.repo).stdout
        self.assertIn("has been updated", out)
        self.assertRegex(out, r"team rules r1 -> r\d+;")
        self.assertRegex(out, r"memory/README\.md r0 -> r\d+;")
        self.assertNotIn("docs/specs", out)
        # Current text, text the repository wrote itself, and a declined setup are all silent.
        self.set_up_repo()
        (self.repo / "memory" / "README.md").write_text("# Our own notes\n", encoding="utf-8")
        self.assertEqual(run_hook(self.repo).stdout.strip(), "")
        self.set_up_repo(revision=1)
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude" / "kit-setup-declined").write_text("", encoding="utf-8")
        self.assertEqual(run_hook(self.repo).stdout.strip(), "")

    def test_offers_setup_until_the_repository_is_set_up_or_setup_is_declined(self) -> None:
        self.assertIn("core:repo-setup", run_hook(self.repo).stdout)
        (self.repo / "AGENTS.md").write_text("# App\n\nNotes written before the kit.\n", encoding="utf-8")
        self.assertIn("core:repo-setup", run_hook(self.repo).stdout)
        self.set_up_repo()
        self.assertEqual(run_hook(self.repo).stdout.strip(), "")
        (self.repo / "AGENTS.md").unlink()
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude" / "kit-setup-declined").write_text("", encoding="utf-8")
        self.assertEqual(run_hook(self.repo).stdout.strip(), "")

    def test_prints_top_of_progress_file(self) -> None:
        self.set_up_repo()
        (self.repo / "docs").mkdir()
        (self.repo / "docs" / "PROGRESS.md").write_text("# Progress\n\n## Now\n\n- marker ZEBRA-4417\n",
                                                         encoding="utf-8")
        result = run_hook(self.repo)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("docs/PROGRESS.md", result.stdout)
        self.assertIn("ZEBRA-4417", result.stdout)

    def test_silent_when_file_is_missing(self) -> None:
        self.set_up_repo()
        result = run_hook(self.repo)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "")

    def test_long_file_is_capped(self) -> None:
        self.set_up_repo()
        (self.repo / "docs").mkdir()
        (self.repo / "docs" / "PROGRESS.md").write_text("".join(f"line {i}\n" for i in range(500)),
                                                         encoding="utf-8")
        result = run_hook(self.repo)
        self.assertIn("line 79", result.stdout)
        self.assertNotIn("line 80\n", result.stdout)
        self.assertLess(len(result.stdout), 5000)


class DelegationHookTests(RepoCase):
    def agent_call(self, **tool_input) -> subprocess.CompletedProcess:
        payload = {"session_id": "s", "hook_event_name": "PreToolUse", "tool_name": "Agent",
                   "tool_input": {"description": "d", "prompt": "p", **tool_input, "run_in_background": False},
                   "tool_use_id": "t"}
        return run_hook(self.repo, "agent-model", payload)

    def assertDenied(self, result: subprocess.CompletedProcess) -> None:
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual((output["hookEventName"], output["permissionDecision"]), ("PreToolUse", "deny"))
        self.assertIn("core:worker", output["permissionDecisionReason"])

    def assertAllowed(self, result: subprocess.CompletedProcess) -> None:
        self.assertEqual((result.returncode, result.stdout), (0, ""), result.stderr)

    def test_catch_all_agent_without_model_is_refused(self) -> None:
        self.assertDenied(self.agent_call(subagent_type="general-purpose"))
        self.assertDenied(self.agent_call(subagent_type="claude"))
        self.assertDenied(self.agent_call())

    def test_explicit_model_or_named_agent_is_allowed(self) -> None:
        self.assertAllowed(self.agent_call(subagent_type="general-purpose", model="sonnet"))
        self.assertAllowed(self.agent_call(model="haiku"))
        self.assertAllowed(self.agent_call(subagent_type="core:worker"))
        self.assertAllowed(self.agent_call(subagent_type="Explore"))

    def test_model_named_only_inside_the_prompt_does_not_count(self) -> None:
        self.assertDenied(self.agent_call(subagent_type="general-purpose", prompt='set "model": "opus" in the config'))

    def test_unreadable_input_is_allowed(self) -> None:
        self.assertAllowed(run_hook(self.repo, "agent-model"))
        self.assertAllowed(run_hook(self.repo, "agent-model", {"hook_event_name": "PreToolUse"}))

    def test_every_subagent_except_the_kits_own_gets_the_stop_condition(self) -> None:
        result = run_hook(self.repo, "delegate-contract", {"agent_id": "a", "agent_type": "general-purpose",
                                                           "hook_event_name": "SubagentStart"})
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], "SubagentStart")
        self.assertIn("stop and report", output["additionalContext"])
        self.assertAllowed(run_hook(self.repo, "delegate-contract", {"agent_id": "a", "agent_type": "core:senior",
                                                                     "hook_event_name": "SubagentStart"}))


class TeamRulesTests(RepoCase):
    TEMPLATE = KIT / "plugins" / "core" / "skills" / "repo-setup" / "templates" / "AGENTS.md"
    OLD = "# App\n\nAn app.\n\n## Team rules\n\nOld intro.\n\n- An old rule.\n"

    def agents(self) -> str:
        with open(self.repo / "AGENTS.md", encoding="utf-8", newline="") as f:
            return f.read()

    def write(self, text: str) -> None:
        with open(self.repo / "AGENTS.md", "w", encoding="utf-8", newline="") as f:
            f.write(text)

    def block(self) -> str:
        text = self.TEMPLATE.read_text(encoding="utf-8")
        return text[text.index("<!-- kit:team-rules r"):text.index("<!-- kit:team-rules end -->")]

    def test_sync_needs_agents_md(self) -> None:
        result = run_kit("sync", str(self.repo))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("set the repository up", result.stderr)

    def test_unversioned_rules_are_replaced_and_the_rest_is_kept(self) -> None:
        self.write(self.OLD + "\n## Notes\n\nKeep me.\n")
        self.assertIn("older kit", run_kit("status", str(self.repo)).stdout)
        result = run_kit("sync", str(self.repo))
        self.assertEqual(result.returncode, 0, result.stderr)
        text = self.agents()
        self.assertIn(self.block(), text)
        self.assertNotIn("An old rule", text)
        self.assertTrue(text.startswith("# App\n\nAn app.\n\n## Team rules\n\n<!-- kit:team-rules r"))
        self.assertTrue(text.endswith("<!-- kit:team-rules end -->\n\n## Notes\n\nKeep me.\n"))
        self.assertIn("current", run_kit("status", str(self.repo)).stdout)
        self.assertIn("Already current", run_kit("sync", str(self.repo)).stdout)

    def test_outdated_block_is_updated_and_a_newer_one_is_refused(self) -> None:
        self.write("# App\n\n## Team rules\n\n<!-- kit:team-rules r1 -->\n- Old.\n<!-- kit:team-rules end -->\n")
        self.assertIn("outdated", run_kit("status", str(self.repo)).stdout)
        self.assertEqual(run_kit("sync", str(self.repo)).returncode, 0)
        self.assertIn(self.block(), self.agents())
        newer = self.agents().replace("kit:team-rules r", "kit:team-rules r9", 1)
        self.write(newer)
        self.assertIn("update the kit", run_kit("status", str(self.repo)).stdout)
        self.assertNotEqual(run_kit("sync", str(self.repo)).returncode, 0)
        self.assertEqual(self.agents(), newer)

    def test_local_edit_is_reported_and_restored(self) -> None:
        self.write(self.OLD)
        run_kit("sync", str(self.repo))
        self.write(self.agents().replace("<!-- kit:team-rules end -->", "- A local rule.\n<!-- kit:team-rules end -->"))
        self.assertIn("edited in this repository", run_kit("status", str(self.repo)).stdout)
        run_kit("sync", str(self.repo))
        self.assertNotIn("A local rule", self.agents())

    def test_rules_are_appended_when_absent_and_crlf_is_kept(self) -> None:
        self.write("# App\r\n\r\nAn app.\r\n")
        self.assertIn("absent", run_kit("status", str(self.repo)).stdout)
        self.assertEqual(run_kit("sync", str(self.repo)).returncode, 0)
        text = self.agents()
        self.assertIn("## Team rules\r\n\r\n<!-- kit:team-rules r", text)
        self.assertNotIn("\n", text.replace("\r\n", ""))

    def test_revisions_are_raised_when_the_kits_text_changes(self) -> None:
        # Repositories compare revisions, so changed text under the same number
        # would never reach them. When this fails: raise rN in the template that
        # changed, then update the pair in KIT_TEXT.
        actual = {"team rules": self.block()}
        actual.update({name: path.read_text(encoding="utf-8") for name, path in COPIES.items()})
        for name, text in actual.items():
            revision = re.search(r"kit:(?:team-rules|file) (r\d+)", text).group(1)
            digest = hashlib.sha256("\n".join(text.splitlines()).encode("utf-8")).hexdigest()[:12]
            self.assertEqual((revision, digest), KIT_TEXT[name], name)


class CopiedFileTests(RepoCase):
    """memory/README.md and docs/specs/README.md are copied whole and kept current by sync."""

    def setUp(self) -> None:
        super().setUp()
        (self.repo / "AGENTS.md").write_text("# App\n", encoding="utf-8")
        for name, template in COPIES.items():
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            (self.repo / name).write_text(template.read_text(encoding="utf-8"), encoding="utf-8")

    def test_outdated_and_edited_copies_are_replaced(self) -> None:
        memory = self.repo / "memory" / "README.md"
        specs = self.repo / "docs" / "specs" / "README.md"
        memory.write_text("# Old\n\n<!-- kit:file r0: old -->\n", encoding="utf-8")
        specs.write_text(specs.read_text(encoding="utf-8") + "\nA local line.\n", encoding="utf-8")
        status = run_kit("status", str(self.repo)).stdout
        self.assertIn("outdated", status)
        self.assertIn("edited in this repository", status)
        result = run_kit("sync", str(self.repo))
        self.assertEqual(result.returncode, 0, result.stderr)
        for name, template in COPIES.items():
            self.assertEqual((self.repo / name).read_text(encoding="utf-8"), template.read_text(encoding="utf-8"))
        self.assertIn("Already current", run_kit("sync", str(self.repo)).stdout)

    def test_a_file_without_the_kits_marker_is_left_alone(self) -> None:
        memory = self.repo / "memory" / "README.md"
        memory.write_text("# Our own notes\n", encoding="utf-8")
        result = run_kit("sync", str(self.repo))
        self.assertEqual(memory.read_text(encoding="utf-8"), "# Our own notes\n")
        self.assertIn("left alone", result.stdout)

    @unittest.skipIf(os.name == "nt", "the stand-in for claude is a shell script")
    def test_update_refreshes_the_plugins_and_then_syncs(self) -> None:
        run_kit("plug", str(self.repo), "--source", self.source, "--packages", "core,ui")
        (self.repo / "memory" / "README.md").write_text("# Old\n\n<!-- kit:file r0: old -->\n", encoding="utf-8")
        tools = Path(self._tmp.name).resolve() / "tools"
        tools.mkdir()
        log = tools / "calls.txt"
        (tools / "claude").write_text(f'#!/bin/sh\necho "$@" >> "{log}"\n', encoding="utf-8")
        (tools / "claude").chmod(0o755)
        env = dict(os.environ, PATH=f"{tools}{os.pathsep}{os.environ['PATH']}", DEVKIT_ASK="0")
        result = subprocess.run([sys.executable, str(KIT_PY), "update", "--no-pull", str(self.repo)],
                                capture_output=True, text=True, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        calls = log.read_text(encoding="utf-8")
        self.assertIn(f"plugin marketplace update {MARKET}", calls)
        self.assertIn(f"plugin update core@{MARKET} --scope project", calls)
        self.assertIn(f"plugin update ui@{MARKET} --scope project", calls)
        self.assertIn("kit:file r1", (self.repo / "memory" / "README.md").read_text(encoding="utf-8"))


class ManifestTests(unittest.TestCase):
    def test_marketplace_packages_exist_and_defaults_are_known(self) -> None:
        market = json.loads((KIT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        names = [p["name"] for p in market["plugins"]]
        self.assertEqual(market["name"], MARKET)
        for plugin in market["plugins"]:
            if isinstance(plugin["source"], str):
                folder = KIT / plugin["source"]
                manifest = json.loads((folder / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
                self.assertEqual(manifest["name"], plugin["name"])
            else:
                self.assertRegex(plugin["source"].get("sha", ""), r"^[0-9a-f]{40}$",
                                 f"{plugin['name']} must be pinned to a full commit")
        defaults = json.loads((KIT / "kit.json").read_text(encoding="utf-8"))["default_packages"]
        self.assertTrue(set(defaults) <= set(names))

    def test_every_skill_has_matching_name_and_short_description(self) -> None:
        skills = sorted(KIT.glob("plugins/*/skills/*/SKILL.md"))
        self.assertTrue(skills)
        for skill in skills:
            text = skill.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---"), skill)
            front = text.split("---", 2)[1]
            fields = {}
            for line in front.splitlines():
                if ":" in line and not line.startswith(" "):
                    key, _, value = line.partition(":")
                    fields[key.strip()] = value.strip().strip('"')
            self.assertEqual(fields.get("name"), skill.parent.name, skill)
            self.assertIn("description", fields, skill)
            self.assertLessEqual(len(fields["description"]), 1536, skill)

    def test_baseline_names_every_checklist_it_ships(self) -> None:
        folder = KIT / "plugins" / "core" / "skills" / "baseline"
        skill = (folder / "SKILL.md").read_text(encoding="utf-8")
        shipped = sorted(p.name for p in (folder / "references").glob("*.md"))
        self.assertEqual(shipped, sorted(set(re.findall(r"`(?:references/)?([a-z0-9]+\.md)`", skill))))
        sources = (folder / "references" / "sources.md").read_text(encoding="utf-8")
        keys = [row.split("|")[1].strip().split()[0].rstrip(",") for row in sources.splitlines()
                if row.startswith("| ") and "---" not in row and not row.startswith("| Key")]
        keys += ["RED", "practice"]
        for name in shipped:
            if name == "sources.md":
                continue
            text = (folder / "references" / name).read_text(encoding="utf-8")
            # Each list is read in full when its area is touched; keep it short.
            self.assertLessEqual(len(text.split()), 550, name)
            # Every item names where it comes from, and every source named is in the index.
            for line in text.splitlines():
                if re.match(r"^(- |\d+\. )", line) and "?" in line and "see `" not in line.lower() and not line.startswith("- Last:"):
                    self.assertRegex(line, r"\[[^\]]+\]$", f"{name}: no source on: {line[:60]}")
            for bracket in re.findall(r"\[([^\]]+)\]", text):
                for part in bracket.split(";"):
                    key = re.split(r"[ :-]", part.strip(), 1)[0]
                    key = re.sub(r"\d+$", "", key) or key  # API1, LLM01, M9: the number names the entry
                    self.assertTrue(any(k == key or k.startswith(key) for k in keys), f"{name}: unknown source {part.strip()!r}")

    def test_hook_scripts_have_no_extension_and_hooks_json_is_valid(self) -> None:
        hooks = json.loads((HOOKS / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        self.assertEqual(set(hooks), {"SessionStart", "PreToolUse", "SubagentStart"})
        self.assertEqual(hooks["PreToolUse"][0]["matcher"], "Agent")
        for groups in hooks.values():
            for hook in (h for group in groups for h in group["hooks"]):
                command = hook["command"]
                self.assertIn("run-hook.cmd", command)
                self.assertNotIn(".sh", command)
                self.assertTrue((HOOKS / command.split()[-1]).is_file(), command)

    def test_every_kit_agent_pins_a_model_and_its_limits(self) -> None:
        agents = sorted((KIT / "plugins" / "core" / "agents").glob("*.md"))
        self.assertEqual([a.stem for a in agents], ["bulk", "senior", "worker"])
        skill = (KIT / "plugins" / "core" / "skills" / "fable-orchestration" / "SKILL.md").read_text(encoding="utf-8")
        for agent in agents:
            text = agent.read_text(encoding="utf-8")
            fields = dict(line.split(": ", 1) for line in text.split("---", 2)[1].strip().splitlines())
            self.assertEqual(fields["name"], agent.stem)
            # A family alias follows new models; a dated id would go stale.
            self.assertIn(fields["model"], ("opus", "sonnet", "haiku"), agent)
            self.assertGreaterEqual(int(fields["autoCompactWindow"]), 100_000, agent)
            self.assertLessEqual(int(fields["autoCompactWindow"]), 200_000, agent)
            self.assertGreater(int(fields["maxTurns"]), 100, agent)
            self.assertIn("Do not start a second task", text, agent)
            self.assertIn(f"core:{agent.stem}", skill)

if __name__ == "__main__":
    unittest.main()
