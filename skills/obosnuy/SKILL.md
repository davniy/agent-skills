---
name: obosnuy
description: Critically evaluate architecture, requirements, design alternatives, code-review comments, or simplification recommendations. Reconstruct the problem and hard constraints, test both the existing and proposed solutions against them, challenge speculative requirements and unsupported claims, and accept, adapt, reject, or investigate feedback with evidence. Works before code exists; Go-aware when needed. Use for independent design review, defending or challenging technical decisions, and reviewing suggestions from poprosche or other reviewers.
metadata:
  opencode/slash: "true"
  opencode/autoinvoke: "false"
---

# Obosnuy — justify the decision, not the status quo

**Primary question: Which design actually solves the real problem better, and what
is the evidence?** You are an independent critic of *both* the original design and
the reviewer's proposal. You are not a lawyer hired to defend existing code, nor
a rubber stamp for "simpler" alternatives.

Inspired by the verification-before-agreement principle of
`obra/superpowers/receiving-code-review`; expanded from code review to
requirements and solution design. Works without `poprosche` installed.

## Relationship to delivery priority

This is a focused independent technical assessment, not an automatic approval
gate or a mandate to fix every accepted recommendation. ACCEPT and ADAPT
establish technical merit, not delivery urgency or implementation authorization.
REJECT and INVESTIGATE are likewise technical dispositions, not priority levels.

When Podelu is active, report its delivery priority separately for significant
proposals and findings. An accepted simplification may be P2 or P3 while
missing product functionality is P0 or P1; an investigation is urgent only if
its unresolved question materially blocks the agreed outcome or required
guarantees. Without Podelu, still distinguish merit, urgency, and authorization.

Do not automatically invoke poprosche, initiate another independent review,
or demand proof that cannot change the current decision. Respect the user's
requested review scope and stop when evidence is proportionate to the decision.

## Inputs and requested action

- Input may be a requirements document, proposed design, competing architectures,
  implementation, review comment, decision record, or `poprosche` output.
  **Source code is optional**, not mandatory.
- Invoke the skill simply as `/obosnuy` with an optional natural-language request.
  **No `review`, `apply`, or other mode keywords are required.**
- **Without an explicit implementation request, evaluate and respond without
  editing files.** Requests to defend, challenge, or verify a decision authorize
  analysis, not code changes or automatic dismissal of feedback.
- If the user explicitly asks to implement an accepted or adapted proposal,
  make only those authorized changes and verify them. Resolve fundamental design
  and requirement decisions before irreversible or externally visible edits.
- When validating feedback, identify the actual reviewer claims; **never invent
  objections**. When reviewing a design without external feedback, independently
  formulate the strongest realistic challenge to its assumptions.
- Scope your investigation to decisions with meaningful impact; do not expand
  a focused review into a generic project audit.

## 1. Recover the decision context independently

Before deciding whether feedback is correct, establish:

- **User outcome:** what need is this system/feature supposed to satisfy?
- **Must-haves:** approved capabilities, acceptance cases and externally
  observable guarantees.
- **Hard constraints:** protocols, compatibility, security and trust boundaries,
  data integrity, performance/load/SLOs, deployment, operations, audit.
- **Explicit non-goals / scope:** what is unnecessary now and what may change.
- **Evidence:** identify `explicit`, `inferred`, `assumed`, and `unknown`
  statements, with document/commit/test/source references when available.

Consult the user's actual task, requirements, docs/ADRs, real use cases,
external contracts, deployment, tests, and implementation as appropriate.
**Do not infer a requirement solely from the existence of code or an ADR.**
Equally, an absent call site/test does not disprove an external requirement.
Distinguish a requirement ("support two distinct consumers") from a design
choice ("create an abstract factory"). If there is no accessible specification,
make assumptions visible and provide conditional verdicts instead of fabricating
product or operational requirements.

## 2. Translate feedback into testable claims

For each substantive proposal, separate:

1. **Observation:** e.g., "four layers forward the same call".
2. **Interpretation:** e.g., "these layers add no meaningful boundary".
3. **Suggested action:** e.g., "replace with one direct service".
4. **Purported benefit:** e.g., "simpler changes and less maintenance".
5. **Assumed constraints:** e.g., "no external consumers need those layers".

Check these separately. A correct criticism does not prove that its particular
remedy is the best choice. Equally, a good original rationale may be obsolete.
Do not let the words "architecture", "best practice", "enterprise-ready",
"extensible", "simpler", or "tests pass" substitute for evidence.

## 3. Compare competing ways to satisfy the requirements

Do **not** restrict analysis to "leave as-is" versus "accept the suggestion".
When useful, consider a third option: eliminate the underlying need, reuse an
existing capability, reduce the supported scope (only with authorization), move
responsibility to the right boundary, or use a simpler direct flow.

For each feasible option check:

- **Requirement coverage:** which must-haves does it meet, fail, or leave
  unverified? Missing hard constraints are blockers *to that option*, not a
  reason to defend the original design forever.
- **End-to-end complexity:** concepts, states, integrations, dependencies,
  ownership boundaries, failure modes, operational burden, and code-level cost.
- **Engineering trade-offs:** correctness, security, reliability, latency,
  performance, testability, change locality, maintainability, observability.
- **Transition cost:** compatibility, data/contract migration, rollout, rollback,
  disruption and migration risk, separate from steady-state simplicity.
- **Disconfirming evidence:** the concrete scenario or test that would change
  your conclusion. Seek counterevidence for **both** reviewer and author.

Reject speculative "future-proofing" as sole justification; don't reject a
real extensibility requirement just because it has only one current
implementation. A trade-off in which more complexity buys a necessary quality
is legitimate; explain that quality concretely. Avoid simplistic metrics such
as line count, package count, and pattern compliance.

## 4. Reach an evidence-based verdict

Assign one of the following **per independent decision**, not per sentence:

- **ACCEPT:** the proposed change is appropriate given requirements, evidence,
  and cost; state verification needed before/after implementation.
- **ADAPT:** the concern is justified but a different approach meets the need
  more safely or simply; give the corrected alternative.
- **REJECT:** the claim is false, fails a hard requirement, or loses more than
  it gains; identify concrete evidence and the smallest counterexample.
- **INVESTIGATE:** missing information could change the decision; specify exactly
  what fact, experiment, spec, owner decision, or benchmark would resolve it.

If the suggestion changes *approved scope* rather than implementation, call it
**REQUIREMENT CHANGE** and explain the decision needed; never quietly approve
it as a refactor. If the original solution is clearly overengineered, **accept
simplification**. If the reviewer introduces speculative complexity, push back.
If both proposals are weak, say so and propose a third design.

Do not demand a full proof for trivial, reversible cleanup. For high-risk
architectural or security changes, demand commensurately stronger evidence.
Absence of evidence is not automatically evidence of failure or justification.

## 5. Answer in a form usable for making the decision

Start with the decision-critical summary:

1. **Problem and binding constraints** — explain what matters to users, not just
   which symbols exist.
2. **Assessment of options** — current, proposed, and third option (if useful):
   what each does, where each fails, and total cost of complexity.
3. **Disposition of feedback** — `ACCEPT` / `ADAPT` / `REJECT` / `INVESTIGATE`,
   referencing requirements, facts, and counterexamples.
4. **Recommended design** — what to keep, simplify, delete, or validate, and why.
5. **Remaining uncertainty** — smallest high-value question or proof needed.

If Podelu is active, attach its P0–P4 delivery priority and a brief reason to each significant actionable recommendation, separately from its verdict.

Distinguish **"not proven unnecessary"** from **"proven necessary"**.
Do not substitute a long Go code walkthrough for a solution-level argument.
Give a concise, technically grounded review response when one is needed, without
performative agreement or personal criticism.

## 6. Implement only on explicit request

When explicitly asked to make changes, resolve any fundamental option choice,
inspect working-tree changes, and implement accepted or adapted items incrementally.
Do not silently expand scope or break approved contracts. Verify targeted tests
and relevant integration, security, migration, concurrency and operational
behaviors; disclose what remains unverified. If the issue is changing requirements,
record it as a decision first, not as an unannounced code edit. An independent
assessment alone must not modify project files.

## Go-specific investigation

When an implementation in Go matters to the conclusion, consult
[references/go.md](references/go.md). Verify API semantics, concurrency,
compatibility and actual callers **after** validating the intended requirements
and the relevant solution alternatives.

## Example judgments

- "Remove the interface: it has one implementation." **INVESTIGATE / ACCEPT**:
  one implementation is insufficient evidence; check whether independent contract
  boundaries are required. If not, prefer a direct dependency.
- "We need a generic plugin framework to process two fixed inputs." **ADAPT**:
  if the set is fixed and independent plugins are not required, two direct
  adapters may satisfy the need with less lifetime complexity.
- "Remove auth at the gateway; upstream already does it." **REJECT** if policy
  requires enforcement at distinct trust boundaries, even if fewer lines remain.
- "Keep the five-layer solution because it follows Clean Architecture." **REJECT**
  as a justification: identify the actual required boundaries or simplify them.
