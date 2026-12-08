# Contributing

Contributions should be useful across computers and workspaces and suitable for a public repository. Prefer small, focused changes that readers can understand and adapt.

## Where things go

| Location | Add material here when it… |
| --- | --- |
| `guides/` | Explains a concept, a setup, or how to use a tool. |
| `tools/` | Provides a reusable utility or integration, with usage instructions. |
| `skills/` | Packages a reusable agent skill and its supporting resources. |
| `playbooks/` | Describes a repeatable procedure for a task or troubleshooting situation. |
| `learning/` | Records a reusable experiment, comparison, or lesson learned. |
| `templates/` | Provides a starting point that readers can copy and adapt. |

A guide can explain how a system works; a playbook can provide the steps for a recurring operation using it. Link related material rather than maintaining multiple copies of the same instructions.

Keep operational runbooks under `playbooks/` and general-purpose scripts under `tools/` until a separate directory is useful. Scripts specific to one skill can live inside that skill.

## Writing and organization

- Use descriptive names and clear Markdown. Update the relevant index or README when adding or moving material.
- State prerequisites, supported platforms, dependencies, and any important assumptions. Use portable defaults and explain where alternatives are needed.
- Explain setup, intended behavior, and how to verify the result. For procedures that change existing state, describe the effect and how to undo it when practical.
- Make examples configurable. Use placeholders for accounts, organizations, paths, and other environment-specific values; distinguish proposed names from commands already provided by a tool.
- Include source links when behavior depends on external tools, and keep guidance aligned with the versions it describes.
- For a skill or tool, include installation or invocation instructions, dependencies, and a focused example. Avoid requiring access to a particular private workspace.
- When creating or changing a skill, follow [agent-skill-creator](skills/agent-skill-creator/SKILL.md) and choose a single-file or extended structure suited to the work.

## Before submitting

- Review all files and examples for credentials, session data, personal identifiers, company account details, and other private information. Do not commit them.
- Review the Git author name and email used for commits as well as the content. Choose appropriate repository-local values before committing; a no-reply email can avoid exposing a private email address but does not necessarily hide a username. Repository ownership and commit metadata are public.
- An ignore file is only a convenience: it does not protect tracked files or replace reviewing what is staged with `git diff --cached`.
- Check links and paths after moving content. Run `git diff --check` and validate commands or other changes as appropriate; report any checks that could not be run.
- Update related guidance when a change affects the repository structure or an existing workflow.
