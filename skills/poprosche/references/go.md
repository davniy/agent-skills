# Go implementation lens — AFTER the requirement and solution review

Use this only after asking whether Go code, a component, or even the chosen
architecture is needed to satisfy the real user requirement. These checks
are not substitute requirements and not blanket deletion rules.

## Before reviewing code, challenge the chosen mechanism

- Is the desired behavior already provided by the Go standard library,
  an existing module, the platform, a database, or a protocol? Verify semantics.
- Does the feature need a plugin architecture, reflection, generics, a registry,
  broker, workflow engine, cache, retry mechanism, or event bus? What *present*
  requirement cannot be met by a direct call or small explicit switch?
- Are multiple Go services/modules/processes required, or would one package,
  one process, or one existing service satisfy deployment and ownership needs?
- Is configurability required in real deployments? Could unsupported options
  and modes be eliminated **if the user changes the feature scope**?
- Do independent lifecycles, distribution, versions, external consumers,
  deployment boundaries or performance needs justify splitting the solution?

## Packages, Go modules, APIs

- Packages should represent meaningful responsibilities and dependencies; a
  package per Clean Architecture layer is not a requirement.
- `go.mod` boundaries imply versioning, toolchain, dependency and distribution
  costs. Separate modules require evidence of independent lifecycle/consumers.
- Interfaces are usually most useful near the consumer and should reflect
  required behavior. One implementation is a prompt for investigation, not proof
  of unnecessary abstraction. A test seam or independently owned contract may
  be real; `Foo`, `FooInterface`, `FooImpl` may instead be redundant.
- Examine factories, adapters, DTO cascades, wrappers, `any`/reflection,
  generics, dependency-injection frameworks, utility packages and per-call
  delegators. Can the user requirement be implemented directly and clearly?
- Public API, build tags, `internal/`, registered plugins, generated code and
  external consumers can make apparently removable boundaries necessary.

## Cost and risk of a Go alternative

Check any proposed rewrite against:

- `context.Context` propagation, timeouts, cancellation, retries, backpressure.
- Error identity (`errors.Is` / `errors.As`), wrapping, responses and status mapping.
- Goroutine lifecycle, ownership, locks, atomics, race conditions, shutdown.
- Data/JSON/protobuf compatibility, zero vs absent fields, persistence, migration.
- Authorization, auditing, metrics, traces, failure isolation and SLOs.
- `init()` effects, reflection, build tags, `go:generate`, CLI subcommands,
  configuration-selected implementations and external callers.

`go test ./...` cannot prove external compatibility or that an architectural
alternative solves the original problem. Tests are evidence for behavior,
not a replacement for product requirements.

## Useful commands when there is a repository

```sh
git status --short
rg 'Feature|Interface|ConfigKey' .
go list ./...
go test ./path/to/package/...
go test ./...
go test -race ./path/to/package/...
```

Run only applicable commands. In offline environments Go dependencies/toolchains
may be missing; state the gap rather than claim successful validation.

## Example

Requirement: accept exactly one batch file format in one owned deployment.
Current solution: interface registry + plugin loader + generic decoding pipeline.
Alternative: straightforward parser + explicit validation + ordinary error
handling. If no extensibility or external loader contract is required, the
alternative removes entire concepts and operations, not just code lines.

Counterexample: the actual requirement is to load independently deployed third-
party decoders with separate compatibility contracts. A plugin system may then
be a necessary *capability*, though its implementation can still be simplified.
