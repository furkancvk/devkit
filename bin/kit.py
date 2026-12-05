#!/usr/bin/env python3
"""Plug the kit into a repository, unplug it, or show its status.

Touches only the target repository's .claude/settings.json and, when needed,
its .gitignore; 'sync' touches only the team-rules block of AGENTS.md. Never
commits or pushes.

  devkit plug    [repo] [--packages core,superpowers,ui] [--yes] [--source github:OWNER/devkit | path:/absolute/path]
                                            # in a terminal it asks which packages to turn on; run it again to change them
  devkit unplug  [repo] [--packages ui]     # without --packages the whole kit is removed
  devkit status  [repo]
  devkit install [repo]                     # downloads the plugins on this machine (once per person)
  devkit sync    [repo]                     # brings the kit's own text in the repository up to the kit's:
                                            # the team rules in AGENTS.md, memory/README.md, docs/specs/README.md
  devkit update  [repo]                     # pulls the kit, updates the plugins on this machine, then syncs
  devkit link    [--dir ~/.local/bin]       # puts the 'devkit' command on your PATH (macOS, Linux)

Without [repo], the repository you are standing in is used. Before 'link',
call it by path: bin/devkit ... (bin/kit.py ... is the same program).
Runs on Windows, macOS and Linux; needs only Python 3.9+. On Windows: py -3 bin\\kit.py ...,
or add the kit's bin folder to PATH and type devkit.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
PROG = Path(sys.argv[0]).name or "devkit"
CONFIG = json.loads((KIT / "kit.json").read_text(encoding="utf-8"))
MARKETPLACE = CONFIG["marketplace"]
KNOWN = [p["name"] for p in json.loads(
    (KIT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["plugins"]]

GITIGNORE_BLOCK = [
    "# Claude Code: the team settings file is tracked, personal and session files are not",
    "**/.claude/*",
    "!/.claude/settings.json",
    "!/.claude/rules/",
    "!/.claude/skills/",
]
# The team rules are the one part of the kit that is copied into a repository
# (AGENTS.md must be readable without the plugin). The block between these two
# markers belongs to the kit; 'sync' replaces it and 'status' reports its state.
TEMPLATE = KIT / "plugins" / "core" / "skills" / "repo-setup" / "templates" / "AGENTS.md"
RULES_START = re.compile(r"<!-- kit:team-rules r(\d+)\b.*-->")
RULES_END = "<!-- kit:team-rules end -->"
RULES_HEADING = "## team rules"
# Files copied into a repository whole. Each carries a kit:file marker with a revision.
TEMPLATES = KIT / "plugins" / "core" / "skills"
COPIES = {
    "memory/README.md": TEMPLATES / "repo-setup" / "templates" / "memory" / "README.md",
    "docs/specs/README.md": TEMPLATES / "architecture" / "templates" / "specs-README.md",
}
FILE_MARK = re.compile(r"<!-- kit:file r(\d+)\b.*-->")

IGNORES_EVERYTHING = {".claude", ".claude/", "/.claude", "/.claude/", "**/.claude", "**/.claude/"}

# Most Windows consoles are not UTF-8; never let output encoding raise.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


def fail(message: str) -> "None":
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def tool(name: str) -> str:
    """Full path of an executable. Also finds wrappers such as claude.cmd on Windows."""
    path = shutil.which(name)
    if not path:
        fail(f"'{name}' was not found on PATH")
    return path


def settings_ignored(repo: Path) -> bool:
    return subprocess.run(
        [tool("git"), "-C", str(repo), "check-ignore", "-q", ".claude/settings.json"]).returncode == 0


def repo_path(arg: str | None) -> Path:
    if arg is None:
        # No repository named: the one the caller is standing in, from any folder inside it.
        found = subprocess.run([tool("git"), "rev-parse", "--show-toplevel"], capture_output=True, text=True)
        if found.returncode != 0:
            fail("this folder is not inside a git repository; go into one or name it")
        arg = found.stdout.strip()
    path = Path(arg).expanduser().resolve()
    if not (path / ".git").exists():
        fail(f"{path} is not a git repository")
    return path


def read_settings(repo: Path) -> dict:
    file = repo / ".claude" / "settings.json"
    if not file.exists():
        return {}
    try:
        return json.loads(file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        fail(f"{file} is not valid JSON ({e}); fix it by hand first")


def write_settings(repo: Path, data: dict) -> None:
    file = repo / ".claude" / "settings.json"
    if not data:
        if file.exists():
            file.unlink()
        return
    file.parent.mkdir(exist_ok=True)
    # Claude Code writes these two keys last, in this order. Keeping the same
    # order means 'install' produces no diff on a developer's machine.
    for key in ("enabledPlugins", "extraKnownMarketplaces"):
        if key in data:
            data[key] = data.pop(key)
    # LF on every operating system, the same as Claude Code writes.
    with open(file, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def resolve_source(arg: str | None) -> dict:
    if arg is None:
        source = CONFIG["source"]
        if "OWNER" in json.dumps(source):
            fail("the source in kit.json is not filled in yet (OWNER/devkit). "
                 "Put the kit repository's GitHub address in kit.json or pass --source.")
        return source
    kind, _, value = arg.partition(":")
    if kind == "github" and value.count("/") == 1:
        return {"source": "github", "repo": value}
    if kind == "path" and Path(value).is_absolute():
        return {"source": "directory", "path": value}
    fail("--source must be github:OWNER/REPO or path:/absolute/path")


def packages(arg: str | None, default: list[str]) -> list[str]:
    chosen = [p.strip() for p in arg.split(",") if p.strip()] if arg else list(default)
    unknown = [p for p in chosen if p not in KNOWN]
    if unknown:
        fail(f"not in the kit: {', '.join(unknown)} (available: {', '.join(KNOWN)})")
    return chosen


def fix_gitignore(repo: Path) -> str | None:
    """Narrows .gitignore when it hides .claude/settings.json from git."""
    if not settings_ignored(repo):
        return None
    file = repo / ".gitignore"
    raw = ""
    if file.exists():
        with open(file, encoding="utf-8", newline="") as f:
            raw = f.read()
    newline = "\r\n" if "\r\n" in raw else "\n"  # keep the file's own line endings
    lines, changed = [], False
    for line in raw.splitlines():
        if line.strip() in IGNORES_EVERYTHING:
            if not changed:
                # Keep the repository's own comment when the rule already has one.
                has_comment = bool(lines) and lines[-1].lstrip().startswith("#")
                lines.extend(GITIGNORE_BLOCK[1:] if has_comment else GITIGNORE_BLOCK)
                changed = True
            continue
        lines.append(line)
    if not changed:
        return ("WARNING: git ignores .claude/settings.json, but not because of a single "
                "'.claude/' line in the root .gitignore. Check by hand: "
                "git check-ignore -v .claude/settings.json")
    with open(file, "w", encoding="utf-8", newline="") as f:
        f.write(newline.join(lines) + newline)
    if settings_ignored(repo):
        return "WARNING: .gitignore was narrowed but settings.json is still ignored. Check by hand."
    return ".gitignore narrowed: .claude/settings.json can now be committed."


def find_rules(lines: list[str]) -> tuple[int, int, int] | None:
    """(revision, first line, last line) of the managed team-rules block, if present."""
    start = revision = None
    for i, line in enumerate(lines):
        match = RULES_START.search(line)
        if match and start is None:
            start, revision = i, int(match.group(1))
        elif start is not None and RULES_END in line:
            return revision, start, i
    return None


def kit_rules() -> tuple[int, list[str]]:
    lines = TEMPLATE.read_text(encoding="utf-8").splitlines()
    found = find_rules(lines)
    if not found:
        fail(f"{TEMPLATE} has no team-rules block")
    revision, start, end = found
    return revision, lines[start:end + 1]


def rules_state(repo: Path) -> str:
    file = repo / "AGENTS.md"
    if not file.exists():
        return "no AGENTS.md; open Claude Code here and let it set the repository up"
    lines = file.read_text(encoding="utf-8").splitlines()
    revision, block = kit_rules()
    found = find_rules(lines)
    if not found:
        if any(line.strip().lower() == RULES_HEADING for line in lines):
            return f"written by an older kit (the kit has r{revision}); run sync"
        return "absent; run sync to add them"
    theirs, start, end = found
    if theirs > revision:
        return f"r{theirs}, newer than this copy of the kit (r{revision}); update the kit (git pull)"
    if theirs < revision:
        return f"r{theirs}, outdated (the kit has r{revision}); run sync"
    if lines[start:end + 1] != block:
        return f"r{theirs}, edited in this repository; run sync to restore, or move the change into the kit"
    return f"r{theirs}, current"


def copy_state(repo: Path, name: str) -> tuple[str, str]:
    """(state, description) of a file the kit copies whole: absent, unmanaged, newer, outdated, edited, current."""
    file = repo / name
    if not file.exists():
        return "absent", "absent"
    text = file.read_text(encoding="utf-8")
    template = COPIES[name].read_text(encoding="utf-8")
    ours = int(FILE_MARK.search(template).group(1))
    mark = FILE_MARK.search(text)
    if not mark:
        return "unmanaged", "has no kit marker; left alone"
    theirs = int(mark.group(1))
    if theirs > ours:
        return "newer", f"r{theirs}, newer than this copy of the kit (r{ours}); update the kit"
    if theirs < ours:
        return "outdated", f"r{theirs}, outdated (the kit has r{ours}); run sync"
    if text.splitlines() != template.splitlines():
        return "edited", f"r{theirs}, edited in this repository; run sync to restore, or move the change into the kit"
    return "current", f"r{theirs}, current"


def sync_rules(repo: Path) -> str | None:
    """Replaces the team-rules block of AGENTS.md. Returns what changed, or None."""
    file = repo / "AGENTS.md"
    with open(file, encoding="utf-8", newline="") as f:
        raw = f.read()
    newline = "\r\n" if "\r\n" in raw else "\n"  # keep the file's own line endings
    lines = raw.splitlines()
    revision, block = kit_rules()
    found = find_rules(lines)
    if found:
        theirs, start, end = found
        if theirs > revision:
            fail(f"AGENTS.md has team rules r{theirs}, this copy of the kit has r{revision}. "
                 "Update the kit (devkit update) instead of downgrading the repository.")
        before = f"r{theirs}"
        updated = lines[:start] + block + lines[end + 1:]
    else:
        heading = next((i for i, line in enumerate(lines) if line.strip().lower() == RULES_HEADING), None)
        if heading is None:
            before = "absent"
            while lines and not lines[-1].strip():
                lines.pop()
            updated = lines + ["", "## Team rules", ""] + block
        else:
            before = "unversioned"
            end = next((i for i in range(heading + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
            updated = lines[:heading + 1] + [""] + block + ([""] + lines[end:] if end < len(lines) else [])
    if updated == lines:
        return None
    with open(file, "w", encoding="utf-8", newline="") as f:
        f.write(newline.join(updated) + newline)
    return f"AGENTS.md team rules: {before} -> r{revision}"


def sync_copies(repo: Path) -> list[str]:
    changed = []
    for name, template in COPIES.items():
        state, description = copy_state(repo, name)
        if state in ("outdated", "edited"):
            with open(repo / name, encoding="utf-8", newline="") as f:
                newline = "\r\n" if "\r\n" in f.read() else "\n"
            with open(repo / name, "w", encoding="utf-8", newline="") as f:
                f.write(newline.join(template.read_text(encoding="utf-8").splitlines()) + newline)
            changed.append(f"{name}: {description.split(';')[0]} -> current")
        elif state in ("unmanaged", "newer"):
            print(f"{name}: {description}")
    return changed


def do_sync(repo: Path) -> None:
    if not (repo / "AGENTS.md").exists():
        fail(f"{repo} has no AGENTS.md; open Claude Code in it and let it set the repository up first")
    changed = [c for c in [sync_rules(repo)] if c] + sync_copies(repo)
    if not changed:
        print(f"Already current: the kit's text in {repo}")
        return
    for line in changed:
        print(line)
    print("Only the kit's own text changed. Review it (git diff) and commit it.")


def sync(args) -> None:
    do_sync(repo_path(args.repo))


def update(args) -> None:
    """Brings this machine and one repository up to the newest kit: pull, plugins, sync."""
    git = tool("git")
    if not args.no_pull and (KIT / ".git").exists():
        before = subprocess.run([git, "-C", str(KIT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout
        pulled = subprocess.run([git, "-C", str(KIT), "pull", "--ff-only", "--quiet"], capture_output=True, text=True)
        after = subprocess.run([git, "-C", str(KIT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout
        if pulled.returncode != 0:
            out = (pulled.stdout + pulled.stderr).strip().splitlines()
            print(f"Kit not pulled ({out[-1] if out else 'git pull failed'}); going on with this copy.")
        elif before != after:
            print(f"Kit updated: {before.strip()[:7]} -> {after.strip()[:7]}")
            # The rest must run with the new code, not with the old one already in memory.
            again = [sys.executable, str(Path(__file__).resolve()), "update", "--no-pull"]
            sys.exit(subprocess.run(again + ([args.repo] if args.repo else [])).returncode)
        else:
            print("Kit already at the newest commit.")
    inside = args.repo or subprocess.run([git, "rev-parse", "--show-toplevel"], capture_output=True).returncode == 0
    claude = shutil.which("claude")
    if claude:
        result = subprocess.run([claude, "plugin", "marketplace", "update", MARKETPLACE], capture_output=True, text=True)
        print(f"Marketplace {MARKETPLACE}: {'updated' if result.returncode == 0 else 'not registered on this machine'}")
    if not inside:
        print("Not inside a repository: nothing to sync. Run this again inside each repository that uses the kit.")
        return
    repo = repo_path(args.repo)
    enabled = [k for k, v in read_settings(repo).get("enabledPlugins", {}).items()
               if v and k.endswith(f"@{MARKETPLACE}") and k.split("@")[0] in KNOWN]
    for plugin_id in enabled if claude else []:
        result = subprocess.run([claude, "plugin", "update", plugin_id, "--scope", "project"],
                                cwd=repo, capture_output=True, text=True)
        out = (result.stdout + result.stderr).strip().splitlines()
        print(f"{plugin_id}: {'updated' if result.returncode == 0 else 'NOT updated'}"
              + (f" ({out[-1]})" if result.returncode != 0 and out else ""))
    if (repo / "AGENTS.md").exists():
        do_sync(repo)
    print("Open a new Claude Code session for the update to take effect.")


def asking() -> bool:
    """Questions are asked only of a person at a terminal. DEVKIT_ASK=1 or 0 overrides, for tests and scripts."""
    forced = os.environ.get("DEVKIT_ASK")
    if forced in ("0", "1"):
        return forced == "1"
    return sys.stdin.isatty() and sys.stdout.isatty()


def ask(question: str, default: bool, on_silence: bool | None = None) -> bool:
    """A yes/no question. Enter takes the default; no answer at all takes on_silence."""
    while True:
        try:
            answer = input(f"{question} [{'Y/n' if default else 'y/N'}] ").strip().lower()
        except EOFError:
            print()
            return default if on_silence is None else on_silence
        if not answer:
            return default
        if answer in ("y", "yes", "e", "evet"):
            return True
        if answer in ("n", "no", "h", "hayir", "hayır"):
            return False


UI_FILES = (".tsx", ".jsx", ".vue", ".svelte", ".astro", ".html", ".dart", ".xaml", ".razor", ".cshtml",
            ".storyboard", ".erb", ".blade.php", ".twig", ".hbs")


def user_interface(repo: Path) -> str | None:
    """A tracked file that shows the repository has a user interface, if there is one."""
    listed = subprocess.run([tool("git"), "-C", str(repo), "ls-files"], capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
    for name in listed.stdout.splitlines():
        if name.lower().endswith(UI_FILES) or name.endswith(("SwiftUI.swift", "ContentView.swift")):
            return name
    return None


def choose(repo: Path, current: set[str]) -> tuple[list[str], list[str]]:
    """Decides the packages. Only those named under "ask" in kit.json are a question;
    the rest follow the kit's defaults and what the repository is, and are only reported."""
    notes = CONFIG.get("packages", {})
    asked = CONFIG.get("ask", [])
    sign = user_interface(repo)
    on, off = [], []
    print(f"Packages for {repo.name}:\n")
    for p in KNOWN:
        what, cost = (notes.get(p) or ["", ""])[:2]
        if p in asked:
            continue
        if p == "core" or p in current or p in CONFIG["default_packages"] or (p == "ui" and sign):
            on.append(p)
            why = f" (found {sign})" if p == "ui" and sign and p not in current else ""
            print(f"  {p}: on{why}\n    {what}")
        else:
            print(f"  {p}: off\n    {what}\n    {cost}")
    for p in (p for p in KNOWN if p in asked):
        what, cost = (notes.get(p) or ["", ""])[:2]
        print(f"\n  {p} (optional)\n    {what}\n    {cost}")
        (on if ask(f"  Turn on {p}?", p in current) else off).append(p)
    print()
    return on, off


def plug(args) -> None:
    repo = repo_path(args.repo)
    if repo == KIT:
        fail("the kit cannot be plugged into itself; to try the working tree, run: "
             "claude --plugin-dir plugins/core")
    data = read_settings(repo)
    enabled = data.setdefault("enabledPlugins", {})
    current = {k.split("@")[0] for k, v in enabled.items() if v and k.endswith(f"@{MARKETPLACE}")}
    source = resolve_source(args.source)
    interactive = asking() and not args.yes and not args.packages
    if interactive:
        chosen, dropped = choose(repo, current)
    else:
        chosen, dropped = packages(args.packages, CONFIG["default_packages"]), []
        # Without questions and without a list, the defaults still follow what the repository is.
        if not args.packages and "ui" in KNOWN and "ui" not in chosen and user_interface(repo):
            chosen.append("ui")
    data.setdefault("extraKnownMarketplaces", {})[MARKETPLACE] = {"source": source}
    for p in chosen:
        enabled[f"{p}@{MARKETPLACE}"] = True
    turned_off = [p for p in dropped if enabled.pop(f"{p}@{MARKETPLACE}", None) is not None]
    write_settings(repo, data)
    note = fix_gitignore(repo)
    print(f"Plugged: {', '.join(chosen)} -> {repo}")
    if turned_off:
        print(f"Turned off: {', '.join(turned_off)}")
    if note:
        print(note)
    if interactive and shutil.which("claude") and ask(
            "Download the plugins on this machine now?", default=True, on_silence=False):
        download(repo)
        print("Next: review the change (git diff) and commit it, then open Claude Code in this "
              "repository. It will offer to set the repository up.")
        return
    print("Next: review the change (git diff) and commit it. Each developer then runs once "
          f"on their own machine: {PROG} install {repo}")
    print("Then open Claude Code in the repository; it will offer to set the repository up.")


def unplug(args) -> None:
    repo = repo_path(args.repo)
    data = read_settings(repo)
    enabled = data.get("enabledPlugins", {})
    ours = [k for k in enabled if k.endswith(f"@{MARKETPLACE}")]
    targets = [f"{p}@{MARKETPLACE}" for p in packages(args.packages, [])] if args.packages else ours
    removed = [k for k in targets if enabled.pop(k, None) is not None]
    left = [k for k in enabled if k.endswith(f"@{MARKETPLACE}")]
    if not left:
        data.get("extraKnownMarketplaces", {}).pop(MARKETPLACE, None)
    for key in ("enabledPlugins", "extraKnownMarketplaces"):
        if key in data and not data[key]:
            del data[key]
    write_settings(repo, data)
    print(f"Unplugged: {', '.join(k.split('@')[0] for k in removed) or 'nothing (it was not plugged)'} -> {repo}")
    if left:
        print(f"Still plugged: {', '.join(k.split('@')[0] for k in left)}")


def status(args) -> None:
    repo = repo_path(args.repo)
    data = read_settings(repo)
    market = data.get("extraKnownMarketplaces", {}).get(MARKETPLACE)
    enabled = {k.split("@")[0]: v for k, v in data.get("enabledPlugins", {}).items()
               if k.endswith(f"@{MARKETPLACE}")}
    print(f"Repository: {repo}")
    print(f"Marketplace: {json.dumps(market['source']) if market else 'not declared'}")
    for p in KNOWN:
        print(f"  {p:<12} {'on' if enabled.get(p) else ('off' if p in enabled else 'not plugged')}")
    for p in sorted(set(enabled) - set(KNOWN)):
        print(f"  {p:<12} plugged, but the kit has no such package (renamed or removed); "
              "run unplug, then plug again")
    for file in ("AGENTS.md", "CLAUDE.md", "docs/PROGRESS.md", "docs/architecture.md", "memory/INDEX.md"):
        print(f"  {file:<18} {'present' if (repo / file).exists() else 'missing'}")
    print(f"  {'team rules':<18} {rules_state(repo)}")
    for name in COPIES:
        print(f"  {name:<18} {copy_state(repo, name)[1]}")
    print(f"  settings.json {'can be committed' if not settings_ignored(repo) else 'CANNOT be committed (.gitignore hides it)'}")


def install(args) -> None:
    download(repo_path(args.repo))


def download(repo: Path) -> None:
    data = read_settings(repo)
    enabled = [k for k, v in data.get("enabledPlugins", {}).items() if v and k.endswith(f"@{MARKETPLACE}")]
    if not enabled:
        fail("the kit is not plugged into this repository; run 'plug' first")
    # A committed setting does not register the marketplace on this machine; do that first.
    source = data.get("extraKnownMarketplaces", {}).get(MARKETPLACE, {}).get("source", {})
    address = source.get("repo") or source.get("path") or source.get("url")
    if not address:
        fail(f"settings.json has no source for {MARKETPLACE}; run 'plug' first")
    claude = tool("claude")
    result = subprocess.run([claude, "plugin", "marketplace", "add", address, "--scope", "project"],
                            cwd=repo, capture_output=True, text=True)
    if result.returncode != 0:
        out = (result.stdout + result.stderr).strip().splitlines()
        fail(f"could not register the marketplace ({out[-1] if out else 'no output'}). "
             "Check that you can read the kit repository: gh auth login, gh auth setup-git")
    for plugin_id in enabled:
        if plugin_id.split("@")[0] not in KNOWN:
            print(f"{plugin_id}: SKIPPED (the kit has no such package; it was renamed or removed. "
                  "Run unplug, then plug again.)")
            continue
        result = subprocess.run([claude, "plugin", "install", plugin_id, "--scope", "project"],
                                cwd=repo, capture_output=True, text=True)
        out = (result.stdout + result.stderr).strip().splitlines()
        print(f"{plugin_id}: {'installed' if result.returncode == 0 else 'FAILED'}"
              + (f" ({out[-1]})" if result.returncode != 0 and out else ""))


def link(args) -> None:
    """Puts a 'devkit' command on PATH that points back at this copy of the kit."""
    if os.name == "nt":
        print(f"Add this folder to your PATH, then open a new terminal and type devkit:\n  {KIT / 'bin'}")
        return
    launcher = KIT / "bin" / "devkit"
    folder = Path(args.dir).expanduser() if args.dir else Path.home() / ".local" / "bin"
    target = folder / "devkit"
    if target.is_symlink() and target.resolve() == launcher.resolve():
        print(f"Already linked: {target} -> {launcher}")
    elif target.exists() or target.is_symlink():
        fail(f"{target} exists and is not this kit's command; remove it or pass --dir")
    else:
        folder.mkdir(parents=True, exist_ok=True)
        target.symlink_to(launcher)
        print(f"Linked: {target} -> {launcher}")
    if str(folder) not in os.environ.get("PATH", "").split(os.pathsep):
        print(f"{folder} is not on your PATH. Add it in your shell profile, then open a new terminal.")
    print("Try it inside a repository: devkit status")


def main() -> None:
    parser = argparse.ArgumentParser(prog=PROG, description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name, handler in (("plug", plug), ("unplug", unplug), ("status", status), ("install", install),
                          ("sync", sync), ("update", update)):
        p = sub.add_parser(name)
        p.add_argument("repo", nargs="?", help="the repository; default: the one you are standing in")
        if name in ("plug", "unplug"):
            p.add_argument("--packages", help="comma-separated package names")
        if name == "plug":
            p.add_argument("--source", help="github:OWNER/REPO or path:/absolute/path")
            p.add_argument("--yes", action="store_true", help="take the default packages without asking")
        if name == "update":
            p.add_argument("--no-pull", action="store_true", help="do not pull the kit itself first")
        p.set_defaults(handler=handler)
    p = sub.add_parser("link")
    p.add_argument("--dir", help="folder on your PATH to put the command in; default: ~/.local/bin")
    p.set_defaults(handler=link)
    args = parser.parse_args()
    args.handler(args)


if __name__ == "__main__":
    main()
