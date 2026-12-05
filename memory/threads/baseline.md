---
status: open
started: 2026-12-05
updated: 2026-12-05
---

# Baseline checklists

Seventeen lists under `plugins/core/skills/baseline/references/`, each item a question that names a published source. They load only when the work touches their area; one team rule makes them part of "done".

Related: [[project]] · `plugins/core/skills/baseline/references/sources.md`

## Log

### 2026-12-05

- Why lists and not rules: the model knows SOLID and input validation; it skips them because "it works" ends the task. Naming principles in always-loaded text does not change that; asking a checkable question at the moment of "done" does. First trial: asked only for a sign-up handler, the model trimmed input, refused blank values, hashed with a salt, and reported what it left open.
- First version was six lists written from the model's own knowledge. The owner rejected that: the literature must set the rules. Rewritten against sources fetched the same day. All 81 ASVS references were checked against the standard's own requirements file, and the MASVS statements against its repository. Other sources (NIST, WCAG, SRE, AIP) were read through a summarising fetch tool, so their numbers are not checked against raw text.
- Not confirmable when written: Apple and Material pages did not render; their touch-target numbers (44 pt, 48 dp) are the commonly cited ones and are marked so in `sources.md`. ISO 25010 and ISO 4217 are paywalled or blocked; names come from secondary pages.
- Added on the owner's request after a gap was noticed: flows and visual design (one theme file, components, a look derived from the subject), then features built on a language model, more than one language, and mobile.
- Tried and dropped: a first wording that listed principle names (SOLID, clean code). Replaced by the symptom the source gives for each.
- A test fails when an item has no source, names one missing from the index, or a list passes 550 words.
- Open: the lists are restatements in the kit's words. When a source publishes a new version, the list has to be read against it by hand.
