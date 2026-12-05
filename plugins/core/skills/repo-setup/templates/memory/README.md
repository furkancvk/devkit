# Project memory

The story of this project from its first day, kept as linked notes. It is written for whoever works here next, person or AI agent, with any tool: read it before you start, add to it when you finish. Nothing here needs a plugin; it is plain Markdown. The folder also opens as an Obsidian vault, where the `[[links]]` become a graph.

## Layout

- `INDEX.md`: every thread on one line, most recently active first. Start here.
- `threads/<topic>.md`: one thread per topic: a feature, a subsystem, a recurring problem, a line of decisions. `threads/project.md` is the thread of the project as a whole.

A thread has a short summary at the top, which says where the topic stands today and is rewritten when that changes, and a dated log below it, which is only ever added to.

## What goes where

| You want to record | It goes in |
| --- | --- |
| What happened, what was tried and dropped, what was learned, why the direction changed | a thread here |
| Where things stand right now and the next step | `docs/PROGRESS.md` |
| What the system does | `docs/specs/` |
| How it is built | `docs/architecture.md` |
| A decision that is expensive to reverse, and its reasons | `docs/adr/` |

Link, do not copy: a log entry points at the commit, the pull request, the spec ID or the ADR.

## Reading

1. Read `INDEX.md` and pick the threads your task touches.
2. Read each one's summary. Read its log when you need to know why something is the way it is, or whether an idea was already tried.

## Writing

Add a log entry when a meaningful piece of work ends, and before you stop in the middle of one. An entry is a date and a few lines:

- what was done or decided, with a link to the commit, pull request, spec or ADR;
- what was tried and did not work, and why. This is the most valuable line: nothing else in the repository records it;
- what was learned that the code does not show: a quirk of a service, a constraint from a customer, a number that was measured;
- what is still open.

Then bring the summary and its `updated` date up to date, and move the thread's line to the top of `INDEX.md`.

- A new topic gets a new thread: copy the shape of an existing one, name the file in lowercase with dashes, add its line to `INDEX.md`.
- Link threads to each other with `[[file-name]]`, and to files in the repository with their path.
- Never rewrite or delete a log entry. If it turned out wrong, add a new entry that says so.
- When a topic is finished or abandoned, set `status` to `done` or `dropped` and say in the summary how it ended. The thread stays.
- Write what a newcomer needs, not a diary: no step-by-step narration, no pasted code or logs, no secrets or personal data.
- Write in English, like every file agents read here.

<!-- kit:file r1: this file belongs to the kit. Do not edit it here; change it in the kit and run `devkit sync`. -->
