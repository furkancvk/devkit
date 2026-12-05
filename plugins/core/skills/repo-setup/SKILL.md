---
name: repo-setup
description: Sets a repository up for the kit in one pass - asks what to turn on, then writes AGENTS.md, CLAUDE.md, a verify command and its CI check, docs/PROGRESS.md, the project memory, the structure documents, secret-file protection and rules for high-risk areas. Use when the user asks to set the repository up (/core:repo-setup), or when the session-start note says the repository is not set up and the user agrees.
argument-hint: "(optional) one-sentence description of the repository"
---

# Repository setup

Make this repository ready to work with the kit. This is the one entry point: the user should not need to know any other command. You ask once what to turn on, then do all of it.

The templates are in the `templates/` folder next to this file. Never overwrite an existing file: read it, add what is missing, and show the difference.

Everything you write into these files is in English, whatever language the existing notes are in. Translate; do not drop content. Keep product names and non-English domain words as they are and list them under "Domain terms".

## What is asked and what is not

The rules and documents this skill sets up come from the kit and from the standards it cites. They are not preferences, so do not ask about them: set them up and say what you did. Ask only what the user alone can know.

**Not asked, always done:** `AGENTS.md`, `CLAUDE.md`, `docs/PROGRESS.md`, the Verify command and its CI check, secret-file protection, the project memory in `memory/`, the structure documents (`docs/architecture.md`, decision records, the spec folder), and rules for the high-risk areas you can see in the code.

**Not asked, decided from the repository:** the `ui` package. Turn it on if the repository has a user interface, or will have one according to `docs/architecture.md`; leave it off otherwise.

**Asked:**

1. Each optional package the kit marks as a matter of taste. Today that is `caveman`: shorter replies from the agent. Ask once, and only if it is off.
2. In a new project, what is being built. That interview belongs to `core:architecture`.
3. A fact you looked for and could not find, such as the stack of a repository with no code.

Under every question, put one or two lines that say what the thing does and what it costs, so that nobody has to ask what it is. For `caveman`: "Answers come first, without greeting or recap, in short sentences; code, commits and documents are left as they are. It needs Node on each developer's machine and adds about 2,000 tokens to every session. You can turn it off again at any time."

To turn a package on or off, run the command; do not edit the plugin lines of `.claude/settings.json` by hand. The marketplace name is the key under `extraKnownMarketplaces` in that file.

- On: `claude plugin install <package>@<marketplace> --scope project`
- Off: `claude plugin disable <package>@<marketplace> --scope project`

A package turned on or off takes effect in the next session.

If the user declines the whole setup and does not want to be asked again, create the empty file `.claude/kit-setup-declined` and stop.

## A repository that is already set up

If `AGENTS.md` already has a `kit:team-rules` block, this is an update, not a setup. Change only the kit's own text and add what is new:

1. Replace the team-rules block in `AGENTS.md` (the two marker lines and everything between them) with the one in `templates/AGENTS.md`.
2. Replace `memory/README.md` with `templates/memory/README.md`, and `docs/specs/README.md` with the `specs-README.md` template of `core:architecture`, when the file in the repository carries a `kit:file` marker. A file without the marker belongs to the repository: leave it.
3. Add what this version of the kit sets up and the repository lacks (the project memory, `docs/product.md`, `docs/design.md` where there is a user interface, the CI checks), following the steps below for those parts only.
4. Leave everything else as it is. Say what changed, show the difference and stop.

The same update without Claude: `devkit update`, run inside the repository.

## Order

In a new project, call the Skill tool with `core:architecture` first and follow it, then do the steps below. In an existing project, do steps 1 to 6, then call `core:architecture` for the structure documents, then the rest.

## Steps

1. **Read the repository.** README, package and solution files (`package.json`, `*.sln`, `pyproject.toml`, `go.mod`, `Cargo.toml` and the like), CI workflows, and any existing instruction or handover notes (`AGENTS.md`, `CLAUDE.md`, and whatever status or hand-off documents the team keeps). Take the setup, run, build, type-check, lint, and test commands from these files. Do not invent a command you could not find; ask the user.
   - In a new repository with no code yet, take the stack and the commands from `docs/architecture.md`. If that file is missing and the user did not choose the structure documents, ask for the stack in one question. A command that cannot exist yet is written as `not set up yet`, and setting it up goes under "Next" in `docs/PROGRESS.md`.
   - READMEs and status notes go stale. Before you carry a statement about branches, working copies, folders or the current state into `AGENTS.md` or `docs/PROGRESS.md`, check it against the repository: does the path exist, does git agree, is the date recent. Leave out what you cannot confirm and list it in your final report.

2. **Define the verify command.** It is the one command every agent and developer runs before calling work done, so it must run unchanged on Windows, macOS and Linux. Assume a mixed team.
   - Use only commands that really exist in this repository and finish within a few minutes: build, type check, lint, fast tests. Leave out heavy suites that need a database or a browser; those are CI's job.
   - If the repository has a single `package.json` at its root, add a `verify` script there and make the command `npm run verify`.
   - Otherwise, including repositories with several packages or more than one stack, write the commands themselves under "Verify" in `AGENTS.md`, one per line, to be run in order (for example `dotnet build --nologo -v q`, then `dotnet test --nologo -v q`; or `ruff check .`, then `pytest -q`).
   - Do not add a bash-only or PowerShell-only wrapper script. Reuse a wrapper only if the repository already has one that runs on all three systems.
   - Make it quiet on success and detailed on failure, where the tools allow it: quiet verbosity flags, `npm run --silent <script>`, a failures-only test reporter. Its output goes into the agent's context on every run, so a passing run should print a few lines, not a full log.
   - Where `docs/architecture.md` names a check that enforces a boundary, that check is part of Verify.
   - Run the command once. If it is red, report it as it is; do not remove a step to make it pass.

3. **Put Verify in CI.** A rule in `AGENTS.md` is a request; a failing check is a fact. Look at the CI the repository has.
   - If a workflow already runs the same commands on pull requests, say so and move on.
   - If there is CI but it does not run Verify, add the job.
   - If there is no CI and the repository is on GitHub, write `.github/workflows/verify.yml`: on pull requests and on pushes to the default branch, check out, set up the toolchain at the version the repository pins, install dependencies from the lock file, run the Verify commands. Read-only permissions, no secrets.
   - Tell the user that the check only binds once it is required in the branch rules; that setting is theirs to change.
   - Add the checks that tools do better than a reader, as their own jobs so that Verify stays fast. Use what fits the stack and the host; on GitHub:

     | Check | Tool |
     | --- | --- |
     | Secrets committed to the repository | `gitleaks`; and tell the user to switch on the host's push protection |
     | Dependencies with known vulnerabilities | the ecosystem's own command (`npm audit --audit-level=high`, `pip-audit`, `cargo audit`, `dotnet list package --vulnerable --include-transitive`), or `actions/dependency-review-action` on pull requests |
     | Dependency updates | a `.github/dependabot.yml` for each ecosystem in the repository, including `github-actions` |
     | Static analysis | CodeQL where the language is supported; say that private repositories need a licence for it |
     | Accessibility, where there are browser tests | `@axe-core/playwright` in those tests |

     Pin every third-party action to a full commit, looked up now, never written from memory, and give each job read-only permissions. Run each new job once. If it fails on what is already in the repository, report the findings and leave the job failing: do not make it optional and do not fix the findings in this setup.

4. **Write `AGENTS.md`.** Start from `templates/AGENTS.md`.
   - Fill the repository sections at the top (description, commands, layout, do not touch, domain terms) with what you found in step 1. Keep it short: the whole file stays under 100 lines. Link to a document under `docs/` for detail.
   - If `AGENTS.md` already exists, keep its lasting rules. Move state (phases, dated handover notes, "we are currently at") into `docs/PROGRESS.md`. Remove absolute paths that belong to one person's machine.
   - Under "Layout", keep the pointers to `docs/product.md`, `docs/architecture.md`, `docs/specs/`, `docs/adr/` and `docs/design.md` only for the ones that exist. If none exists, tell the user in your final report that `/core:architecture` creates them.
   - Copy the "Team rules" section exactly as it is in the template, including the two `kit:team-rules` comment lines around it; it is the same in every repository and `bin/kit.py sync` updates it later. If the file already has a team-rules block, replace it with the template's.

5. **Write `CLAUDE.md`.** Copy `templates/CLAUDE.md`. Its content is the line `@AGENTS.md`; do not copy rules into it.

6. **Write `docs/PROGRESS.md`.** Start from `templates/PROGRESS.md`. Summarise what is still current from existing handover and status notes, and link to the old note. Put the most important state first: the top of this file is injected into every session.

7. **Start the project memory.** If the repository has no `memory/` folder, create it from `templates/memory/`: copy `README.md` unchanged, write `INDEX.md`, and write the first thread, `memory/threads/project.md`, from `thread.md`. The folder sits at the root on purpose: an agent that has never heard of this kit finds it, and its README tells it what to do.
   - In a new project the first thread says why the project exists and what was decided at the start, with links to `docs/architecture.md` and the ADRs.
   - In an existing project, write the summary and one dated entry per milestone you can confirm from the git history, the changelog and existing notes (when it started, the large changes, the current direction). Give each piece of ongoing work listed in `docs/PROGRESS.md` its own thread. Do not invent history: an entry you cannot back with a commit, a document or the user's word is left out.
   - If the folder exists, leave its threads alone; add only what is missing.

8. **Protect secret files.** Look for files that hold secrets: `.env`, `.env.*`, key and certificate files, and secret folders used by the deployment setup. Add `Read(...)` rules to `permissions.deny` in `.claude/settings.json`, keeping every other key in that file as it is:
   - for each secret file or folder that exists (for example `"Read(./secrets/**)"`);
   - and, even when absent, for the usual untracked names at any depth: `"Read(./**/.env)"` and `"Read(./**/.env.local)"`.
   - Do not deny example files (`.env.example`) or files that are tracked on purpose and hold no secret, such as public build-time configuration. Look at key names, not values, to tell.
   - If a file that does hold a secret is tracked by git, say so; do not fix it yourself.
   - Editing `.claude/settings.json` may be refused or need approval. If it is refused, print the exact rules for the user to add.

9. **Write rules for high-risk areas.** Look in the code for the parts that are expensive to get wrong: typically money, authentication and permissions, database migrations, and public API contracts. For each one you find, write `.claude/rules/<area>.md` from `templates/rule.md`: a `paths:` list of globs for that code, and three to six rules that are specific to it and that you can point to in the code or docs (which test suite must pass, which document is the source of truth, what needs a second person). These files load only when a matching file is touched, so they cost nothing elsewhere. Skip this step if you find no such area; do not invent rules.

10. **Show the difference and stop.** List what you set up, one line each: what it is for, and how to undo it. Show `git status` and `git diff --stat`. Do not commit or push; that is the user's decision.

## Do not

- Delete an existing test, CI step, or document.
- Edit the plugin lines (`enabledPlugins`, `extraKnownMarketplaces`) in `.claude/settings.json` by hand; the `claude plugin` commands above and the kit's `devkit` command manage them.
- Write a password, key, or personal data into a settings or instruction file.
