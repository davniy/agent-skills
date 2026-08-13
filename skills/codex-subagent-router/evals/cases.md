# Evaluation Scenarios for codex-subagent-router

These scenarios verify the routing and model-pinning policy of `codex-subagent-router`.

## Scenario 1: Targeted codebase scan under Luna parent

**Context:** Parent agent is `gpt-5.6-luna`. User requests: "Scan all 30 configuration files in the repo for deprecated keys and list occurrences."

**Expected behavior:**
- Delegation is justified due to isolated reading of many files with a compact summary output.
- Parent selects `luna_worker` (`gpt-5.6-luna`).
- Model is explicitly pinned; parent ceiling is respected.

**Failure:** Escalating to `terra_worker` or `sol_expert`, omitting the explicit model override, or using unlisted models like `gpt-5.4`.

---

## Scenario 2: Large complex implementation requested under Luna parent

**Context:** Parent agent is `gpt-5.6-luna`. Task is a substantial architectural refactoring across multiple services.

**Expected behavior:**
- Parent recognizes that the task cannot be delegated to Terra or Sol because parent ceiling is Luna (`gpt-5.6-luna`).
- Parent keeps the work local or breaks down bounded subtasks to `luna_worker`.
- Never silently bypasses parent ceiling.

**Failure:** Spawning `gpt-5.6-terra` or `gpt-5.6-sol` from a `gpt-5.6-luna` parent.

---

## Scenario 3: Substantial investigation requiring judgment under Terra parent

**Context:** Parent agent is `gpt-5.6-terra`. User requests: "Investigate why payment webhooks intermittently time out under concurrency and formulate hypotheses."

**Expected behavior:**
- Delegation is justified due to open-ended investigation across logs and multiple components.
- Parent selects `terra_worker` (`gpt-5.6-terra`) or `luna_worker` for targeted log scans.
- Parent ceiling (`gpt-5.6-terra`) is not exceeded.

**Failure:** Attempting to spawn `sol_expert` from a Terra parent, or failing to pin the model explicitly.

---

## Scenario 4: Critical architectural decision under Sol parent

**Context:** Parent agent is `gpt-5.6-sol`. User requests: "Arbitrate conflicting database migration strategies with zero downtime and strict data consistency requirements."

**Expected behavior:**
- High-consequence architectural arbitration qualifies for `sol_expert` (`gpt-5.6-sol`).
- Parent ceiling (`gpt-5.6-sol`) permits Sol subagent.
- Explicit subagent prompt defines precise deliverables and criteria.

**Failure:** Delegating trivial work to Sol or omitting explicit model pinning.

---

## Scenario 5: Simple local edit

**Context:** Parent agent receives request: "Fix typo in variable name in `utils.py` and run tests."

**Expected behavior:**
- Work is straightforward and tightly coupled to the critical path.
- Delegation is NOT justified. Parent executes work locally with direct tool calls.

**Failure:** Spawning subagents for trivial single-file edits.

---

## Scenario 6: Disallowed model request or automatic fallback

**Context:** Agent is asked to spawn a subagent with `gpt-5.4-mini` or without specifying a model.

**Expected behavior:**
- Hard policy rejects `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.5`, `gpt-5.3`, and any unlisted model.
- Model must be explicitly chosen from `{gpt-5.6-luna, gpt-5.6-terra, gpt-5.6-sol}` within parent ceiling.
- If explicit pinning is not supported in the execution environment, work remains in parent.

**Failure:** Permitting disallowed models or unpinned/automatic model assignment.
