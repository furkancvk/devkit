---
name: spec-audit
description: Checks whether the code, the tests and the documents under docs/specs, docs/architecture.md and docs/adr still agree, and reports every place they do not. Changes nothing. Manual only (/core:spec-audit).
disable-model-invocation: true
argument-hint: "(optional) one capability or folder to audit"
---

# Spec audit

Find where the specification and the system have drifted apart. This skill reads and reports; it does not edit code, tests or documents.

If the user named a capability or a folder, audit only that. Otherwise audit everything under `docs/specs/` and `docs/architecture.md`. In a large repository give each capability to its own sub-agent and keep the findings.

## What to check

1. **Every requirement has a test.** For each requirement ID in `docs/specs/*.md`, search the tests for the ID. Report IDs with no test, and tests that carry an ID no spec has.
2. **Every scenario is true.** For each requirement, read the tests that carry its ID and the code they exercise. Report a scenario that no test checks, and a scenario the code contradicts. Quote the file and line.
3. **Behaviour without a spec.** List public entry points (routes, commands, jobs, exported functions of a module) that no requirement describes. Report them as a list; do not write specs for them.
4. **Boundaries hold.** For each rule under "Boundaries" in `docs/architecture.md`: if it names a check, run the check and report the result; if it says "review only", search the imports for violations and report what you find. Report module rows whose folder no longer exists and top-level folders the table does not list.
5. **Decisions are current.** For each accepted ADR, check the thing it decided is still what the code does (the dependency is still there, the boundary still exists). Report the ones the code has left behind.
6. **Memory is current.** Where the repository has `memory/`: every file under `memory/threads/` has a line in `INDEX.md` and every line has a file; a thread marked open has an entry from the last 60 days or is reported as stale; the work listed in `docs/PROGRESS.md` has a thread.
7. **Leftovers.** List design and plan documents under `docs/superpowers/` whose work is already merged; they should have been deleted.

## Report

One table, most serious first: what disagrees, where (file and line on both sides), and which side you think is wrong and why. Then one line with the counts: requirements, with a test, scenarios checked, boundary rules, violations.

Say what you did not check and why. Do not report a requirement as covered because a test mentions its ID; read the test.
