---
status: open
started: 2026-12-05
updated: 2026-12-05
---

# Delegation

How subagents are kept cheap and short. The policy (`fable-orchestration`) is now enforced by the harness: three agents carry their model, a context ceiling and a turn limit; one hook refuses a catch-all Agent call without a model; another gives every subagent its stop condition.

Related: [[project]] · `plugins/core/agents/` · `plugins/core/hooks/agent-model` · `plugins/core/hooks/delegate-contract`

## Log

### 2026-12-05

- Kept the ceiling at 200K for delegates. The owner asked whether to raise it to 300K for large projects. Measured: delegates start near 30K and grow about 2K per request, so a run stopped at 200K averages 115K per request and one that reaches 300K averages 165K: about 40% more for the same work. There is no price step at 200K (only Haiku costs more above 100K); the cost is the re-reading. A large repository needs a better brief, not a higher ceiling.
- Learned by experiment: an agent that hits `maxTurns` is cut off without a report; the parent gets a note and can message it. So the turn limit (150) is a backstop, and the skill tells the orchestrator to ask the agent what is done and then start a fresh one.
- Learned by experiment: the Agent tool's hook input is compact JSON and has no `model` key when the caller omits it; `additionalContext` from a `SubagentStart` hook reaches the subagent; an agent's frontmatter model applies when the call names none.
- The skill keeps its name, `fable-orchestration`, by the owner's decision, but names model families (`opus`, `sonnet`, `haiku`) so that it follows new models.
- Not enforced: that a delegate really stops at about 100 tool calls. It is told to. Context compaction at the ceiling was confirmed to exist in the installed version but not watched in a long run.
