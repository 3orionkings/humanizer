# Contributing

Thanks for helping. The most useful contributions are examples: real text with a tell the skill misses, or a rewrite that went wrong. Open an issue with one of the two templates and remove anything private from the text first.

## Where changes are made

The humanizer is developed in [writing-skills](https://github.com/3orionkings/writing-skills), where the same linter serves eleven other writing skills. These files here are exported from there by `tools/export_humanizer.py` and are never edited by hand:

- `SKILL.md`
- `scripts/lint.py`
- `references/ai-tells.md`
- the copies of those three under `codex/skills/humanizer/`
- `tests/lint_cases.json`, `tests/vocab_catalogue.json` and `tests/cases/`

A pull request that changes them is welcome, and it is ported to writing-skills before it lands here. Everything else (this README, the manifests, CI, the issue templates and `tools/validate.py`) belongs to this repository and can be changed directly.

## Rules for the skill

- Never add a fact. The skill keeps every fact the author gave and invents none; a rule or example that encourages a plausible-sounding detail will be declined.
- Before proposing a new pattern, check the 24 that exist; most new examples are a variant of one of them.
- Every linter change comes with a case that must be flagged and a case that must not, in `tests/lint_cases.json`.
- The skill follows its own rules. Lint any prose you change with `python3 scripts/lint.py FILE --allow-markdown`; hard findings are acceptable only inside quoted examples of a tell.
- The scripts are standard library only and must run on Python 3.8.

## Checks

```bash
python3 -I -B tests/run_tests.py
python3 tools/validate.py
```
