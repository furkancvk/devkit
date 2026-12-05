# Architecture

<Two or three sentences: what the system is, who uses it, and the one or two qualities it must not lose (for example: money is never wrong, works offline, a page loads in under a second).>

This file says how the system is built and which rules its structure follows. Behaviour is in `docs/specs/`, the reasons behind decisions are in `docs/adr/`, and where the work stands is in `docs/PROGRESS.md`. Keep this file under 120 lines; when it disagrees with the code, one of them is wrong and gets fixed.

## Shape

<The parts that are deployed and how they talk to each other: one line per part, or a small diagram.>

- `<part>`: <what it is, where it runs, what it talks to and how>

## Modules

One row per module that someone can own. A module that may depend on everything is not a module yet.

| Module | Owns | May depend on |
| --- | --- | --- |
| `<path/>` | <the data and behaviour that live here and nowhere else> | `<modules>` |

## Boundaries

The twelve structural rules of the kit's baseline (`core:baseline`, `architecture.md`) hold here unless listed below as an exception with its reason. Add the rules that are this system's own.

Rules that hold across the whole codebase. Each one names what enforces it; a rule enforced by review only is the first to be broken, so move it to a check when it is broken once.

- <Rule, stated as something a tool or a reader can check. Example: `domain/` imports nothing from `api/` or `infra/`.> Enforced by: `<command or test>`
- <Rule.> Enforced by: review only
- Exception: <baseline rule this system does not keep>, because <reason>

## Stack

- <Language, framework, database, hosting>: <one line on why>, see `docs/adr/<NNNN>-<title>.md`

## Quality bar

One line for each quality that matters here, with its number and what checks it. Leave out the ones that do not matter; a quality with no number cannot be kept.

- Performance: <for example, 95% of requests under 300 ms at 200 requests a second>. Checked by: `<load test or dashboard>`
- Reliability: <availability target; what users see when each dependency is down; how much data may be lost and how fast it is back>. Checked by: `<test, drill or alert>`
- Security: <who must be kept out of what; ASVS level aimed for>. Checked by: `<tests, scanner, review>`
- Accessibility: <WCAG level>. Checked by: `<tool or review>`
- Tests: <what is tested at which level, and what a change must add before it is done>

## Not decided yet

- <An open question, who decides it, and what it blocks>
