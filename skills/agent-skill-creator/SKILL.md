---
name: agent-skill-creator
description: Create or improve reusable agent skills, choosing a single-file or multi-file structure appropriate to the workflow. Use when designing, writing, reviewing, or packaging an agent skill.
---

# Agent skill creator

Create focused, portable agent skills. Choose the smallest structure that supports the task; grow it when additional material helps the agent work reliably.

## Workflow

1. Identify what the skill does, when it should be used, the intended agent runtimes, inputs, outputs, and any side effects or constraints. Review existing guidance and reusable resources first.
2. Choose a structure. A skill directory containing only `SKILL.md` is appropriate for a concise workflow. Add `references/` for material needed only in particular cases, `scripts/` for useful repeatable automation, or `assets/` for templates and other files used in outputs. Combine these as needed; do not create empty directories to satisfy a template.
3. Write `SKILL.md` with YAML frontmatter containing a kebab-case `name` matching the directory and a `description` that states both what the skill does and when to use it. Keep the main instructions concise and actionable.
4. For each supporting resource, link it from `SKILL.md` and explain when to use it. Resolve paths relative to the skill directory. Keep credentials, private data, machine-specific paths, and organization-specific assumptions out of shared examples.
5. If scripts are needed, follow the repository's existing guidance for scripts and tests. Document runtime requirements, dependencies, setup, usage, and expected side effects. Isolate dependencies where appropriate and avoid committing generated environments.
6. Run the [bundled validator](references/validation.md) and exercise relevant workflows and scripts. Check runtime-specific features in each target runtime; static validation does not guarantee discovery or behavior.

## Structure examples

Minimal: `skill-name/SKILL.md`.

Extended: `skill-name/SKILL.md` plus only the needed `references/`, `scripts/`, or `assets/` directories. Place detailed or situational information in linked resources so the main instructions remain easy to follow.

## References

- [Format and compatibility](references/format.md): Read when selecting frontmatter, directories, or runtime-specific extensions. Contains the shared format, variants, and Codex/Claude differences.
- [Validation](references/validation.md): Read when checking a skill. Contains setup, commands, checks, and limitations of the bundled validator.
