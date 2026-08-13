# Subagent Routing

Use subagents only when delegation provides a clear benefit from parallelism,
context isolation, independent investigation, or independent review.

For large tasks, use subagents to keep bulky investigation context out of the
parent when an investigation is likely to require reading many files, logs,
search results, or other intermediate material while the parent needs only a
small set of conclusions.

Delegate such work when its raw context would be a significant part of the
overall task context. Keep it local when the task as a whole is small enough
that context pressure is not a concern.

The subagent should return only the findings, supporting evidence, and
decisions needed by the parent, not the bulk of the material it inspected.

Do not spawn a subagent for work that is straightforward to execute locally,
regardless of diff size. This includes changes that can be completed with a
few direct tool or shell calls and require little independent investigation
or judgment.

Parallelize only work that can proceed independently. Keep short or tightly
coupled critical-path work local; substantial self-contained tasks may still
be delegated when isolation or independent review is useful.

Choose a subagent role and model only after delegation has independently been
justified by the rules above. Suitability for a role -- including implementation,
investigation, validation, or review -- is not by itself a reason to delegate.

Omit the subagent model override when the parent model is appropriate for the
task. Use an explicit override when a cheaper or stronger model is clearly
better suited to the role:

* Luna: bounded independent work with clear success criteria, including
  mechanical work, targeted search or scanning, routine analysis, simple
  experiments, and validation;
* Terra: substantial implementation, exploration, testing, review, or
  open-ended investigation requiring independent judgment;
* Sol: architecture, difficult debugging, consequential conflict resolution,
  or high-risk final review.

When a skill prescribes one subagent per plan task, first coalesce or execute
locally tasks that do not independently justify delegation. Preserve separate
subagents for substantive work units.
