# Repository guidance

This repository contains reusable AI tooling, skills, guides, playbooks, learning notes, and templates for use across computers and workspaces.

- Follow the repository map in [README.md](README.md) and the contribution guidance in [CONTRIBUTING.md](CONTRIBUTING.md).
- For skill creation and changes, use [agent-skill-creator](skills/agent-skill-creator/SKILL.md). A single `SKILL.md` in a skill directory is valid when sufficient; add supporting files only when useful.
- Add material that can be reused or adapted beyond one machine, account, employer, or project. Explain prerequisites and setup, and prefer configurable paths and placeholders over hard-coded local values.
- Use anonymized, clearly labeled examples. Replace names, usernames, email addresses, organizations, company account identifiers, machine-specific paths, and other identifying details with generic placeholders.
- Keep secrets, credentials, private account data, session histories, and company-specific material out of this public repository. Review examples and changes for identifying or sensitive information before committing.
- Check commit author metadata before committing. The repository owner's personal GitHub identity may be used for commits; do not use a company identity or expose a private email address.
- Document dependencies, operating-system or shell assumptions, and how to verify a setup. Avoid changing a user's existing configuration without explaining the effect.
