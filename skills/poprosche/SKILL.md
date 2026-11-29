---
name: poprosche
description: Challenge whether a proposed or implemented solution is the simplest reasonable way to satisfy the actual requirements. Reconstruct the problem, challenge assumptions, compare materially different approaches, remove unnecessary capabilities and architecture, then simplify code if useful. Works from a task, spec, design, ADR, or repository; especially useful for Go projects. Use for solution simplification, overengineering reviews, alternative designs, or requirements-first architecture reviews. For independent critique use obosnuy.
metadata:
  opencode/slash: "true"
  opencode/autoinvoke: "false"
---

# Poprosche — solve the problem more simply

**Primary question: Could we satisfy the actual need in a fundamentally simpler or
better way?** Treat the current solution as *one candidate*, not as the specification.
Optimize total lifecycle complexity, not lines of code, package count, or conformity
with a named architectural pattern. Code cleanup is the *last* level of analysis.

## Relationship to delivery priority

This is a focused solution-simplification skill, not a standing instruction to
refactor the product or an automatic stage of development. When Podelu is active,
use its delivery priorities for proposed work. A technically better or simpler
solution is not necessarily the best next investment; compare its marginal benefit
and transition cost with the remaining product gaps. Preserve the user's explicit
simplification request as the task outcome when that is what they asked for.

Without Podelu, still distinguish technical recommendations from their urgency
and from authorization to implement. Do not initiate a separate obosnuy review
or another round of analysis unless requested or materially necessary and
authorized. Stop once the decision is supported well enough for the task.

## Input and requested action

- Work with a product request, acceptance criteria, design document, architecture,
  implementation, PR, or codebase. **Do not require code to begin.**
- Invoke the skill simply as `/poprosche` with an optional natural-language request.
  **No `review`, `apply`, or other mode keywords are required.**
- **Without an explicit implementation request, only analyze, compare options,
  and recommend; do not edit files.** A request to find simpler approaches,
  examine a design, or critique code is analysis, not authorization to change it.
- **When the user explicitly asks to implement, rewrite, remove, or refactor**,
  edit only within the authorized scope and direction. If a fundamental option
  or contract decision remains unresolved, explain the alternatives before
  making irreversible or externally visible changes.
- Scope can be a user scenario, feature, end-to-end workflow, service, subsystem,
  package, or a diff. Follow the requirement across component boundaries when needed;
  don't arbitrarily confine a solution review to the supplied code folder.
- Follow project instructions, existing user decisions, security/compatibility
  constraints, and the requested scope. Don't manufacture new requirements.

## Workflow — in this order

### 1. Restate the problem independently of the implementation

Establish a short **problem contract**:

1. **Outcome:** who needs to do what, and what problem is being solved?
2. **Required behaviors:** externally visible capabilities, acceptance criteria,
   failure behavior and guarantees that must exist.
3. **Hard constraints:** compatibility, external protocols, security/trust boundaries,
   data integrity, audit, operational environment, load/SLOs, cost, deployment.
4. **Non-goals and optional wishes:** what is *not* required now; distinguish present
   needs from speculative scale, extension points, and hypothetical consumers.
5. **Evidence and uncertainty:** label each item `explicit`, `inferred`, `assumed`,
   or `unknown`; point to a concrete source when available.

Use user-provided requirements first, plus task/specs, scenarios, tests, docs/ADRs,
callers, actual usage, deployment and code **as evidence**. An existing interface,
feature, test, configuration key, or ADR documents intent; it does not by itself
prove a currently necessary requirement. Conversely, absence of a test or caller
is not proof that behavior is unnecessary. Identify contradictions and obsolete
assumptions. Distinguish **required capability** from **chosen implementation**:
"support multiple providers" does not mean "build a plugin framework".

If requirements are incomplete, make explicit, conservative assumptions and offer
conditional conclusions; seek clarification only when a missing fact changes the
choice materially. Never invent users, load figures, regulations, SLAs, or supported
platforms. Do not freeze an entire review because one minor point is uncertain.

### 2. Reconsider the solution *before* reconsidering its code

Test these questions in sequence:

- **Need:** Is each behavior, mode, fallback, extensibility point, or component
  necessary for the stated outcome? Can a requirement be fulfilled with less?
  Do not silently drop an *explicit* requirement; flag a potential scope change.
- **Responsibility:** Is the capability already provided by the platform,
  existing subsystem, protocol, library, or operating environment? Can we reuse
  it without introducing worse coupling, licensing, or operational costs?
- **Alternative:** Can the same outcome be achieved through a direct flow,
  fewer actors, a different data flow, or a standard primitive? Would changing
  the boundaries or processing order eliminate entire mechanisms?
- **Architecture:** Only then ask if services, layers, packages, adapters,
  registries, message flows, configuration, state, or general-purpose frameworks
  can disappear rather than be refactored.
- **Implementation:** Finally, consider duplicate code, unnecessary wrappers,
  branches, DTO conversions, interfaces, generics, and helpers.

Explore **2–3 genuinely distinct feasible strategies** when a meaningful choice
exists, including the current one. Examples of counterfactuals: *do nothing*
(when no feature is needed), reuse existing capability, direct/simple
implementation, current design. Do not force three variants if one is obviously
sufficient, or pad the review with cosmetic permutations of the same architecture.
Do not propose a new platform/dependency merely to eliminate local code.

### 3. Compare outcomes and costs, not aesthetics

For each viable alternative, assess:

- Meets each explicit requirement and hard constraint? Mark `yes`, `no`, or
  `unverified`; an unmet hard constraint disqualifies it **as currently proposed**.
- **Total complexity:** number of independent concepts, steps, owners, state
  machines, integrations, configurations, runtime components, failure modes,
  layers to cross, and places that must change together.
- **Other qualities:** correctness, security, reliability, performance, operability,
  observability, testability, future *evidenced* change, and dependency risk.
- **Transition cost:** data/API migration, compatibility, rollout, rollback,
  irreversible effects, and effort. Compare transition cost separately from the
  long-term cost of the solution.

Prefer the **least complex sufficient solution**. A more complex solution can win
only where it delivers an important, evidenced benefit. A shorter implementation
is not necessarily simpler. A faster/more reliable solution is not necessarily
worse because it uses more code: describe the trade-off instead of optimizing a
single metric. Do not use SOLID, DRY, Clean Architecture, DDD, microservices,
hexagonal architecture, or KISS as proof on their own.

### 4. Challenge the recommendation, including your own

- **Removal test:** If we remove a mechanism, does complexity actually disappear,
  or move into callers, manual operations, branching, or hidden coupling?
- **Requirement test:** Which concrete requirement warrants *each* retained
  mechanism? Which allegedly mandatory requirements are actually design choices?
- **Counterexample test:** What realistic workload, consumer, contract, or
  failure case would invalidate the proposed simpler approach?
- **Change test:** Is redesign worth its migration cost compared with keeping
  the current solution? A sensible result can be **keep as is**.

Do not recommend weakening required validation, isolation, authorization, audit,
retries, cancellation, persistence, or observability without proving the guarantee
remains satisfied. Do not treat a speculative future scenario as a present fact.
If the simpler idea needs a change in approved requirements, **propose that change
separately** rather than presenting it as behavior-preserving cleanup.

### 5. Produce a decision, not a generic smell inventory

For an analysis request, report proportionately to the task:

1. **What needs solving** — outcome and critical requirements, with unknowns.
2. **Why the current/proposed solution is or is not excessive** — architecture-
   level root cause, not a laundry list of code smells.
3. **Real alternatives** — concise options compared against requirements and
   total complexity; state an unverified property rather than assuming it.
4. **Recommendation** — smallest *sufficient* approach and what mechanisms,
   responsibilities, or choices cease to exist. Prefer clear before/after flows.
5. **Trade-offs and proof** — lost capabilities (if proposed), migration costs,
   key risks, what to test/measure/clarify to make the decision.

Prioritize a few high-impact changes. If Podelu is active, give significant proposals its delivery priority and a brief reason; otherwise distinguish urgent work from optional improvements without inventing a scoring system. If only code is supplied, reconstruct the
problem as far as evidence permits, clearly note assumptions, and avoid pretending
to know the product intent. If no better feasible option exists, say so.

### 6. Implement only when the user asks for changes

When explicitly asked to implement a chosen direction, confirm what choice and
constraints are authorized; inspect working-tree changes; write an incremental
migration plan for architectural changes; implement the smallest coherent step;
remove obsolete paths instead of keeping parallel machinery forever. Preserve
approved contracts and verify functional, failure, security, operational and
Go-specific properties. Run focused and relevant broader tests when available;
report gaps. Do not quietly make breaking compatibility or scope changes. Never
claim equivalence merely because unit tests pass. An analysis-only invocation
must not modify project files.

## Go-specific investigation

For Go projects, **after** the solution comparison, consult
[references/go.md](references/go.md) for language-specific options and semantic
risks. Go idioms serve the requirements; they do not define the requirements.

## Examples of appropriate conclusions

- "Requirement: import a fixed CSV format. A configurable parser registry,
  plugin loader, and provider factory add no capability. Use a direct parser."
- "Requirement: user-specific authorization at a trust boundary. Dropping the
  check is not simplification; simplify the policy plumbing while preserving it."
- "Requirement: versioned independent integrations. Separate adapters are
  justified; collapsing them creates more coupling than it removes."
- "Existing code is already the least complex sufficient option; no change."
