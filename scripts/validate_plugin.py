#!/usr/bin/env python3
"""Check GovMan package structure and local Markdown references."""

from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$")


def yaml_section(content, section):
    match = re.search(rf"(?m)^{re.escape(section)}:\s*(?:#.*)?$", content)
    if not match:
        return ""
    remainder = content[match.end():]
    next_section = re.search(r"(?m)^\S", remainder)
    return remainder[:next_section.start()] if next_section else remainder


def main():
    errors = []
    manifests = []
    for relative in ("plugin.json", ".codex-plugin/plugin.json"):
        path = ROOT / relative
        try:
            manifests.append((relative, json.loads(path.read_text())))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{relative}: invalid or unreadable JSON ({exc})")
    if len(manifests) == 2:
        names = {manifest.get("name") for _, manifest in manifests}
        versions = {manifest.get("version") for _, manifest in manifests}
        if len(names) != 1:
            errors.append("plugin manifests have different names")
        if len(versions) != 1:
            errors.append("plugin manifests have different versions")
        codex_manifest = manifests[1][1]
        if codex_manifest.get("skills") not in ("./skills", "./skills/"):
            errors.append(".codex-plugin/plugin.json must point to ./skills")

    try:
        root_version = (ROOT / "VERSION").read_text().strip()
        if not SEMVER.fullmatch(root_version):
            errors.append("VERSION: invalid SemVer")
        if len(manifests) == 2 and root_version != manifests[0][1].get("version"):
            errors.append("VERSION and plugin manifest versions differ")
    except OSError:
        errors.append("missing root VERSION")

    skills_root = ROOT / "skills"
    prefixes = ("ato-gov-skill-", "ato-gov-agents-")
    skill_dirs = sorted(
        path for path in skills_root.iterdir()
        if path.is_dir() and (path.name.startswith(prefixes) or path.name == "ato-gov-semver")
    )
    if not skill_dirs:
        errors.append("no governed skill directories found")
    for directory in skill_dirs:
        skill_file = directory / "SKILL.md"
        version_file = directory / "VERSION"
        ui_file = directory / "agents/openai.yaml"
        try:
            content = skill_file.read_text()
        except OSError:
            errors.append(f"{directory.name}: missing SKILL.md")
            continue
        match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", content, re.S)
        front = match.group(1) if match else ""
        name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", front)
        description = re.search(r"(?m)^description:\s*(\S.*)$", front)
        if not match:
            errors.append(f"{directory.name}/SKILL.md: missing YAML frontmatter")
        if not name or name.group(1) != directory.name:
            errors.append(f"{directory.name}/SKILL.md: name must match directory")
        if not description:
            errors.append(f"{directory.name}/SKILL.md: missing description")
        try:
            version = version_file.read_text().strip()
            if not SEMVER.fullmatch(version):
                errors.append(f"{directory.name}/VERSION: invalid SemVer")
        except OSError:
            errors.append(f"{directory.name}: missing VERSION")
        try:
            ui = ui_file.read_text()
            interface = yaml_section(ui, "interface")
            policy = yaml_section(ui, "policy")
            for key in ("display_name", "short_description"):
                if not re.search(rf"(?m)^  {key}:\s*\S+", interface):
                    errors.append(f"{directory.name}/agents/openai.yaml: missing interface.{key}")
            if not re.search(r"(?m)^  allow_implicit_invocation:\s*(true|false)\s*(?:#.*)?$", policy):
                errors.append(f"{directory.name}/agents/openai.yaml: missing boolean policy.allow_implicit_invocation")
        except OSError:
            errors.append(f"{directory.name}: missing agents/openai.yaml")

    for markdown in ROOT.rglob("*.md"):
        if ".git" in markdown.parts:
            continue
        try:
            content = markdown.read_text()
        except OSError as exc:
            errors.append(f"{markdown.relative_to(ROOT)}: unreadable ({exc})")
            continue
        for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", content):
            if target.startswith(("https://", "http://", "mailto:")) or target.startswith("#"):
                continue
            local = target.split("#", 1)[0]
            if local and not (markdown.parent / local).exists():
                errors.append(f"{markdown.relative_to(ROOT)}: broken link {target}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"OK: plugin manifests, {len(skill_dirs)} governed skills, and local Markdown links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
