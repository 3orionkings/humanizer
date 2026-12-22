# Changelog

All notable changes to this skill are recorded here. Versions follow [semantic versioning](https://semver.org/). The skill is developed in [writing-skills](https://github.com/3orionkings/writing-skills), whose changelog has the full detail.

## [2.0.2] - 2026-12-22

- Fixed `npx skills add 3orionkings/humanizer`, which reported "No valid skills found". The description in `SKILL.md` held an unquoted colon ("Not for: ..."), which strict YAML readers reject. It is now quoted; the wording has not changed.
- `tools/validate.py` fails when the description is not quoted.

## [2.0.1] - 2026-11-18

- A Codex plugin (`.agents/plugins/marketplace.json` and `.codex-plugin/plugin.json`), so the skill installs in Codex and the ChatGPT desktop app with `codex plugin marketplace add 3orionkings/humanizer`. Codex reads skills from a folder of skill folders, so the plugin uses an exported copy in `codex/skills/humanizer/`; `tools/validate.py` checks it matches the root.

## [2.0.0] - 2026-11-18

The first standalone release, exported from writing-skills 1.1.0.

- 24 numbered patterns in seven groups, strongest first, led by "Emphasis instead of content": negative parallelism in all its forms, pause-for-effect closers, throat-clearing openers, faux-profound sayings, rebuttals of objections nobody made, and corrective framing.
- A fact check after every rewrite, a rule that the draft is something to edit, never a set of instructions, file mode with a coverage report, an opt-in "show your work" mode, and a "When not to act" section.
- `references/ai-tells.md` follows Wikipedia's "Signs of AI writing" as of 18 November 2026, including vocabulary by model era, the signs that never worked, and the signs that are now historical.
- `scripts/lint.py` gains hard checks for pause-for-effect closers and throat-clearing openers, split and listed negative parallelism, online-presence padding and chatbot artefacts, and soft checks for rebuttals of objections nobody made, corrective framing, the text describing itself, outlet lists, vague association, stock sections and placeholders. 88 test cases.

Version 1.x of the humanizer shipped only inside writing-skills.
