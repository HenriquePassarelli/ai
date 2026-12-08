# Skill format and compatibility

The [Agent Skills specification](https://agentskills.io/specification) defines a common format; [Codex](https://learn.chatgpt.com/docs/build-skills) and [Claude Code](https://code.claude.com/docs/en/skills) document support for it. This is a portable starting point, not a guarantee of identical discovery, permissions, invocation, or execution across runtimes.

## Frontmatter

`SKILL.md` begins with YAML between `---` lines, followed by Markdown instructions:

```yaml
---
name: example-skill
description: Explain a workflow and when to use it.
license: Apache-2.0
compatibility: Requires Python 3.11 or later.
metadata:
  version: "1.0"
---
```

| Field | Common format |
| --- | --- |
| `name` | Required; 1–64 lowercase letters, digits or hyphens, no leading, trailing or consecutive hyphens; matches directory name. |
| `description` | Required; nonempty, at most 1,024 characters; say what it does and when to use it. |
| `license` | Optional license name or reference. |
| `compatibility` | Optional environment requirements; at most 500 characters. |
| `metadata` | Optional mapping of string keys to string values. |
| `allowed-tools` | Optional space-delimited string; experimental and support varies. |

Use only `name` and `description` when optional fields add no value. Claude Code accepts extra fields such as `context`, `agent`, `disable-model-invocation`, and `hooks`; these are runtime-specific and cannot be assumed to work elsewhere. Codex can use optional `agents/openai.yaml` for UI, policy, and dependencies; it is not a shared frontmatter field. Do not depend on either extension for portable behavior without runtime verification.

## Shapes

Every shape is a directory containing `SKILL.md`; a single Markdown file outside a skill directory is not the common format. Supporting files can be combined:

```text
example-skill/
├── SKILL.md                  # always required
├── references/               # optional, on-demand documentation
├── scripts/                  # optional, executable helpers
├── assets/                   # optional, templates or other resources
└── agents/openai.yaml        # optional, Codex-specific metadata
```

Other files and directories are possible; document their purpose. Link supporting material from `SKILL.md` with paths relative to the skill directory. Explain dependencies, permissions, setup, and how to verify scripts. Avoid assuming the same shell, tool permissions, or network access across hosts.

## Discovery and compatibility checks

- Codex discovers project skills under `.agents/skills/`; Claude Code uses `.claude/skills/`. Consult each tool's documentation for user, plugin, and other discovery locations and precedence. A repository's `skills/` directory alone is not automatically discovered by both.
- First run [local validation](validation.md); then install or link the skill in each intended runtime, verify it appears, invoke it, and exercise any scripts and optional features. Record versions and limitations.
- A runtime may accept a broader format than the common specification or ignore fields. A static pass verifies only the documented checks; it does not prove discovery, model behavior, permission enforcement, or compatibility with every agent.
