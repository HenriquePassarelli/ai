# Validation

The bundled validator checks the shared Agent Skills frontmatter and skill directory name. It accepts any combination of supporting files and directories; it does not execute them.

## Setup and use

Python 3.10+ and PyYAML 6.x are required. From the repository root, create an isolated environment and install the validator dependency:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r skills/agent-skill-creator/scripts/requirements.txt
.venv/bin/python -I skills/agent-skill-creator/scripts/validate_skill.py skills/agent-skill-creator
```

On Windows use `.venv\Scripts\python.exe` instead. To check another skill, replace the last argument with its directory. Exit status is 0 for a valid common-format skill, 1 for validation errors, and 2 for usage or dependency errors. Warnings do not fail validation.

The validator checks YAML parsing, required fields and types, name syntax and directory match, field lengths, optional field types, and empty Markdown body. It warns about unknown frontmatter fields and `agents/openai.yaml`, which may be runtime-specific. It does not check referenced files, script behavior, all vendor schemas, or installation. Review and test those separately.

The [official skills-ref reference validator](https://github.com/agentskills/agentskills/tree/main/skills-ref) is another useful check; its authors describe it as demonstration software. Neither validator guarantees acceptance by every agent or that a skill will trigger correctly. See [format and compatibility](format.md) for runtime checks.

Run the bundled validator's checks with:

```sh
.venv/bin/python -I -m unittest discover -s skills/agent-skill-creator/scripts/tests -v
```
