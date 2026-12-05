---
status: open
started: 2026-11-23
updated: 2026-12-05
---

# Project

devkit is a Claude Code plugin marketplace with a small command to plug it into repositories. 0.2.0 is released (`v0.2.0`): it turned a set of pinned process skills into rules that are enforced, sourced and set up automatically.

Related: [[delegation]] · [[baseline]] · [[setup-flow]] · `docs/product.md` · `CHANGELOG.md`

## Log

### 2026-11-23

- First release (commit 489243c): `core`, `ui`, and `superpowers` pinned to a commit; `bin/kit.py`; the progress hook.
- core 0.1.1 (commit ed4ec32) after the first `repo-setup` run on a real repository, a .NET, React and Expo monolith: the run had copied a folder and a branch description that no longer existed, so setup now checks such statements against the repository first.

### 2026-12-05

- A review found the gap between the stated aim (better architecture and engineering) and the content (process skills and token economy). 0.2.0 was written to close it. Details per topic in the other threads.
- Measured on the owner's machine over 14 days: 174 of 298 subagents ran past 200K tokens of context, 271 ran on Opus, and 279 came from sessions started in a parent folder where the kit was not loaded. The written rule had never applied. See [[delegation]].
- Decided: the owner does not want many rules that box the model in, but wants the basics covered. This led to checklists that load on demand instead of more always-loaded rules. See [[baseline]].
- Decided: rules must come from published standards, not from the model that wrote them. Every checklist item now names its source.
- Dropped: a kit-written compaction window (300K) for the main session. The owner: that is each developer's own setting.
- Dropped: a checklist for KVKK and GDPR. Not every product needs it; too specific for a general kit.
- Dropped: evaluation cases for the skills. Declined for now.
- The kit's own repository was set up with the kit's documents (this folder, `AGENTS.md`, `docs/`), so that work on the kit follows the kit's rules. It cannot be plugged into itself; the working tree is tried with `claude --plugin-dir plugins/core`.
- Open: release. Nothing of 0.2.0 is committed at the time of writing.
- Released the same day: pull request #5 merged (commit 623eea2), tagged `v0.2.0`. CI passed on Windows, macOS and Linux, the first run on the first two since 0.1.1.
