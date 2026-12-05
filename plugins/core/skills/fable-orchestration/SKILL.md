---
name: fable-orchestration
description: "Delegation policy for a Claude stack where the main loop runs on the strongest, most expensive model you have. The main loop orchestrates, writes briefs and synthesizes; the work is routed by difficulty to the kit's agents: core:senior (Opus tier) for medium-high difficulty, core:worker (Sonnet tier) for simple-medium, core:bulk (Haiku tier) for very large data cleanup. Every delegate gets one task and stops before its context grows large. Load whenever spawning sub-agents (Agent tool, Workflow agent() calls) or planning any delegation."
---

# Orchestration & delegation policy (expensive-main-loop stack)

A routing policy for stacks with **one strong, expensive main-loop model** and
**cheaper delegate tiers**. The main loop is whatever model the session runs
on; the delegate tiers are named by family alias (`opus`, `sonnet`, `haiku`),
which always resolve to the newest model of that family, so this policy does
not change when a new model ships.

Core law: **the expensive model's tokens buy judgment, not throughput.** It
writes the plan, the briefs, the hard calls and the final synthesis.
Everything else goes to the cheapest tier that can carry it.

## The routing table

| Work | Goes to | How to call it | Brief style |
|---|---|---|---|
| Architecture, specs, hard judgment, integration, final synthesis | **Main loop** | itself | n/a |
| Medium-high difficulty: multi-file implementation, real debugging, research that needs judgment, review and verification | **Opus tier** | `subagent_type: 'core:senior'` | Fairly loose: goal, context, constraints, what done looks like |
| Simple-medium: scoped edits, pattern clones, lookups, templated work, straightforward reading and summarizing | **Sonnet tier** | `subagent_type: 'core:worker'` | A notch tighter: named files, steps, output shape, boundaries |
| Very large data cleanup: thousands of rows or files, normalizing, deduplicating, classifying, extracting | **Haiku tier** | `subagent_type: 'core:bulk'` | Exact rule set with input and output examples, small batches, spot checks |

The three `core:` agents carry their model, a context ceiling and a turn limit
in their definitions, so a call to one of them cannot inherit the main-loop
model or grow without bound. For any other agent type (a skill's own prompt
template, a built-in agent), pass `model:` yourself.

## The hard rules

1. **No delegate inherits the main-loop model.** Use a `core:` agent, or pass
   an explicit `model:` on the Agent tool call, Workflow `agent()` call or
   `meta.phases` entry. A catch-all agent called without `model` runs on the
   session's model and silently fans out your most expensive tier; the kit's
   hook refuses such a call and tells you to choose.
2. **The main-loop model is not a sub-agent tier.** Spawn it as a sub-agent
   only when the operator names it for that task, or when a rare
   judgment-heavy piece genuinely fails on the Opus tier. If the session
   itself runs on Opus, `core:senior` is the same model; the saving then
   comes from its short, fresh context.
3. **Route by difficulty, then pick the cheapest tier that can carry it.**
   When unsure between two tiers, take the cheaper one and verify the result;
   escalate one tier on failure rather than starting high.
4. **Claude tiers only.** This kit does not route work to other vendors'
   models. If the operator asks for another vendor's lane, that is their call
   for that task; it is outside this policy.
5. **The main loop keeps its own context lean.** Wide reading, file dumps and
   raw data go to a delegate that returns the conclusion; the main loop reads
   what it must judge. Small things (a handful of tool calls, one known file)
   it does itself, since a delegation costs more than it saves there.
6. **A delegate's report is a claim.** Check the diff, the output or a sample
   before reporting it as done.
7. **One task per delegate, sized to fit.** A sub-agent gets a single task
   with a clear end. When that task is done it reports and ends; the next task
   goes to a fresh sub-agent, never back to the same one. Before delegating,
   size the task: if it will not finish within roughly 100 tool calls or about
   200K tokens of context, split it into smaller tasks first. Raising the
   ceiling is not the fix for a large repository: every request re-reads the
   delegate's whole context, so the cost of a run grows with the square of its
   length. Measured on one machine, delegates started near 30K and grew about
   2K per request; a run stopped at 200K averaged 115K per request, a run that
   reached 300K averaged 165K. What a large repository needs is a better
   brief: name the files, and point at `docs/architecture.md` and the spec so
   the delegate does not spend its context finding its way.
8. **The brief says what done looks like; the harness carries the stop
   condition.** Every sub-agent is told at start to stop and report when the
   task turns out larger than described or when it has made about 100 tool
   calls. The `core:` agents also compact their context at their ceiling and
   are cut off at 150 turns. A cut-off agent returns a note instead of a
   report: send it one message asking what is done and what is left, then
   start a fresh agent with a brief built from that answer. Do not tell it to
   continue.
9. **Keep output out of the context.** Tell delegates what shape of report you
   want: conclusions with file paths and line numbers, not pasted file
   contents. Long briefs go in a file; the prompt points at the file.

## Brief shape per tier

How tightly to write depends on who reads it.

- **`core:senior` (fairly loose).** State the goal and why it matters, the
  context it cannot discover on its own, the constraints, and what done looks
  like. Leave the route to it. Over-specifying this brief costs tokens and
  removes the judgment you are paying for.
- **`core:worker` (a notch tighter).** Name the files or area, list the steps
  in order when order matters, give the output format, and say what not to
  touch. Say when to stop and report instead of improvising.
- **`core:bulk`.** One mechanical rule set, stated exactly, with two or three
  input and output examples. Split the data into batches small enough that a
  bad batch is cheap to redo, have each batch write to its own output file,
  and sample the results before merging. Never ask this tier to decide what
  the rules should be.

## Exceptions

- If the operator explicitly names a model for a scoped task, honor it for that
  task only, then return to this policy.
- The operator can override any of this per session; absent that, this policy
  stands.
