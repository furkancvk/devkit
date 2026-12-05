# Changelog

## Unreleased

- README: a section for an AI agent that is asked to install the kit from its address. It names the commands, the `.gitignore` check and the restart, so the result does not depend on the agent's reading of the rest. The commands were run in an empty repository: 0.2.0 installed from the marketplace and the next session offered the setup.

## core 0.2.0 (2026-12-05)

Delegation, enforced. Measured on one machine over 14 days: 174 of 298 subagents ran past 200K tokens of context and 271 ran on Opus; 279 of them came from sessions where the kit was not loaded, so the written rule never applied.

- Three agents, `core:senior` (Opus family), `core:worker` (Sonnet family) and `core:bulk` (Haiku family), carry their model, a context ceiling (`autoCompactWindow`: 200K, 200K, 100K) and a turn limit (150) in their definitions.
- New hook `agent-model` refuses an Agent tool call that names no model and no agent type of its own; such a call runs on the session's model.
- New hook `delegate-contract` gives every subagent the stop condition at start, so it no longer depends on the brief.
- `fable-orchestration` names model families instead of versions and routes to the three agents. The 200K ceiling stays; the skill now says why raising it costs more.
- The main session's compaction window is left alone: it is each developer's own setting (`/autocompact`).

Specs and architecture.

- New skill `architecture` (manual): writes `docs/architecture.md`, decision records under `docs/adr/` and `docs/specs/README.md`, by interview in a new project and from the code in an existing one.
- New skill `spec-audit` (manual): reports where specs, tests, code, boundaries and decision records disagree. Changes nothing.
- Team rules r2: where the repository has `docs/specs/`, the pull request that changes behaviour changes the spec and its tests carry the requirement IDs; where it has `docs/architecture.md`, a boundary moves only through an ADR; designs and plans are deleted after merge.
- `repo-setup` offers a CI check that runs Verify, includes the architecture checks in Verify, and handles a repository with no code yet.

The basics.

- New skill `baseline`: seventeen checklists that load only when the work touches their area (input, authentication and permissions, stored data, endpoints, reliability, performance and scale, operations, dependencies, forms and screens, flows, visual design and the theme, features built on a language model, more than one language, mobile apps, tests, code, architecture). Written after sessions that shipped a form without refusing a blank value: the model knows the rule and skips it unless "done" includes it.
- Every item restates a requirement of a published standard or a named work and names it in brackets; `references/sources.md` lists the sources and versions (OWASP ASVS 5.0.0, Top 10:2025 and API Top 10 2023, NIST SP 800-63B rev. 4, CWE Top 25 2025, WCAG 2.2, RFC 9110/9111/9457, the Google SRE book, the Twelve-Factor App, AWS Well-Architected, ISO/IEC 25010:2023, Fowler, Martin, Beck, OpenSSF Scorecard). The 81 ASVS references were checked against the standard's own requirements file. A test fails when an item has no source or names one that is not in the index.
- `architecture` works from the baseline's twelve structural rules and the ISO/IEC 25010 quality characteristics: each rule is kept and enforced or recorded as an exception, and each quality that matters gets a number and a check.
- Team rules r2 add three lines: check the change against `core:baseline` before calling it done, write the least code that does the job, and write for a reader who is busy.
- The spec format asks a requirement that takes input or needs a permission to name its failing cases.

User interfaces.

- Two baseline lists: `ux.md` (the Nielsen Norman Group heuristics, GOV.UK Design System patterns, Laws of UX, WCAG 2.2 thresholds) and `design.md` (one theme file in three layers, no raw values in components, components with their own states and accessibility, a look derived from the subject).
- `architecture` writes `docs/design.md` where there is a user interface: the direction, the single theme file, the components, and the check that keeps raw values out. The user chooses the direction from two or three proposals; the rest is decided and written down.
- Team rules r2: interface work starts from `docs/design.md` and stays inside its theme file and components.

Product, language and comments.

- `architecture` writes `docs/product.md`: the problem, the users, what success looks like, what is left out, and the roadmap as Now, Next and Later.
- Team rules r2: everything in the repository is in English (code, names, comments, commit and log messages); text shown to users comes from translation files. No comments by default, only a short one where the reason cannot be seen in the code.
- Setup adds CI jobs for committed secrets, vulnerable dependencies, dependency updates and static analysis, with third-party actions pinned to a commit.

The kit keeps repositories current.

- `memory/README.md` and `docs/specs/README.md` carry a `kit:file` marker with a revision, like the team rules. `devkit status` reports each; `devkit sync` replaces the outdated and the edited ones and leaves a file without the marker alone.
- New command `devkit update`: pulls the kit, updates the marketplace and the plugins on this machine, then syncs the repository.
- The session-start hook compares the revisions in the repository with the kit's own and, when the repository is behind, tells the agent to offer the update. `repo-setup` on a repository that is already set up replaces only the kit's own text and adds what is new.
- `devkit status` and `devkit sync` now work inside the kit's own repository.

Fewer questions.

- Setup no longer asks about what the kit has rules for: the structure documents, the project memory, the CI check and the rules for high-risk areas are set up and reported. It asks only what it cannot know, and every question says what the thing does and what it costs.
- `devkit plug` asks only about packages that are a matter of taste (`caveman`), with an explanation under the question. `ui` is turned on when the repository has a user interface.
- `architecture` adopts the twelve structural rules without asking about each, proposes the quality targets once for correction, and puts to the user only the decisions whose options differ in a way they would care about.

Project memory.

- `repo-setup` starts a `memory/` folder at the root of the repository: `README.md` (how it works, for any agent or person), `INDEX.md`, and one thread per topic under `threads/`, each a summary plus a dated, append-only log. Threads link to each other with `[[name]]`, so the folder opens as an Obsidian vault. Team rules r2 tell the agent to read a topic's thread before working on it and to add an entry when it finishes or stops. The idea comes from avenoxai/avenoxbeyin.

One flow instead of commands to remember.

- The session-start hook notices a plugged repository that was never set up (no kit team-rules block in `AGENTS.md`) and tells the agent to offer the setup. Declining for good writes `.claude/kit-setup-declined`.
- `repo-setup` is the single entry point: it asks once what to turn on (structure documents, project memory, CI check, rules for high-risk areas, optional packages), hands over to `architecture` when that is chosen, and turns packages on and off with `claude plugin install` and `claude plugin disable`. It and `architecture` can now be started by the agent, not only by typing the command.
- `devkit plug` asks about each optional package when run in a terminal and then offers to download the plugins; running it again shows the current state and turns packages on or off. `--yes` and `--packages` ask nothing, and nothing is asked when it is not a terminal.
- The README leads with the path that needs nothing but Claude Code (`claude plugin marketplace add`, `claude plugin install`); the `devkit` command is the convenience on top.

The `devkit` command.

- `bin/devkit` is the same program as `bin/kit.py` under a name that can sit on PATH; `devkit link` puts it in `~/.local/bin`. Every command now takes the repository as an optional argument and defaults to the one you are standing in, from any folder inside it: `cd my-app && devkit plug`.

Optional package.

- `caveman` (JuliusBrussee/caveman v5.1.0, pinned to a commit, Apache-2.0): a terse, answer-first voice for replies. Off by default; it adds four Node hooks, 23 skills and about 2,000 tokens per session.

Team rules can be updated.

- The team rules in `AGENTS.md` sit between `kit:team-rules` markers with a revision number. `kit.py status` reports the block as current, outdated, edited or unversioned; the new `kit.py sync` replaces that block and nothing else.

To take this version in a plugged repository: update the plugin, run `bin/kit.py sync <repo>`, and commit the change to `AGENTS.md`.

## core 0.1.1 (2026-11-23)

Findings from the first run of `repo-setup` on a real repository (a .NET, React and Expo monolith):

- `repo-setup` now checks statements from READMEs and status notes against the repository before copying them; the first run carried over a folder and a branch description that no longer existed.
- The verify step says what to do in a repository with several packages or stacks.
- The secret-file step also denies the usual untracked names (`.env`, `.env.local`) when absent, never denies tracked non-secret configuration, and prints the rules when editing the settings file is refused.
- `kit.py plug` no longer adds a second comment line when the `.claude/` ignore rule it replaces already has one above it.

## 0.1.0 (2026-11-23)

- Packages: `core` (grill-me, grilling, handoff, fable-orchestration, repo-setup, session-start progress hook), `ui` (frontend-design, webapp-testing), and `superpowers` v7.0.2 pinned to a commit.
- `bin/kit.py`: plug, unplug, status, install. Touches only `.claude/settings.json` and, when needed, `.gitignore`; never commits.
- `repo-setup`: writes `AGENTS.md`, `CLAUDE.md` and `docs/PROGRESS.md` from templates, defines a verify command that runs on Windows, macOS and Linux and is quiet on success, adds deny rules for secret files, and offers path-scoped rules for high-risk code.
- Team rules in the `AGENTS.md` template: build only what was asked, change only what the task needs, keep changes small, verify before done, never weaken a test to pass it, ask before anything hard to undo, justify new dependencies, no worktrees unless asked, delete plans after merge, one task per subagent, keep output out of the context.
- `fable-orchestration`: one task per delegate with a ceiling of about 200K tokens or 100 tool calls, a stop condition in every brief, output kept out of the context.
- Session-start hook shows the top of `docs/PROGRESS.md`; runs through the cross-platform wrapper from superpowers and uses shell builtins only.
- `bin/usage.py`: local usage report by model, main session versus subagent, context size and project.
- Tests for `kit.py`, the hook and the manifests; CI on Windows, macOS and Linux.
- Files read by agents are in English. `KULLANIM.md` is a Turkish user guide.
