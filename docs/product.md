# Product

A kit that makes software built with Claude Code hold up: the same rules, checks and documents in every repository, set up in one pass.

How it is built is in `docs/architecture.md`; where the work stands is in `docs/PROGRESS.md`.

## Problem

A model asked for a feature builds the happy path and stops. It skips what a careful engineer does unasked (refusing a blank value, checking whose record it is, setting a timeout), forgets yesterday's decisions, drifts from the structure, and spends most of its budget re-reading long contexts. Written rules alone do not hold; each team rediscovers this.

## Users

- A developer or small team building a product with Claude Code, on any stack, from the first commit or in the middle of a project.
- Not for: other coding agents (they read `AGENTS.md` and `memory/`, nothing else), and teams that want a process tool with its own runtime.

## Success

- A repository is set up in one session without the user knowing a command.
- A subagent never runs on the session's model by accident, and none grows past its ceiling.
- Work that takes input, checks permission or shows a screen comes back with the baseline lists answered.
- A new session, or a different agent, can continue from `memory/` and `docs/` alone.

## No-gos

- No runtime of its own, no network calls, no hook that needs more than shell builtins.
- No rule that is the kit's opinion: checklist items name a published source.
- No questions about what the kit has already decided.
- No legal or compliance checklists for one jurisdiction.

## Roadmap

### Now

- Release 0.2.0: merge, tag, and confirm the test suite on Windows and macOS.
- First real project set up from zero with the new flow; fix what that run shows.

### Next

- Measure before and after with `bin/usage.py` on that project and publish the numbers.
- Run setup on an existing mid-size repository and on Windows.

### Later

- A deterministic check that every requirement id in `docs/specs/` appears in a test.
- Evaluation cases for the skills, so a rule change that breaks behaviour is noticed.

## Risks and open questions

- Whether a skill fires is the model's choice; the team rules and hooks push, they do not guarantee.
- Several sources (Apple, Material) could not be read directly when the lists were written; their numbers are marked in `sources.md`.
