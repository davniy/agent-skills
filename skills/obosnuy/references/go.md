# Go validation lens — AFTER reconstructing the real problem

Use these checks to validate **a design claim**, not to defend all existing
Go abstractions. A language idiom is not itself a product requirement.

## Test the requirement behind the code pattern

- "We need an interface": for which currently required substitution, external
  boundary or independent consumer? Would a concrete dependency or smaller
  consumer-owned interface meet the same need?
- "We need more packages/modules": for versioning, ownership, distribution,
  or independent deployment, or merely to follow an architecture diagram?
- "We need a generic engine": are the variants genuinely required and stable?
  Would explicit code for two supported cases be more maintainable?
- "We need to preserve every option": is the option part of an approved API or
  deployment contract, or just an implementation artifact?
- "We need tests/mocks for all layers": do they verify distinct behavior or
  repeat forwarding calls? Can end-to-end contract tests provide stronger proof?

A requirement for flexibility does not imply a specific pattern; a single
implementation does not prove a pattern is wrong. Request evidence of the
*desired property*, not proof of loyalty to an abstraction.

## Validate the actual trade-off if code changes

- Check direct and external callers, serialized types, module versions,
  `internal/` boundaries, build tags, generated code, dynamic registrations,
  and independent consumer contracts.
- For semantics, check cancellation and deadlines, `errors.Is`/`errors.As`,
  cleanup, idempotency, status mapping, atomicity and error-handling contracts.
- For concurrency, check goroutine/channel ownership, locks, race conditions,
  shutdown and failure modes.
- For state/integrations, check data migrations, dual writes, retries/backoff,
  caching, authentication, authorization, telemetry and audit guarantees.
- For cost, check new dependencies, Go module/toolchain constraints, deployment
  complexity, operational ownership, and rollback difficulty.

Useful when appropriate:

```sh
git status --short
rg 'RelevantSymbol|ConfigKey' .
go list ./...
go test ./path/to/package/...
go test -race ./path/to/package/...
```

If code is not yet written, evaluate architecture and requirement coverage
without inventing symbol-level evidence. An unavailable tool/test is unknown,
not a passing or failing result. Unit tests do not prove product sufficiency.

## Example

Proposal: replace an extensible `Analyzer` interface and registry with one
concrete function. If only one fixed analyzer is required, **ACCEPT** may be
appropriate. If independent third-party analyzers are an explicit requirement,
**ADAPT/REJECT** that change. The conclusion is about the required operating
model, **not** about the count of interface implementations today.
