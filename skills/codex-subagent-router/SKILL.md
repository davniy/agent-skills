---
name: codex-subagent-router
description: Route Codex subagent work and pin every spawned subagent to an allowed GPT-5.6 model. Use whenever Codex is about to delegate, spawn subagents, execute a plan with subagents, parallelize investigation/review/testing, or choose a subagent model. Enforces a parent-model ceiling so Luna cannot spawn Terra/Sol and Terra cannot spawn Sol. Never use GPT-5.4 or any model outside the allowed GPT-5.6 set.
license: MIT
compatibility: Codex
metadata:
  language: en
  category: orchestration
---

# Codex Subagent Router

Apply this skill before every subagent spawn.

The skill has two responsibilities, in this order:

1. decide whether the work should be delegated at all;
2. if delegation is justified, choose an allowed subagent role and pin its model explicitly.

Model suitability alone is never a reason to delegate.

## Hard policy

Treat these rules as constraints, not recommendations.

Allowed models:

- `gpt-5.6-luna`
- `gpt-5.6-terra`
- `gpt-5.6-sol`

Never spawn a subagent on:

- `gpt-5.4`
- `gpt-5.4-mini`
- any GPT-5.5 model
- any GPT-5.3 model
- any other model not listed in `Allowed models`

Always set the subagent model explicitly. Never omit the model override and never
leave model selection to automatic routing.

The parent model is a ceiling:

| Parent model | Allowed subagent models |
|---|---|
| `gpt-5.6-luna` | `gpt-5.6-luna` |
| `gpt-5.6-terra` | `gpt-5.6-luna`, `gpt-5.6-terra` |
| `gpt-5.6-sol` | `gpt-5.6-luna`, `gpt-5.6-terra`, `gpt-5.6-sol` |

Never escalate above the parent model.

If the current parent model cannot be determined reliably, use only
`gpt-5.6-luna` for delegated work.

If a task appears to require a model above the parent ceiling, do one of these:

1. keep the work in the parent agent;
2. delegate only the bounded parts that fit an allowed model;
3. use the strongest model permitted by the parent ceiling when isolation is still useful.

Never silently bypass the ceiling.

## Step 1: Decide whether delegation is justified

Delegate only when at least one of these provides a material benefit:

- independent work can run in parallel;
- bulky investigation context should be isolated from the parent;
- an independent investigation is useful;
- an independent review is useful.

For large tasks, prefer subagents when an investigation will read many files,
logs, search results, test outputs, or other intermediate material and the
parent needs only a compact conclusion.

Keep work local when it is straightforward, tightly coupled to the critical
path, or can be completed with a few direct tool/shell calls and little
independent judgment.

Parallelize only work units that can proceed independently.

When a plan contains many small tasks, do not create one subagent per plan item
mechanically. Coalesce related work or execute trivial work locally. Preserve
separate subagents only for substantive independent work units.

## Step 2: Classify the delegated work

Classify each justified work unit by the lowest sufficient model.

### Luna

Choose `gpt-5.6-luna` for bounded independent work with clear success criteria:

- mechanical changes;
- targeted search or scanning;
- routine codebase exploration;
- routine analysis;
- simple experiments;
- test execution and result collection;
- validation against explicit criteria;
- small, well-specified implementation tasks.

### Terra

Choose `gpt-5.6-terra` for substantial independent work requiring judgment:

- substantial implementation;
- non-trivial exploration;
- test design or broader validation;
- code review;
- open-ended investigation;
- debugging that requires forming and checking several hypotheses;
- analysis spanning multiple components.

Terra may be selected only when the parent is Terra or Sol.

### Sol

Choose `gpt-5.6-sol` only for work where the extra capability is materially
needed:

- architecture;
- difficult debugging with ambiguous root cause;
- consequential conflict resolution;
- high-risk final review;
- security- or correctness-critical judgment where failure cost is high.

Sol may be selected only when the parent is Sol.

Do not use Sol merely because it is stronger.

## Step 3: Choose the concrete subagent

Prefer the pinned custom agents shipped with this skill bundle:

- `luna_worker` -> `gpt-5.6-luna`
- `terra_worker` -> `gpt-5.6-terra`
- `sol_expert` -> `gpt-5.6-sol`

Before spawning, verify that the chosen custom agent is permitted by the parent
ceiling.

If custom agents are unavailable and the spawn interface accepts a model
argument, spawn with the exact model ID from this skill.

If neither a pinned custom agent nor an explicit model argument is available,
do not delegate. Execute the work in the parent instead of allowing automatic
model selection.

## Step 4: Build the subagent prompt

Give the subagent only what it needs for its work unit:

- goal;
- scope;
- relevant constraints;
- inputs or paths to inspect;
- required validation;
- expected return format.

Ask it to return only findings, supporting evidence, decisions, and changes
needed by the parent. Do not ask it to dump raw logs or all inspected material.

Keep orchestration policy in the parent. Do not copy this entire routing skill
into every subagent prompt.

## Step 5: Validate before every spawn

Before spawning, check all of the following:

- delegation itself is justified;
- the work unit is independent enough to delegate;
- the role is the lowest sufficient role;
- the selected model is in the allowed model set;
- the selected model does not exceed the parent ceiling;
- the model is explicit, not automatic;
- the subagent prompt has a bounded scope and concrete return contract.

If any check fails, do not spawn.

## Routing examples

Parent: `gpt-5.6-luna`

- scan 20 files for a known API usage -> `luna_worker`
- run tests and summarize failures -> `luna_worker`
- implement a large ambiguous subsystem -> keep in parent or split bounded parts
  to `luna_worker`; never spawn Terra or Sol
- architecture review -> keep in parent; never spawn Sol

Parent: `gpt-5.6-terra`

- targeted repository scan -> `luna_worker`
- substantial implementation -> `terra_worker`
- difficult architectural arbitration -> keep in parent; never spawn Sol

Parent: `gpt-5.6-sol`

- mechanical scan -> `luna_worker`
- substantial implementation/review -> `terra_worker`
- architecture or high-risk final review -> `sol_expert`

## Plan execution rule

When executing an existing plan, reassess delegation per task. A plan item does
not automatically justify a subagent.

For each plan task:

1. keep it local if it is small or tightly coupled;
2. delegate to Luna if it is bounded and independent;
3. delegate to Terra if it needs substantial independent judgment and the
   parent ceiling permits Terra;
4. delegate to Sol only if it meets the Sol criteria and the parent is Sol.

Never upgrade the model merely because the plan is long or because a previous
subagent struggled. Reframe or split the task first.
