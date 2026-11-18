# AGENTS.md

Guidance for coding agents working in this repository. [CONTRIBUTING.md](CONTRIBUTING.md) says the same for people.

This repository publishes one agent skill, `humanizer`, at its root so that skill installers find `SKILL.md` directly. The skill is developed in github.com/3orionkings/writing-skills and exported here with that repository's `tools/export_humanizer.py`.

- Do not edit the exported files: `SKILL.md`, `scripts/lint.py`, `references/ai-tells.md`, `tests/lint_cases.json`, `tests/vocab_catalogue.json`, `tests/cases/`. Change them in writing-skills and export again.
- This repository owns `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `agents/openai.yaml`, `.claude-plugin/`, `.cursor-plugin/`, `package.json`, `.github/` and `tools/validate.py`.
- Keep the version the same in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.cursor-plugin/plugin.json` and the newest `CHANGELOG.md` heading.
- Keep the README's pattern tables in step with the groups in `SKILL.md`; `tools/validate.py` checks the group names.
- Before finishing a change, run `python3 -I -B tests/run_tests.py` and `python3 tools/validate.py`, and `claude plugin validate .` where the Claude Code CLI is available.
