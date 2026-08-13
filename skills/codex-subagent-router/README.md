# Codex Subagent Router

This bundle contains:

- `.agents/skills/codex-subagent-router/SKILL.md` equivalent: the routing policy;
- `references/subagents.md`: the source routing rules the policy was based on;
- `install/agents/*.toml`: pinned Codex custom-agent definitions;
- `install/config-snippet.toml`: optional Luna-safe global fallback.

## Install

Personal skill:

```bash
mkdir -p ~/.agents/skills/codex-subagent-router
cp SKILL.md ~/.agents/skills/codex-subagent-router/SKILL.md
```

Personal custom agents:

```bash
mkdir -p ~/.codex/agents
cp install/agents/*.toml ~/.codex/agents/
```

Optional safe fallback:

Merge `install/config-snippet.toml` into `~/.codex/config.toml`.

For a repository-scoped setup, put the skill under:

```text
<repo>/.agents/skills/codex-subagent-router/SKILL.md
```

and the custom agents under:

```text
<repo>/.codex/agents/
```

## Policy

- Luna parent -> Luna subagents only.
- Terra parent -> Luna or Terra subagents.
- Sol parent -> Luna, Terra, or Sol subagents.
- Every spawn must pin a model explicitly.
- GPT-5.4/5.5/5.3 and any unlisted model are forbidden.
- If model pinning is unavailable, the parent performs the work locally.
