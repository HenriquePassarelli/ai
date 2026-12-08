#!/usr/bin/env python3
"""Check the portable Agent Skills format without executing skill content."""

import argparse
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML is required; install scripts/requirements.txt", file=sys.stderr)
    sys.exit(2)


class UniqueLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate mapping keys."""


def unique_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise ValueError("YAML mapping keys must be strings")
        if key in mapping:
            raise ValueError(f"duplicate YAML key: {key}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)
COMMON_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def validate(path):
    errors, warnings = [], []
    file = path / "SKILL.md"
    if not path.is_dir() or not file.is_file():
        return ["skill directory must contain SKILL.md"], warnings
    try:
        content = file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"cannot read SKILL.md: {exc}"], warnings
    lines = content.splitlines()
    if not lines or lines[0] != "---":
        return ["SKILL.md must begin with YAML frontmatter (---)"], warnings
    try:
        end = lines.index("---", 1)
    except ValueError:
        return ["frontmatter closing --- is missing"], warnings
    try:
        data = yaml.load("\n".join(lines[1:end]), Loader=UniqueLoader)
    except (yaml.YAMLError, ValueError) as exc:
        return [f"invalid frontmatter: {exc}"], warnings
    if not isinstance(data, dict):
        return ["frontmatter must be a mapping"], warnings
    for field in ("name", "description"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            errors.append(f"{field} must be a nonempty string")
    name = data.get("name")
    if isinstance(name, str) and name.strip():
        if len(name) > 64 or name.startswith("-") or name.endswith("-") or "--" in name or any(not (c == "-" or c.isalnum() and (not c.isalpha() or c.islower())) for c in name):
            errors.append("name must be 1–64 lowercase letters, digits or single hyphens")
        if name != path.name:
            errors.append("name must match the skill directory")
    description = data.get("description")
    if isinstance(description, str) and len(description) > 1024:
        errors.append("description exceeds 1024 characters")
    for field in ("license", "compatibility", "allowed-tools"):
        if field in data and (not isinstance(data[field], str) or not data[field].strip()):
            errors.append(f"{field} must be a nonempty string")
    if isinstance(data.get("compatibility"), str) and len(data["compatibility"]) > 500:
        errors.append("compatibility exceeds 500 characters")
    if "metadata" in data and (not isinstance(data["metadata"], dict) or any(not isinstance(v, str) for v in data["metadata"].values())):
        errors.append("metadata must map string keys to string values")
    for field in sorted(set(data) - COMMON_FIELDS):
        warnings.append(f"nonstandard frontmatter field: {field}; verify target runtime support")
    if not "\n".join(lines[end + 1:]).strip():
        errors.append("Markdown instructions must not be empty")
    if (path / "agents" / "openai.yaml").exists():
        warnings.append("agents/openai.yaml is Codex-specific; contents are not validated")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_directory", type=Path)
    args = parser.parse_args()
    errors, warnings = validate(args.skill_directory)
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print("PASS: common format checks (runtime compatibility not verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
