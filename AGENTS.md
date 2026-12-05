# devkit

A kit for building software with Claude Code: a plugin marketplace (skills, agents, hooks) plus a small command that plugs it into a repository. People who use it never edit this repository; they receive what is released from `main`.

## Commands

- Setup: none. Python 3.9+ and git; the tests use the standard library only.
- Verify: `python3 -m unittest discover -s tests` (kit.py, the hooks, the agents, the manifests, the checklists' sources). Must pass on Windows, macOS and Linux; CI runs all three.
- Also before a pull request, where Claude Code is installed: `claude plugin validate .` and `claude plugin validate plugins/core`.
- Try the working tree in a session: `claude --plugin-dir plugins/core` in any other repository. The kit cannot be plugged into itself.

## Layout

- `plugins/core/`: the kit's own package. `skills/`, `agents/`, `hooks/`.
- `plugins/ui/`: third-party skills, unchanged.
- `.claude-plugin/marketplace.json`: the packages, including third-party ones pinned to a commit.
- `bin/kit.py` (also `bin/devkit`): plug, unplug, status, install, sync, update, link. `bin/usage.py`: local usage report.
- `tests/test_kit.py`: everything that is tested.
- What is being built and in what order: `docs/product.md`
- How it is built and which boundaries it keeps: `docs/architecture.md`
- The project's story so far, one thread per topic: `memory/` (start at `memory/INDEX.md`)
- For users: `README.md` (English), `KULLANIM.md` (Turkish). Keep the two in step.

## Do not touch

- Bundled third-party skills (`plugins/ui/`, and `grill-me`, `grilling`, `handoff` in core) without recording the change in `THIRD_PARTY.md`.
- A pinned commit in `marketplace.json` without reading the diff of what it brings.

## Domain terms

- package = a plugin in the marketplace (`core`, `ui`, `superpowers`, `caveman`)
- plug = write the two settings keys that point a repository at the kit
- the kit's text = what is copied into a repository and kept current by `sync`: the team rules, `memory/README.md`, `docs/specs/README.md`
- baseline = the checklists under `plugins/core/skills/baseline/references/`

## Team rules

<!-- kit:team-rules r2: this block belongs to the kit. Do not edit it here; change it in the kit and run `bin/kit.py sync`. -->
These rules are the same in every repository that uses the kit.

- Build only what was asked. No extra features, options, abstractions, or error handling for cases that cannot happen. If a simpler solution exists, say so before building.
- Write the least code that does the job. Use what the language, the framework and this codebase already have before writing your own, and when it works, reread the diff and remove what it does not need.
- Change only what the task needs. Do not reformat, rename, or refactor nearby code, and match the existing style. Remove only what your own change made unused; report other dead code instead of deleting it. Every changed line should trace back to the request.
- Keep changes small: one concern per branch and pull request. If a diff grows past what one person can review in one sitting, split it.
- Before saying work is done, run the Verify command listed under Commands. Do not report success without seeing its output; if it is red, say it is red.
- Before calling work done on code that takes input, checks identity or permissions, stores data, exposes an endpoint, or shows or styles a screen, load `core:baseline` and check the change against the lists that apply; the same before work that calls another service or changes structure. Say in one line per part what you checked.
- Never make a test pass by deleting it, loosening its threshold, or hiding the failure. If behaviour changes on purpose, write down why and what the new expectation is.
- Stop and ask before anything that is hard to undo: a destructive migration, deleting data or branches, rewriting history, changing an authentication or permission model, breaking a public contract.
- Do not add a dependency without saying what it is for, and check that it is maintained and its licence fits the project.
- When a meaningful piece of work is finished, update `docs/PROGRESS.md`: what was done, what is open, the next step. Where the repository has `memory/`, read a topic's thread before you start work on it, and add a dated entry to it when you finish or stop, as `memory/README.md` describes: what was decided, what was tried and dropped, what was learned that the code does not show.
- For small work (a one-file fix, a typo, a comment, a rename) skip brainstorming and planning; do it and verify. Work that spans several files or changes behaviour gets a plan first.
- Do not create git worktrees unless the developer asks for one. Work on a branch in the current checkout.
- Where the repository has `docs/specs/`, behaviour is specified there, in the format its `README.md` gives. A design that changes behaviour lists the requirements it adds, changes and removes, by ID. The pull request that changes the behaviour also changes the spec, and its tests carry the requirement IDs. When spec and code disagree, say which one is wrong; do not quietly follow either.
- Where the repository has `docs/architecture.md`, read it before adding a module, a dependency between modules, or an external dependency, and keep its boundaries. If the work needs a boundary to move, stop and propose an ADR in `docs/adr/` first.
- Design and plan documents under `docs/superpowers/` are working files. By the time the work is merged, its requirement changes are in `docs/specs/` and its lasting decisions are in `docs/adr/`; delete the design and the plan.
- When spawning subagents, follow `core:fable-orchestration`: use `core:senior`, `core:worker` or `core:bulk`, or pass the model explicitly, so no subagent runs on the session's model by accident. Give each subagent one task with a clear end; when it stops, the next task goes to a fresh one.
- Keep command output out of the context. Use quiet flags and show failures only; filter a log instead of printing it; read the part of a file you need, not the whole file. Everything printed is re-read on every later step.
- For work on the interface, read `docs/design.md` first where the repository has one, and stay inside it: take every colour, size, font and duration from the theme file it names, build screens from the components it lists, and add a variant to a component rather than a styled copy. Do not decide by general taste.
- Passwords, keys, and personal data never go into the repository, settings files, or instruction files.
- Write for a reader who is busy. Give the answer or the result first, then only what they need in order to act on it. Do not restate the request, narrate your steps or close with a summary of what you just said. The same goes for commit messages, pull request descriptions and documents.
- Everything in the repository is in English: code, names, comments, commit messages, log messages, and the files written for agents (this file, `docs/PROGRESS.md`, plans, specs). Text shown to product users is in the product's languages and comes from translation files, not from strings in the code. Reply to the developer in the language they write in.
- Do not write comments by default. Add a short one only where the reason cannot be seen in the code: a constraint from outside, a workaround, a choice that looks wrong and is not. Never a comment that says what a line does or that describes your change. Leave existing comments as they are.
<!-- kit:team-rules end -->
