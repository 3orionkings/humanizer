#!/usr/bin/env python3
"""Check that the package files agree.

    python3 tools/validate.py

- SKILL.md has front matter with name "humanizer" and a single-quoted description of 1,024 characters at most
- scripts/lint.py, references/ai-tells.md and agents/openai.yaml exist; the short description is 64 characters at most
- the version is the same in the Claude, Cursor and Codex manifests and the newest CHANGELOG heading
- codex/skills/humanizer/ is an exact copy of the root skill files
- name, license, homepage and repository agree across the manifests
- the README names every numbered pattern heading group in SKILL.md

Exit status 0 when everything agrees, 1 otherwise. Standard library only.
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def main():
    errors = []
    skill = read("SKILL.md")
    fm = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not fm:
        errors.append("SKILL.md has no front matter")
    else:
        name = re.search(r"^name:\s*(.+)$", fm.group(1), re.M)
        desc = re.search(r"^description:\s*(.+)$", fm.group(1), re.M)
        if not name or name.group(1).strip().strip('"') != "humanizer":
            errors.append("SKILL.md name must be humanizer")
        if not desc:
            errors.append("SKILL.md has no description")
        else:
            value = desc.group(1).strip()
            if re.match(r"^'(?:[^']|'')*'$", value):
                value = value[1:-1].replace("''", "'")
            else:
                # Unquoted, a colon and a space ("Not for: code") is invalid YAML, and strict
                # installers skip the skill.
                errors.append("SKILL.md description must be in single quotes, with apostrophes doubled")
            if len(value) > 1024:
                errors.append("SKILL.md description is over 1,024 characters")
    for rel in ("scripts/lint.py", "references/ai-tells.md", "agents/openai.yaml", "LICENSE", "README.md"):
        if not os.path.isfile(os.path.join(ROOT, rel)):
            errors.append("missing %s" % rel)
    short = re.search(r'short_description:\s*"([^"]*)"', read("agents/openai.yaml"))
    if not short or len(short.group(1)) > 64:
        errors.append("agents/openai.yaml short_description is missing or over 64 characters")

    for rel in ("SKILL.md", "scripts/lint.py", "references/ai-tells.md", "agents/openai.yaml"):
        copy = os.path.join("codex", "skills", "humanizer", rel)
        if not os.path.isfile(os.path.join(ROOT, copy)) or read(copy) != read(rel):
            errors.append("%s does not match %s (run the export, and copy agents/openai.yaml)" % (copy, rel))

    claude = json.loads(read(".claude-plugin/plugin.json"))
    codex = json.loads(read(".codex-plugin/plugin.json"))
    cursor = json.loads(read(".cursor-plugin/plugin.json"))
    market = json.loads(read(".claude-plugin/marketplace.json"))
    package = json.loads(read("package.json"))
    newest = re.search(r"^## \[(\d+\.\d+\.\d+)\]", read("CHANGELOG.md"), re.M)
    versions = {"claude plugin": claude.get("version"), "cursor plugin": cursor.get("version"),
                "codex plugin": codex.get("version"), "claude marketplace": market["plugins"][0].get("version"),
                "CHANGELOG": newest.group(1) if newest else None}
    if len(set(versions.values())) != 1:
        errors.append("versions differ: %s" % versions)
    for key in ("name", "license", "homepage", "repository"):
        if claude.get(key) != cursor.get(key):
            errors.append("%s differs between the Claude and Cursor manifests" % key)
    if codex.get("skills") != "./codex/skills/":
        errors.append(".codex-plugin/plugin.json must point skills at ./codex/skills/")
    if claude.get("description") != cursor.get("description") or claude.get("description") != codex.get("description") or claude.get("description") != market["plugins"][0].get("description"):
        errors.append("plugin descriptions differ between manifests")
    if package.get("license") != claude.get("license"):
        errors.append("package.json license differs")

    readme = read("README.md")
    for group in re.findall(r"^### [A-G]\. (.+)$", skill, re.M):
        if group.lower() not in readme.lower():
            errors.append("README does not name the pattern group %r" % group)

    for e in errors:
        print("error: " + e)
    print("validate: version %s, %d error%s" % (versions["claude plugin"], len(errors), "" if len(errors) == 1 else "s"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
