# Progress

The current state of this repository. Rules live in `AGENTS.md`, the story of how things got here in `memory/`; this file only says where things stand right now. Delete lines that are no longer true.

The top of this file is shown to the agent at the start of every session, so keep the most important state first and the whole file short.

## Now

- core 0.2.0 is written on the branch `core-0.2` and not released: not merged, not tagged ([[project]]).

## Open

- The test suite has run on Linux only since 0.1.1; Windows and macOS run in CI on the pull request.
- Setup was run end to end once, on a small existing repository. The new-project interview has not been run end to end ([[setup-flow]]).
- `caveman` is in the marketplace but was never installed through it ([[setup-flow]]).

## Next

- Open the pull request, get CI green on all three systems, merge, tag `v0.2.0`.
- Set up the first real project from zero and record what goes wrong.
