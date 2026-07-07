# Fable Mode

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-6f42c1.svg)](https://agentskills.io)

Model-neutral orchestration discipline for difficult agent work.

Fable Mode gives capable coding agents a consistent way to scope, challenge,
execute, verify, and report complex tasks. It is designed for both GPT- and
Claude-powered environments—and for any other runtime that supports the open
Agent Skills format.

It does not claim to reproduce a proprietary model, hidden reasoning, or
vendor-specific system. It standardizes the working process, not the underlying
intelligence.

## What it adds

- Effort calibrated to uncertainty, risk, and reversibility
- Five execution gates: scope, evidence, challenge, verification, and reporting
- Capability-aware delegation without assuming specific models or tools
- Concise, evidence-backed final reports
- Explicit stopping rules to prevent analysis for its own sake

The complete workflow lives in [`SKILL.md`](SKILL.md). Detailed behavioral
examples live in [`references/behavior.md`](references/behavior.md).

## Install

### Codex

Install for your user account:

```bash
git clone https://github.com/1stIndeXR/fable-mode.git ~/.agents/skills/fable-mode
```

Or install only for the current repository:

```bash
git clone https://github.com/1stIndeXR/fable-mode.git .agents/skills/fable-mode
```

Restart Codex if the skill does not appear immediately.

### Claude Code

Install for your user account:

```bash
git clone https://github.com/1stIndeXR/fable-mode.git ~/.claude/skills/fable-mode
```

Or install only for the current project:

```bash
git clone https://github.com/1stIndeXR/fable-mode.git .claude/skills/fable-mode
```

## Use

Invoke it explicitly when the task deserves extra orchestration discipline.

In Codex:

```text
$fable-mode Plan and execute this migration, including rollback and verification.
```

In Claude Code:

```text
/fable-mode Plan and execute this migration, including rollback and verification.
```

Compatible runtimes may also activate the skill automatically when a request
matches its description—for example, ambiguous, long-running, or high-stakes
work that needs deliberate verification.

## How it works

Fable Mode selects an effort level from Low through Maximum, then applies five
gates:

1. Scope the outcome and constraints.
2. Gather evidence before reasoning from assumptions.
3. Attack the proposed approach and its weakest premise.
4. Verify behavior against the acceptance criteria.
5. Report the outcome with calibrated confidence.

Delegation remains optional. The skill uses available workers by capability and
falls back to the same scout, synthesis, adversarial-review, and verification
roles sequentially when delegation is unavailable or not worthwhile.

## Compatibility

The core skill uses the portable `SKILL.md` format. `agents/openai.yaml` adds
optional Codex presentation metadata; runtimes that do not use it can ignore it.
Actual results still depend on the selected model, available tools, permissions,
and context.

## Repository structure

```text
fable-mode/
├── SKILL.md
├── agents/openai.yaml
├── references/behavior.md
└── LICENSE
```

## License

Released under the [MIT License](LICENSE).
