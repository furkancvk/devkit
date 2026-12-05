---
name: architecture
description: Writes or updates the repository's architecture document, decision records and spec folder - for a new project by interviewing the user, for an existing one by reading the code. Use when the user asks for it (/core:architecture), when core:repo-setup hands over to it, or when a structural decision needs recording.
argument-hint: "(optional) what the project is, or which decision to record"
---

# Architecture

Set down how this system is built so that every later session, human or agent, works inside the same structure. You produce these, all short:

- `docs/product.md`: what is being built, for whom, and in what order. From `templates/product.md`.
- `docs/architecture.md`: the shape, the modules, the boundaries and what enforces them. From `templates/architecture.md`.
- `docs/adr/NNNN-<title>.md`: one record per decision that would be expensive to reverse. From `templates/adr.md`.
- `docs/specs/README.md`: how behaviour is specified in this repository. Copy `templates/specs-README.md` unchanged.
- `docs/design.md`, only when the system has a user interface: the design direction, the one theme file every visual value comes from, and the components screens are built from. From `templates/design.md`.

The rules and qualities you work from are not this skill's opinion: call the Skill tool with `core:baseline` and read its `architecture.md` list, which gives twelve structural rules and the quality characteristics of ISO/IEC 25010, each with its source. Read the other lists it names (`reliability.md`, `performance.md`, `operations.md`, `auth.md`) when a decision turns on them.

The templates are in the `templates/` folder next to this file. Never overwrite an existing file: read it, change what is needed, and show the difference. Write in English. Do not write application code in this skill.

Pick the path that fits the repository.

## A new project (no code yet)

1. **Understand what is being built.** Call the Skill tool with `core:grilling` and interview the user until these are settled: who uses the system and for what, the first slice that would be useful to them, how many people will use it and how much it must carry, the team and what it already knows, and where it will run. Look up facts yourself; ask the user only for decisions. Do not ask the user for quality targets: from what you learned, propose a number for each quality characteristic in the baseline list that matters here (response time at a percentile, availability, how much data may be lost and how fast it must be back, WCAG 2.2 level AA, ASVS level 1 unless the data calls for more), and show them together once, for the user to correct.
2. **Decide the structure.** Put a decision to the user only when the options differ in a way they would care about: cost, lock-in, what the team already knows, what the product can do. For such a decision offer two or three real options with what each costs, recommend one, and wait for the answer. Settle the rest yourself and list each one in your final report as your call, so the user can overrule it. The decisions to cover: the deployable parts, the language and framework, the data store, the module split and which module may depend on which, how the parts authenticate and talk, the testing levels, and hosting. Prefer the simplest option that meets the qualities from step 1: one deployable part and one data store until a stated requirement forces more. The twelve rules of the baseline list are adopted as they are: do not ask about them one by one. For each, name what will enforce it. Record an exception only when a stated requirement of this system conflicts with a rule, and tell the user when you do. Check that a dependency you recommend is maintained and that its current major version is the one you are describing; do not recommend from memory.
3. **Write `docs/product.md`** from what you learned in step 1: the problem, the users, what success looks like, what is left out, and the roadmap as Now, Next and Later. The first useful slice is the only item under Now.
4. **Write an ADR for each decision that would be expensive to reverse** (stack, data store, module boundaries, authentication model, hosting). Number them from 0001. A decision that is cheap to change later gets a line in `docs/architecture.md`, not an ADR.
5. **Write `docs/architecture.md`.** Every quality that matters has its number and the test or measurement that checks it. Every boundary rule names the tool that will enforce it. Use what fits the stack and exists today: dependency-cruiser or an ESLint boundaries rule for JavaScript and TypeScript, import-linter for Python, ArchUnit for the JVM, ArchUnitNET for .NET, go-arch-lint for Go. Where no tool fits, write a test that fails on the violation, or write "review only".
6. **If the system has a user interface, write `docs/design.md`.** Read the `ux.md` and `design.md` lists of `core:baseline` first, and load `ui:frontend-design` if that skill is available: it is how the direction gets a point of view instead of a default look.
   - The direction is the user's to choose. Propose two or three, each in three lines (character, what it borrows from the subject's world, the one memorable thing), say which you recommend, and ask once.
   - Everything else you decide and write down: the path of the single theme file and its three layers, the type and spacing scales, the colour roles with light and dark values and checked contrast, the components folder, and the check that fails when a component uses a raw value (a stylelint or ESLint rule for the stack, or a test).
   - Add to `docs/architecture.md`, under Boundaries: "Components take every visual value from the theme file. Enforced by: `<the check>`."
7. **Create `docs/specs/README.md`** and list the first capabilities under "Not decided yet" or as empty spec files with their prefix (`AUTH`, `BILLING`); do not write requirements nobody has asked for yet.
8. **Name the first piece of work: a walking skeleton.** One thin slice that passes through every part and module in the document, with the Verify command, CI running it, and the boundary checks from step 5 wired in and green. Where there is a user interface, the slice includes the theme file, the first few components built from it, and the check that keeps raw values out. Write that as the next step in your final report. It is built through the normal flow (design, plan, test first), not by this skill.
9. **Show the difference.** If `core:repo-setup` called you, go back to it and continue. Otherwise stop and tell the user that `/core:repo-setup` writes `AGENTS.md` from what you decided here. If `memory/` already exists, add an entry to `memory/threads/project.md` yourself: what was decided today and which options were turned down, with links to the ADRs.

## An existing project

1. **Read the code before the documents.** Entry points, the dependency manifests, the folder layout, the import graph between top-level folders, the data schema, CI. Delegate wide reading to a sub-agent and keep the conclusions.
2. **Write `docs/product.md` from what the repository says**: the README, the issue tracker if you can read it, the notes. Put what is being worked on under Now and what the notes promise under Next or Later. Leave a section as an open question rather than inventing its content.
3. **Write down the structure that is there, not the one someone intended.** Fill `docs/architecture.md` from what you found. Check each of the twelve baseline rules against the code and record which hold, which do not, and where. Where the code breaks a boundary the team says it has, list the violation under "Not decided yet" with the files; do not fix it and do not hide it.
4. **For each boundary the code keeps or nearly keeps, name the check that would enforce it and count the violations there are today.** Write both under Boundaries. Wiring a check into Verify is separate work that the user schedules; list it under Next in `docs/product.md`.
5. **Write ADRs only for decisions the user confirms**, with today's date and status `accepted`. Do not invent the history of a decision; if nobody remembers why, say that in Context.
6. **If there is a user interface, write `docs/design.md` from what the code already does.** Find where colours, sizes and fonts are defined today, which components exist, and how many raw values sit outside any theme; read the `design.md` list of `core:baseline` for what to look for. Record the direction the product already has in the user's words, not a new one. Where there is no single theme file, say so under "Not decided yet" with the count of raw values; moving them is work the user schedules.
7. **Create `docs/specs/README.md`.** Do not back-fill specs for the whole system. A capability gets its spec file the first time work changes its behaviour.
8. **Show the difference and stop.**

## Recording one decision later

When called with a decision to record: write the next ADR from the template, update the line in `docs/architecture.md` that it changes, mark any ADR it replaces as superseded, add an entry to the thread it belongs to in `memory/` where that folder exists, and show the difference.

## Do not

- Add a layer, a service, a queue or an abstraction that no stated requirement asks for.
- Copy a reference architecture into the document. Every line describes this system.
- Write a rule that nothing checks without saying "review only".
