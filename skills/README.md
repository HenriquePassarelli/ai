# Skills

Reusable agent skills and notes about their installation belong here. Add a skill when its workflow is ready to be shared, and keep credentials and private paths out of its examples.

## Creating skills

Use [agent-skill-creator](agent-skill-creator/SKILL.md) as the starting point when creating or improving a skill. It supports several structures:

- **Single-file:** a skill directory containing only `SKILL.md` for a concise workflow.
- **With references:** add `references/` for detailed or situational guidance.
- **With automation or assets:** add `scripts/`, `assets/`, or both when they are useful.

These variants can be combined. Every skill still needs a `SKILL.md` with a name, a description of what it does and when to use it, and actionable instructions. Check the target agent's discovery and installation rules; placing a skill in this repository does not automatically install it in every runtime.

The creator includes a [format and compatibility reference](agent-skill-creator/references/format.md) and a [validator](agent-skill-creator/references/validation.md) for the common format. Runtime-specific acceptance and behavior still require testing in each target agent.
