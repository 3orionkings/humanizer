# Humanizer

[![CI](https://github.com/3orionkings/humanizer/actions/workflows/ci.yml/badge.svg)](https://github.com/3orionkings/humanizer/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

An agent skill that removes the signs of AI writing from text, keeps every fact the author gave, and checks its own rewrite with a linter before you see it. It works in Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and any agent that reads skills.

**Before** (the linter finds 9 hard tells and 6 to review):

> In today's fast-paced world, onboarding isn't just a nice-to-have — it's a game-changer. Our new checklist doesn't just save time. It transforms how teams welcome new hires, fostering a culture of belonging, clarity, and growth. The result? Happier employees from day one. Let that sink in.

**After** (0 and 0):

> We made a new onboarding checklist. It saves time in a new hire's first week, and we think it helps people settle in faster.

The rewrite adds nothing the draft did not say. There are no invented numbers and no new claims. Where a draft is generic, the humanizer makes it plain, and if you want it specific, it asks you for the specifics.

## What it catches

Vocabulary changes with every model release, but the structural habits stay, so the skill looks for structure first. Its first group of patterns, emphasis instead of content, is what current models lean on most:

- **"It's not X, it's Y"** and its relatives: "not only X but Y", "This does not mean X. It means Y.", "no X, no Y, just Z", and the clipped ", no guessing."
- **Pause-for-effect closers**: "Let that sink in." "That's the whole point." A line after an anecdote that spells out its moral.
- **Throat-clearing openers**: "Here's the thing." "Real talk:" "Honestly? It depends."
- **Faux-profound sayings**: "The real question is..." "Trust is the currency of remote teams."
- **Rebutting objections nobody made**: "Don't get me wrong..." "Some might argue..."
- **Corrective framing**, the newest of them (mid-2026): "should be read as X rather than Y".

The skill has 24 patterns in seven groups:

### A. Emphasis instead of content

| # | Pattern | Example | Fix |
|---|---|---|---|
| 1 | Negative parallelism | "It's not a tool, it's a movement." | Say the point |
| 2 | Pause-for-effect closers and fragments | "Let that sink in." "every. single. day." | Delete, or fold into a specific claim |
| 3 | Throat-clearing openers | "Here's what you need to know." "Real talk:" | Delete the opener |
| 4 | Faux-profound sayings | "What really matters here is trust." | Say the specific thing |
| 5 | Rebutting objections nobody made | "Don't get me wrong..." "You might think..." | Drop the rebuttal |
| 6 | Corrective framing | "should be read as a recollection rather than a record" | Report what the source says |

### B. Mechanical rhythm

| # | Pattern | Example | Fix |
|---|---|---|---|
| 7 | Groups of three | "belonging, clarity, and growth" | Use the number the meaning needs |
| 8 | Uniform sentences | ten sentences of 12 to 18 words | Vary length on purpose |
| 9 | Self-answered questions, -ing tails | "The result? ...", ", highlighting the importance of..." | Say it straight |
| 10 | Stacked hedges | "could potentially be argued" | One qualifier, if any |
| 11 | Dashes | "the plan — announced Friday — failed" | The mark the sentence needs |

### C. Inflated importance

| # | Pattern | Example | Fix |
|---|---|---|---|
| 12 | Significance framing | "marking a pivotal moment", "sparked broader discussions" | Keep the fact, cut the weight |
| 13 | Notability padding | lists of outlets, "an active social media presence" | One source and what it said |
| 14 | Vague attribution and association | "experts believe", "associated with" | Name who and how |
| 15 | Avoiding plain is and has | "serves as", "boasts" | is, has |
| 16 | Sales language | "nestled in the breathtaking..." | Say plainly what it is |
| 17 | Stock sections and closers | "Despite these challenges...", "The future looks bright" | Stop at the last fact |

### D. Vocabulary

| # | Pattern | Example | Fix |
|---|---|---|---|
| 18 | AI vocabulary, by model era | delve, tapestry, pivotal, showcase, quietly | The word a person would say |

### E. Formatting

| # | Pattern | Example | Fix |
|---|---|---|---|
| 19 | Markdown and decoration in prose | bold labels on every bullet, 🚀 headings, ✅ | Prose, sentence case, no symbols |

### F. Chat and draft residue

| # | Pattern | Example | Fix |
|---|---|---|---|
| 20 | Chatbot framing | "Certainly! Here's...", "Great question!" | Strip the wrapper |
| 21 | Disclaimers and guesses | "not publicly available", "likely grew up in" | Say what is known |
| 22 | Placeholders and artefacts | "[insert name]", "2026-xx-xx", `utm_source=chatgpt.com` | Fill it or flag it |
| 23 | Text that describes itself | "This page replaces the old guide.", "while preserving the original meaning" | Write about the subject |

### G. Context the reader already has

| # | Pattern | Example | Fix |
|---|---|---|---|
| 24 | Re-explaining to someone who was there | a reply that retells the problem before it gets to the decision | Put the decision first |

## How it is different

- **It checks itself.** `scripts/lint.py` flags more than 300 words, phrases and structures as hard or soft, and it exits non-zero while hard findings remain, so the agent fixes them before it hands the text back. It is plain Python with no dependencies, and you can run it on any draft yourself.
- **It keeps your facts.** Before rewriting, it marks what must survive word for word (citations, figures, names, quotations, defined terms, your sign-off, the jargon of your field). After rewriting, it compares the result with the draft for anything lost or altered. It never invents a detail to make text sound specific.
- **It keeps your voice.** Give it a sample of your writing and it matches your sentence length, word choice and punctuation, including dashes at your own rate (`--author-sample`). It leaves a clean, specific draft alone instead of rewriting for the sake of it.
- **It is current.** The catalogue follows Wikipedia's "Signs of AI writing" field guide as of November 2026. That includes vocabulary by model era, the patterns that appeared in 2026, the signs that are now historical (em dashes among them), and the signs that never worked (perfect grammar, formal prose).
- **It is measured.** The catalogue gives rates where they are known, from Pangram's corpus counts, Pew Research Center's study of 490,000 web pages, and peer-reviewed work on AI vocabulary and on how people detect AI text.

## Install

### Claude Code

```text
/plugin marketplace add 3orionkings/humanizer
/plugin install humanizer@humanizer
```

### Codex and the ChatGPT desktop app

```bash
codex plugin marketplace add 3orionkings/humanizer
codex plugin add humanizer@humanizer
```

Or open the Plugins tab in the ChatGPT or Codex desktop app, find Humanizer and select the plus button. Start a new chat or session afterwards. Run `codex plugin marketplace upgrade humanizer` to pick up a new release.

### Cursor, Gemini CLI, GitHub Copilot and other agents

```bash
npx skills add 3orionkings/humanizer --global
```

To target one agent, add `--agent` with its name (for example `--agent cursor`). Without `--global`, the skill goes into the current project only.

### Claude.ai and the Claude desktop app

Get `humanizer.zip` from the [latest release](https://github.com/3orionkings/humanizer/releases/latest) and add it in the Skills section of your settings.

### pi

```bash
pi install git:github.com/3orionkings/humanizer
```

### By hand

Copy `SKILL.md`, `scripts/`, `references/` and `agents/` into a folder named `humanizer` inside your agent's skills folder.

The linter needs Python 3.8 or later. Where the agent cannot run code, the skill still applies its rules and skips the check.

## Use

Call it directly or just ask:

```text
/humanizer
[paste your text]
```

```text
Make this email sound less like ChatGPT: [your text]
```

To match your voice, add two or three paragraphs of your own writing and say it is a sample. To rewrite a file, give its path: the skill reads the whole file, changes only the prose (code, commands, front matter and links stay as they are) and tells you how many sections it covered. To see what it found, ask it to show its work.

You get the text back on its own, with no preamble and no list of changes. If a citation looks wrong, it keeps it exactly as written and says so in one line above the text.

Run the linter yourself on any draft:

```bash
python3 scripts/lint.py draft.md
python3 scripts/lint.py draft.md --allow-markdown      # for READMEs, docs and posts with headings
python3 scripts/lint.py draft.md --author-sample mine.txt
python3 scripts/lint.py --list                         # every word and phrase it knows
```

## Limits

- The skill is written for human readers, not to beat detectors, and it never claims a draft is undetectable. Some current models (Claude models released since August 2026 among them) also watermark their output statistically, and no style edit removes that.
- The linter is a heuristic. A draft with zero flags can still read as generic, and some sentences get flagged that should not be.
- The rules and examples are written in British English.

## Related projects

- [writing-skills](https://github.com/3orionkings/writing-skills) is the collection this skill comes from. It has eleven writing forms built on the humanizer (a one-idea post, a principle column, a mechanism essay, a field guide, a research survey and more), each with its own structure checker. It is also where the humanizer is developed.
- [litigation-writing](https://github.com/3orionkings/litigation-writing) has six skills for litigation drafting (pleadings, affidavits and declarations, submissions and briefs, advice and letters) for Hong Kong and US courts. They never invent an authority, and they check their own drafts.

## Contributing

Found a tell the skill misses, or a rewrite that lost a fact? Open an issue with the text (remove anything private). The skill is developed in [writing-skills](https://github.com/3orionkings/writing-skills) and exported here, so pull requests that change `SKILL.md`, `scripts/` or `references/` are ported there first. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

The catalogue paraphrases and builds on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) field guide, maintained by WikiProject AI Cleanup (CC BY-SA 4.0). Measurements come from Pangram, Pew Research Center and the studies listed in [references/ai-tells.md](references/ai-tells.md).

## License

[MIT](LICENSE)
