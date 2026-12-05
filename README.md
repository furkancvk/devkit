# devkit

A small, opinionated kit for building software with Claude Code. You plug it into a repository with one command and unplug it with another. The skills live here, not in your repositories: a repository only carries two settings that point at the kit.

Türkçe kullanım kılavuzu: [KULLANIM.md](KULLANIM.md).

## What you get

| Package | Contents | Where to turn it on |
| --- | --- | --- |
| `superpowers` | [obra/superpowers](https://github.com/obra/superpowers) v7.0.2, pinned to a commit: design, plan, test-first, debugging, verify-before-done, and a session-start check that makes the agent look for a skill before it acts | every repository |
| `core` | Skills: `grill-me`, `grilling`, `handoff`, `fable-orchestration`, `repo-setup`, `architecture`, `spec-audit`, `baseline`. Agents: `senior`, `worker`, `bulk`. Three hooks: progress notes at session start, and two that enforce the delegation policy | every repository |
| `ui` | `frontend-design`, `webapp-testing` | repositories with a user interface |
| `caveman` | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) v5.1.0, pinned to a commit: a terse, answer-first voice for the agent's replies. Optional and off by default; it brings four hooks that need Node, 23 skills and about 2,000 tokens per session | where the team wants shorter replies than the team rule gives |

What the kit adds on top of the skills it bundles:

- **Rules that are always loaded.** `repo-setup` writes an `AGENTS.md` with a short set of team rules: build only what was asked, change only what the task needs, keep changes small, verify before saying done, ask before anything hard to undo.
- **State that survives a cleared session.** The agent keeps `docs/PROGRESS.md` current, and the hook shows its top at the start of every session, including after `/clear`.
- **A delegation policy that keeps token use down, and is enforced.** One task per subagent, the cheapest model that can carry the work, command output kept out of the context. The policy names model families (`opus`, `sonnet`, `haiku`), not versions, so it follows new models. Three agents carry their model, a context ceiling and a turn limit; a hook refuses a subagent call that would silently run on the session's model; another gives every subagent its stop condition.
- **The basics, checked instead of assumed.** A model that is asked for a form builds the form; it does not try it with a blank name or with another user's id. `baseline` holds seventeen short checklists: input, authentication and permissions, stored data, endpoints, reliability, performance and scale, operations, dependencies, forms and screens, flows, visual design and the theme, features built on a language model, more than one language, mobile apps, tests, code, and architecture. They are not the kit's opinion: every item restates a requirement of a published standard or a named work (OWASP ASVS 5.0.0, MASVS 2.1.0 and the Top 10 for LLM Applications, NIST SP 800-63B, WCAG 2.2, Unicode CLDR, the W3C internationalisation notes, the Nielsen Norman Group heuristics, the GOV.UK Design System, the Google SRE book, the Twelve-Factor App, Fowler, Martin) and names it. A list loads only when the work touches its area, a team rule makes it part of "done", and each item is a question, not an order to add code.
- **An interface with one theme and a point of view.** Where there is a user interface, setup writes `docs/design.md`: the design direction (chosen by you from two or three proposals drawn from the subject, not from a default look), the single theme file every colour, size, font and duration comes from, in three layers (raw values, roles, component values), and the components screens are assembled from. A check keeps raw values out of components. The `ui` package's `frontend-design` skill supplies the designer's eye; the kit makes its decisions last from one session to the next.
- **A memory the project keeps for itself.** `repo-setup` starts a `memory/` folder at the root of the repository: an index and one linked thread per topic, each with a summary of where it stands and a dated log of what was decided, what was tried and dropped, and what was learned. It is plain Markdown with its own README, so an agent that has never heard of this kit can read and continue it, and it opens as an Obsidian vault.
- **Specs and architecture that stay true.** `superpowers` writes a design and a plan per change and then moves on. The kit adds what outlives the change: `docs/specs/` (behaviour as numbered requirements, updated in the same pull request as the code, with the IDs in the tests), `docs/architecture.md` (modules, boundaries, and the check that enforces each one) and `docs/adr/`. Small work touches none of them.
- **A way to measure.** `bin/usage.py` reads your local transcripts and shows where usage went.

## Install

The kit is a Claude Code plugin marketplace: Markdown, three agents and three hooks written with shell builtins. It needs no runtime of its own, so it works in any repository, whatever the stack. There are two ways to plug it in.

**With nothing but Claude Code.** Open Claude Code in the repository and say "install https://github.com/furkancvk/devkit in this project"; it follows the section for agents below. Or run the commands yourself:

```bash
claude plugin marketplace add furkancvk/devkit --scope project
claude plugin install core@devkit --scope project
claude
```

**With the `devkit` command** (needs git and Python 3.9+), which also narrows a `.gitignore` that hides the settings file, reports status, and keeps the team rules current:

```bash
git clone https://github.com/furkancvk/devkit ~/.devkit
~/.devkit/bin/devkit link          # puts the devkit command on your PATH (macOS, Linux)

cd ~/code/my-app
devkit plug                        # asks which packages to turn on, then offers to download them
```

`devkit plug` does not ask about what the kit has already decided. `core` and `superpowers` are on, `ui` is turned on when the repository has a user interface, and each is listed with a line on what it does. Only a package that is a matter of taste is a question, today `caveman`, with what it does and what it costs printed under it. Running the command again shows the current state and is how you turn that package off. `--yes` asks nothing; `--packages core,ui` names them. On Windows, add the kit's `bin` folder to PATH instead of `link`. Every command takes the repository as an optional argument; without it, the repository you are standing in is used.

Either way the result is two keys in the repository's `.claude/settings.json` (`extraKnownMarketplaces`, `enabledPlugins`). Nothing is committed for you: review the diff and commit it. Each developer downloads the plugins once on their own machine (`devkit install`, or the two `claude plugin` commands above), then opens Claude Code in the repository and accepts the folder trust prompt. A committed setting alone does not download a plugin.

**Then open Claude Code. There is nothing to remember.** At the start of the first session the kit notices that the repository is not set up and Claude asks whether to do it. If you agree, it sets up everything the kit has rules for without asking about each piece:

- `AGENTS.md`, `CLAUDE.md` (the single line `@AGENTS.md`) and `docs/PROGRESS.md`;
- a verify command, the CI check that runs it, and deny rules for secret files;
- the project memory: `memory/README.md`, `memory/INDEX.md` and the first thread, `memory/threads/project.md`, at the root of the repository;
- the structure documents: `docs/product.md` (what is being built, for whom, and the roadmap as Now, Next, Later), `docs/architecture.md`, decision records, `docs/specs/`, and `docs/design.md` where there is a user interface;
- CI jobs for what tools check better than a reader: committed secrets, vulnerable dependencies, dependency updates, static analysis;
- path-scoped rules for the high-risk code it finds.

It asks only what it cannot know: in a new project, what is being built and the few decisions that are yours (the stack where the options really differ, the design direction); and whether you want `caveman`. Each question says what the thing does and what it costs. It ends with a list of what it set up and how to undo each item, shows the diff and stops. You can start the same flow yourself with `/core:repo-setup`, and decline it for good; then you are not asked again.

Later, `/core:architecture` records a new structural decision and `/core:spec-audit` reports where specs, tests, code and boundaries have drifted apart.

## If you are an AI agent asked to install this kit

Someone opened Claude Code in their project and told you to install or use this repository. Do exactly this; do not copy any file of the kit into their repository.

1. Check that you are Claude Code and that the current folder is inside a git repository. Other agents cannot load these packages: say so and stop.
2. Run, from the root of their repository:

   ```bash
   claude plugin marketplace add furkancvk/devkit --scope project
   claude plugin marketplace update devkit
   claude plugin install core@devkit --scope project
   claude plugin install superpowers@devkit --scope project
   ```

   Also install `ui@devkit` if the repository has a user interface. Install `caveman@devkit` only if the user asks for shorter replies; tell them it needs Node and adds about 2,000 tokens to every session.
3. Run `git check-ignore -q .claude/settings.json`. If it succeeds, the settings file is hidden from git and teammates would never get the kit. Replace the rule that ignores `.claude/` in `.gitignore` with these four lines and show the change:

   ```gitignore
   **/.claude/*
   !/.claude/settings.json
   !/.claude/rules/
   !/.claude/skills/
   ```

4. Show `git diff`. Do not commit; that is the user's decision.
5. Tell the user to close this session and open a new one in the same folder. The packages load only in a new session, and that session offers to set the repository up. Do not try to run the setup in this session.

If a command fails, report its output. Do not work around it.

## Everyday commands

```bash
devkit status
devkit update                      # pull the kit, update the plugins on this machine, sync this repository
devkit sync                        # only bring the kit's own text in this repository up to date
devkit unplug --packages ui        # one package
devkit unplug                      # the whole kit
~/.devkit/bin/usage.py --days 7    # where did usage go
```

Three pieces of the kit's text are copied into a repository, because a plugin cannot ship text that is always loaded and files in the repository can: the team rules in `AGENTS.md` (between two `kit:team-rules` comment lines), `memory/README.md` and `docs/specs/README.md` (each with a `kit:file` marker). Each carries a revision number. `status` says whether each is current, outdated or edited; `sync` replaces exactly those and nothing else.

The kit keeps itself current in two ways. `devkit update` does everything in one step. Without the command, update the plugin (`claude plugin marketplace update devkit`, then `claude plugin update core@devkit --scope project`); at the start of the next session the kit sees that the repository's copies are older than its own and Claude offers to bring them up to date.

To turn a package off on your own machine only, leave the repository alone and put this in `.claude/settings.local.json`:

```json
{ "enabledPlugins": { "superpowers@devkit": false } }
```

Open Claude Code inside the repository, not in a parent folder: a session started above the repository does not load the kit.

## What runs on your machine

- Three hooks, all in `plugins/core/hooks/`. They use shell builtins only, make no network call and write no file.
  - `progress-context`, at session start: prints up to 80 lines or 4,000 characters of `docs/PROGRESS.md`, and, while `AGENTS.md` has no kit team-rules block, one paragraph telling the agent to offer the setup. It prints nothing once the repository is set up and has no progress file, or when `.claude/kit-setup-declined` exists.
  - `agent-model`, before each Agent tool call: refuses the call when it names no `model` and no agent type of its own, because it would run on the session's model. Every other call passes, and so does any input the script cannot read.
  - `delegate-contract`, when a subagent starts: adds five sentences telling it to do one task, stop and report at about 100 tool calls, and keep output short.
- `bin/kit.py` and `bin/usage.py` run only when you call them. `usage.py` reads `~/.claude/projects` and sends nothing anywhere.
- The `superpowers` package is fetched from its own repository at the commit pinned in `.claude-plugin/marketplace.json`, and brings its own session-start hook. Read it before you trust it; skills are instructions that run with your agent's permissions.
- The optional `caveman` package is fetched the same way and runs four hooks of its own with Node: at session start, when a subagent starts, on every prompt and at session end. They set the reply style and keep a local count; the copy pinned here was read for network calls and none were found in those hooks.

## Platforms

Written for Windows, macOS and Linux. The test suite runs on all three in CI (`.github/workflows/test.yml`), on Python 3.9 and 3.13, and covers `kit.py`, the hooks, the agents and the manifests. End-to-end sessions with Claude Code have been run on Linux only, and `repo-setup` has been run on one real repository so far (a .NET, React and Expo monolith); reports from Windows, macOS and other stacks are welcome.

On Windows the hooks run through `run-hook.cmd`, which finds the bash that ships with Git for Windows. If no bash is found the hooks are skipped silently and the rest of the kit works.

## Maintaining the kit

- When you change text that is copied into repositories (the team rules in `templates/AGENTS.md`, `templates/memory/README.md`, `templates/specs-README.md`), raise the revision in its marker; a test fails until you do. Repositories pick the change up with `devkit update`, or are offered it at the next session.
- Change skills only here. A change reaches developers when you raise `version` in `plugins/<package>/.claude-plugin/plugin.json`; they pull it with `claude plugin marketplace update devkit` and `claude plugin update core@devkit`. Nothing updates on its own.
- Third-party content is pinned; sources, commits and local changes are listed in [THIRD_PARTY.md](THIRD_PARTY.md). When you bump a pin, read the diff first.
- New hooks and scripts follow the same rule as the existing one: no external commands beyond shell builtins, and no `.sh` in the file name.
- Before a release: `python -m unittest discover -s tests`, `claude plugin validate .`, and `claude plugin validate plugins/<package>` for each package. Write the change into [CHANGELOG.md](CHANGELOG.md).
- To rename the kit, change `name` in `.claude-plugin/marketplace.json` and `marketplace` in `kit.json`, then replace the name in the docs. Do this before repositories are plugged in; afterwards every repository's settings file carries the old name.

## Limits

- Claude Code only. Codex and other agents read `AGENTS.md` and `memory/` but not these packages.
- The kit is not on npm, PyPI or Homebrew. It does not need to be: Claude Code fetches it from this repository, and the `devkit` command is a convenience that needs Python.
- Whether a skill fires is the model's choice. `superpowers` pushes hard on that choice but cannot guarantee it. Anything that must hold belongs in CI.
- The kit does not enforce verification with a hook; the rule lives in `AGENTS.md`, and `repo-setup` offers the CI check that makes it binding.
- What is enforced by the harness: which model a subagent runs on, its context ceiling and its turn limit. What is not: that a delegate stops at 100 tool calls (it is told to; the turn limit of 150 is the backstop), and that specs match code (`/core:spec-audit` reads and reports; boundaries become binding when `docs/architecture.md` ties them to a check that runs in Verify).
- The agents' context ceiling needs Claude Code 2.1.296 or later; older versions ignore it. On Windows without bash the hooks are skipped silently.

## Sources and licences

Most of the skills here were written by other people. This kit selects them, pins them, and adds the glue around them.

| What | Author and source | Licence | Changed here |
| --- | --- | --- | --- |
| superpowers (15 skills, session-start hook) | Jesse Vincent, [obra/superpowers](https://github.com/obra/superpowers) | MIT | Not copied; fetched at a pinned commit. `run-hook.cmd` is copied unchanged |
| grill-me, grilling, handoff | Matt Pocock, [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | grill-me calls the plugin-namespaced skill name |
| fable-orchestration | Avenox, [avenoxai/avenoxskills](https://github.com/avenoxai/avenoxskills) | MIT | GPT and Codex routing removed; rules 7 to 9 added; tiers named by model family and routed to the kit's agents |
| caveman (optional) | Julius Brussee, [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Apache-2.0 | Not copied; fetched at a pinned commit |
| frontend-design, webapp-testing | Anthropic, [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 | Unchanged |
| Two team rules ("build only what was asked", "change only what the task needs") | Ideas from Andrej Karpathy's notes on LLM coding pitfalls, as collected in [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | n/a | Restated in this kit's own words; no text copied |

Exact commits and the licence texts are in [THIRD_PARTY.md](THIRD_PARTY.md) and [`licenses/`](licenses). The `baseline` checklists restate requirements of published standards, each named in [`sources.md`](plugins/core/skills/baseline/references/sources.md); the project memory takes its idea from [avenoxai/avenoxbeyin](https://github.com/avenoxai/avenoxbeyin).

Everything else in this repository (`repo-setup`, `architecture`, `spec-audit`, `baseline`, the agents, the hooks, `bin/`, the tests, the templates) is the kit's own and is MIT ([LICENSE](LICENSE)).

This is an independent project. It is not affiliated with or endorsed by Anthropic or by any of the authors above.
