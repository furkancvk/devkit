# Architecture

A Claude Code plugin marketplace and one Python script. Two qualities must not be lost: it runs anywhere Claude Code runs, with nothing else installed, and nothing it puts into a session is the kit's unsupported opinion.

What is being built is in `docs/product.md`; the reasons behind past choices are in `memory/`.

## Shape

- The marketplace (`.claude-plugin/marketplace.json`): Claude Code fetches packages from this repository, or from a pinned commit of someone else's.
- `plugins/core`: skills (Markdown the model reads), three agents (model, context ceiling and turn limit in their definitions), three hooks (shell scripts the harness runs).
- `bin/kit.py`: a command the user runs. It edits two keys of a repository's `.claude/settings.json`, narrows `.gitignore`, and replaces the kit's own text in the repository.

## Modules

| Module | Owns | May depend on |
| --- | --- | --- |
| `plugins/core/hooks/` | What the harness runs: the setup and update offer, the progress note, the model check on Agent calls, the stop condition for subagents | shell builtins only |
| `plugins/core/agents/` | The three delegate tiers | nothing |
| `plugins/core/skills/` | Instructions and templates | each other by skill name (`core:baseline`), never by path |
| `plugins/core/skills/baseline/references/` | The checklists and `sources.md` | published sources |
| `bin/` | The command and the usage report | the Python standard library, `git`, and `claude` when present |
| `tests/` | The checks | the standard library |

## Boundaries

- Hooks use shell builtins only, make no network call and write no file. Enforced by: review only; the tests run each hook with an ordinary PATH.
- Hook scripts have no file extension and are started through `run-hook.cmd`. Enforced by: `test_hook_scripts_have_no_extension_and_hooks_json_is_valid`.
- Every third-party package is pinned to a full commit. Enforced by: `test_marketplace_packages_exist_and_defaults_are_known`.
- Every checklist item names a source that is listed in `sources.md`, and a list stays under 550 words. Enforced by: `test_baseline_names_every_checklist_it_ships`.
- Text copied into repositories carries a revision that is raised whenever the text changes. Enforced by: `test_revisions_are_raised_when_the_kits_text_changes`.
- Agents name a model family, never a dated model id, and carry their limits. Enforced by: `test_every_kit_agent_pins_a_model_and_its_limits`.
- `bin/kit.py` never commits, pushes, or touches a file outside the two settings keys, `.gitignore` and the kit's own text. Enforced by: the plug, sync and copied-file tests.
- Files the model reads are in English; `KULLANIM.md` is the Turkish guide for people. Enforced by: review only.

## Stack

- Markdown, POSIX shell and a `cmd` polyglot wrapper for the plugin; Python 3.9+ standard library for the command. No dependency to install, by decision: see `memory/threads/setup-flow.md`.

## Quality bar

- Compatibility: Windows (Git Bash), macOS, Linux; Python 3.9 to 3.13. Checked by: `.github/workflows/test.yml`.
- Cost per session: the always-on text of `core` stays near 1,200 tokens. Checked by: `claude --plugin-dir plugins/core plugin details core`.
- Tests: every behaviour of `kit.py` and every hook has a test; a skill's behaviour is checked by a real session before release and noted in the changelog.

## Not decided yet

- Whether to add evaluation cases for skills (`claude plugin eval`). Declined for now by the owner.
