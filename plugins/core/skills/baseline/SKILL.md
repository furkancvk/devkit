---
name: baseline
description: Checklists drawn from published standards (OWASP ASVS, NIST, WCAG, Nielsen Norman Group, the SRE book, Twelve-Factor, Fowler, Martin) for the basics that get skipped when code is written fast - input, authentication and permissions, stored data, endpoints, reliability, performance, operations, dependencies, forms, flows, visual design and the theme, language-model features, more than one language, mobile apps, tests, code and architecture. Load before writing or reviewing code that takes input, checks identity or permissions, stores data, exposes or calls an endpoint, shows or styles a screen, calls a language model, or changes structure, and before calling such work done.
---

# Baseline

What a careful engineer does without being asked, as lists that can be checked. They exist because fast work stops at the happy path: the form saves, so nobody tries it with a blank name; the endpoint returns the record, so nobody asks whose record it was; the call works, so nobody asks what happens when it hangs.

The lists are not the kit's opinion. Each item restates a requirement of a published standard or a named work, given in brackets after it; `references/sources.md` lists them with their versions. The lists do not tell you how to build. They ask whether you thought of something.

## Use

1. Pick the parts your change touches and read only those files, in the `references/` folder next to this file.

   | The change | Read |
   | --- | --- |
   | takes a value from outside: a form field, a request body, a query string, a file, a webhook | `input.md` |
   | signs someone in, keeps a session, or decides what someone may see or do | `auth.md` |
   | writes to a database, changes a schema, or handles money, dates or personal data | `data.md` |
   | adds or changes an endpoint | `api.md` |
   | calls another service, a database or a queue, or runs in the background | `reliability.md` |
   | is on a hot path, handles large lists, adds a cache, or must meet a speed or load target | `performance.md` |
   | touches configuration, logging, metrics, CI or deployment | `operations.md` |
   | adds or updates a dependency or a CI action | `dependencies.md` |
   | shows a form or a screen | `ui.md` |
   | designs or changes a flow: a screen, navigation, a form, a task with several steps | `ux.md` |
   | styles anything, adds or changes a component, or touches the theme | `design.md` |
   | calls a language model: a prompt, a tool the model can use, retrieval, an agent | `ai.md` |
   | shows text, dates, numbers or money to users in more than one language or region | `i18n.md` |
   | is part of an iOS or Android app | `mobile.md` |
   | adds or changes tests | `tests.md` |
   | any code at all, before you call it done | `code.md` |
   | decides or changes structure: a module, a service, a store, a dependency between parts | `architecture.md` |

2. Read them before you design, so the answer shapes the structure (where input is checked, where permission is decided, what happens on failure) and is not patched on afterwards.
3. When the code works, go through each item of each part you read. Every item gets one of three answers: done; does not apply here, and why; not done, and then you either do it or report it.
4. In your report, give one line per part: what you checked and anything you left open. Do not list every item.

## How to read the items

- The repository wins. `AGENTS.md`, `docs/architecture.md`, a path rule, or a convention the codebase already follows overrides anything here.
- The bracket names the source of an item. Follow it to `references/sources.md` when someone asks why, or when the exact wording of the standard matters.
- An item is a question, not an order to add code. "Does not apply: this value comes from our own enum" is a complete answer. Do not add a check for a case that cannot happen.
- Check input once, where it enters the system, and trust it after that. The same check repeated in every layer is the long code these lists are meant to prevent.
- Apply them to the code your change touches. If you notice a gap elsewhere, report it; do not fix it in this change.
- Where a requirement in `docs/specs/` takes input or needs a permission, its scenarios name the failing cases too. If they are missing, say so before you build.
