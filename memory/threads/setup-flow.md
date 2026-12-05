---
status: open
started: 2026-12-05
updated: 2026-12-05
---

# Setup and update flow

How a repository gets the kit and stays current. One flow: `devkit plug` (or two `claude plugin` commands) writes two settings; at the first session a hook sees the repository is not set up and the agent offers to do it; `repo-setup` does everything the kit has rules for and asks only what it cannot know.

Related: [[project]] · `plugins/core/skills/repo-setup/SKILL.md` · `plugins/core/hooks/progress-context` · `bin/kit.py`

## Log

### 2026-12-05

- Decided: no separate commands to remember. First version asked five choices in one round; the owner cut that down: the kit's rules and the standards are not preferences, so they are set up without asking. Asked now: whether to set up at all, `caveman`, and in a new project what is being built and the design direction.
- Decided: every question carries a line on what the thing does and what it costs.
- Decided against npm or PyPI packaging: the plugin needs no runtime, Claude Code fetches it from the repository, and a package would add a dependency rather than remove one. The Python command is a convenience.
- The team rules are copied into each repository because a plugin cannot ship always-loaded text. The copy had no way to be updated; it now carries a revision between `kit:team-rules` markers. Later the same was done for `memory/README.md` and `docs/specs/README.md` with a `kit:file` marker. `devkit update` and the session hook both bring a repository up to date.
- `caveman`: first judged unsuitable from memory of an old version (clipped grammar). Reading v5.1.0 showed it is answer-first plain language that leaves code and documents alone, which is what the owner wanted. Added as an optional package pinned to the release commit, off by default because it brings four Node hooks, 23 skills and about 2,000 tokens per session.
- Project memory lives at the root of the target repository, not in the kit, so an agent without the kit can find and continue it. Idea from avenoxai/avenoxbeyin, which keeps a personal vault outside the code repository; here it sits inside on the owner's request.
- Run end to end once on a small existing repository (invoices, a sign-in with unsalted MD5, raw colours in CSS, a stale README): all documents written, Verify run, the problems reported and none fixed. Writing under `.claude/` needed approval the non-interactive run did not have; the skill printed the rules instead.
- Open: the new-project interview has not run end to end. Windows has not been tried since 0.1.1.
- The owner asked whether a user can just open Claude and say "install this repository here". Tried in an empty repository with the address only: the agent found the two `claude plugin` commands from the README. It missed `superpowers` and the `.gitignore` check, which only `devkit plug` did. Added a README section addressed to the agent so the result does not depend on its reading.
- Run for real after the release: `marketplace add`, `install core`, `install superpowers` at project scope in an empty repository wrote the two settings keys, fetched 0.2.0, and the next session offered the setup.
- Learned: on a machine that already has the marketplace on disk, `marketplace add` does not say whether it refreshed it, so the agent section also runs `marketplace update`.
