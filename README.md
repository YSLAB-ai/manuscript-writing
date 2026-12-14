# manuscript-writing

![Version: 1.1.0](https://img.shields.io/badge/version-1.1.0-teal.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Skill format](https://img.shields.io/badge/skill-SKILL.md-blue.svg)
![Agents](https://img.shields.io/badge/agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20OpenClaw-purple.svg)

`manuscript-writing` helps AI editors draft, revise, and review scientific manuscripts, LaTeX/Markdown papers, proposals, reviewer rebuttals, and technical reports. It follows the argument across sentences, preserves the author’s voice and level of certainty, and checks that smoother wording still conveys the same scientific claim.

**In a blind test of 42 scientific revisions, both reviewers preferred the skill over unaided AI on 22 examples. They preferred unaided AI on one, tied the editors on 12, and gave mixed votes on seven.**

[Install the skill](#install) · [Try revision, review, or draft mode](#use) · [Read the editing checklist](references/revision-checklist.md) · [Version notes (v1.1.0)](CHANGELOG.md)

## Scientific editing results

Two AI editors received identical prompts and original passages. One used the skill and the other worked unaided. Two independent AI reviewers ranked both revisions alongside a reference edit, with the authors hidden and the order varied. They judged preservation of meaning first, then clarity, logical flow, grammar, and fit to the request.

### Fresh examples

| Material | Examples | Skill preferred | Unaided AI preferred | Tied | Mixed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Academic sentences | 24 | 12 | 0 | 7 | 5 |
| Research paragraphs from 10 projects | 18 | 10 | 1 | 5 | 2 |
| **Scientific subtotal** | **42** | **22** | **1** | **12** | **7** |
| General proofreading | 12 | 2 | 1 | 7 | 2 |
| **All examples** | **54** | **24** | **2** | **19** | **9** |

A preference or tie counts when both reviewers agreed. Mixed votes include a preference paired with a tie or opposing preferences. Among the 23 scientific cases with a unanimous winner, the skill won **22 (95.7%)**.

### Earlier comparison

| Material | Examples | Skill preferred | Unaided AI preferred | Tied | Mixed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Academic sentences | 40 | 13 | 4 | 16 | 7 |
| Research manuscript sentences | 24 | 7 | 2 | 14 | 1 |
| General proofreading | 18 | 6 | 3 | 6 | 3 |
| **All examples** | **82** | **26** | **9** | **36** | **11** |

The second round used fresh material and included whole research paragraphs. The different samples limit comparisons between rounds. Both rounds preceded the [final refinements to causality and scope](https://github.com/YSLAB-ai/manuscript-writing/commit/2a5c854039bafb74ede7cf5c7a91f536ca86240d), which received targeted follow-up tests.

<details>
<summary>What the scores measure</summary>

The tables compare the two AI edits within each three-way ranking. The research references came from tracked human edits. The other references came from a sentence-editing dataset with unverified authorship. The reviewers saw the same source excerpts as the AI editors. The human editor had access to the larger manuscript.

A third blind reviewer checked the 18 research paragraphs for changes in scientific meaning. That reviewer flagged four unaided revisions and zero skill-assisted revisions. The two ranking reviewers caught a possible causal overstatement the third reviewer missed. The skill described a growth condition as improving film quality where the source reported better quality in films grown under that condition.

The editors and reviewers used the same model family and may share stylistic preferences. The scores measure editorial preferences on these samples. Scientific accuracy still depends on the underlying evidence.

</details>

## Two examples from the blind test

These excerpts show why the reviewers preferred the skill in two research paragraphs.

### Keep the physical relationship intact

The original says that both thickness and thermal conductivity affect thermal resistance.

| Editor | Excerpt |
| --- | --- |
| Unaided AI | “Minimizing overall thermal resistance requires selecting the epitaxial layer thickness with its effect on thermal conductivity in mind.” |
| With the skill | “Because overall thermal resistance depends on both layer thickness and thermal conductivity, designers should account for both when selecting the thickness that minimizes thermal resistance.” |

The unaided edit implies that thickness changes thermal conductivity. The skill keeps the two factors distinct.

### Preserve the stated measurement conditions

The original describes a calibration performed before measuring gate resistance.

| Editor | Excerpt |
| --- | --- |
| Unaided AI | “Before measuring gate resistance under operating conditions, we calibrated the temperature coefficient of resistance (TCR) of the gate metal.” |
| With the skill | “Before measuring the gate resistance, we calibrated the temperature coefficient of resistance (TCR) of the gate metal.” |

The phrase “under operating conditions” adds a detail the source never specifies.

## What It Does

- **Revision (`revision`)** edits existing prose directly. In Git-tracked plain-text files (`.tex`, `.md`), it edits in place while preserving macros, citations, and math so `git diff` tracks changes; for `.docx` and `.pdf`, it writes a new `-revised` copy and reserves comments for unresolved questions.
- **Review (`review`)** delivers prioritized, actionable feedback without altering the manuscript body, using anchored comments in a `-reviewed` `.docx`/`.pdf` copy or quote-anchored notes for pasted text and `.tex`/`.md` files.
- **Draft (`draft`)** turns rough lab notes, bullet outlines, figure takeaways, or reviewer-rebuttal points into connected scientific prose strictly from supplied facts, inserting explicit `[TODO: ...]` (or `\todo{...}`) placeholders instead of guessing missing details.
- **Edit-depth tiers (`light`, `standard`, `deep`)** scale from quick grammar/wordiness cleanup (`light`), to everyday paragraph flow and section-aware clarity (`standard`, default), to full pre-submission verification across figures, equations, units, and literature (`deep`).

All modes follow the top-down [revision checklist](references/revision-checklist.md) (Phases 0–4: scope and genre setup → macro flow → evidence alignment → sentence precision and natural voice → final meaning audit). Unresolved factual questions appear under `Needs Verification` by default; ask for revised text only when you just want the passage.

## Compatibility

| Agent | Install target | Invocation style |
| --- | --- | --- |
| Codex | `${CODEX_HOME:-$HOME/.codex}/skills/manuscript-writing` | `Use $manuscript-writing ...` |
| Claude Code | `~/.claude/skills/manuscript-writing` or `.claude/skills/manuscript-writing` | `/manuscript-writing ...` |
| Antigravity / Gemini | `~/.gemini/config/skills/manuscript-writing` or `.agents/skills/manuscript-writing` | Automatic on matching tasks or ask to use `manuscript-writing` |
| OpenClaw | `~/.openclaw/skills/manuscript-writing` or `skills/manuscript-writing` | Use when the request matches the skill description |
| Generic AI agent with web or repo access | Send the repo link: `https://github.com/YSLAB-ai/manuscript-writing` | Ask it to read `SKILL.md` and follow `references/revision-checklist.md` |
| Web-based AI chat, such as ChatGPT or Gemini | Send the repo link if the chat can open URLs; otherwise paste `SKILL.md` and `references/revision-checklist.md` | Ask for `revision`, `review`, or `draft` mode (and optional `light`, `standard`, or `deep` depth) |

## Install

### Codex

```bash
git clone https://github.com/YSLAB-ai/manuscript-writing.git "${CODEX_HOME:-$HOME/.codex}/skills/manuscript-writing"
```

Restart Codex after installing.

### Claude Code

Personal skill:

```bash
git clone https://github.com/YSLAB-ai/manuscript-writing.git ~/.claude/skills/manuscript-writing
```

Project skill:

```bash
git clone https://github.com/YSLAB-ai/manuscript-writing.git .claude/skills/manuscript-writing
```

Claude Code can invoke skills directly with `/skill-name`, and personal skills live under `~/.claude/skills/<skill-name>/SKILL.md`. See the [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

### Antigravity

Global skill:

```bash
git clone https://github.com/YSLAB-ai/manuscript-writing.git ~/.gemini/config/skills/manuscript-writing
```

Workspace skill:

```bash
git clone https://github.com/YSLAB-ai/manuscript-writing.git .agents/skills/manuscript-writing
```

### OpenClaw

Global skill:

```bash
git clone https://github.com/YSLAB-ai/manuscript-writing.git ~/.openclaw/skills/manuscript-writing
openclaw skills check
```

Workspace skill:

```bash
git clone https://github.com/YSLAB-ai/manuscript-writing.git skills/manuscript-writing
openclaw skills check
```

OpenClaw loads skills from directories containing `SKILL.md`, including `~/.openclaw/skills/<skill-name>/SKILL.md` and `<workspace>/skills/<skill-name>/SKILL.md`. See the [OpenClaw skills documentation](https://openclawcn.com/en/docs/agent/skills/).

## Use

### Revision Mode

Everyday paragraph or LaTeX section revision (`standard` depth by default; add `light` for quick proofreading or `deep` for a pre-submission audit):

```text
Use $manuscript-writing in revision mode on sections/results.tex.
Improve paragraph flow, keep all LaTeX citations and siunitx macros intact, preserve technical meaning, and return a brief revision log plus any Needs Verification items.
```

For `.docx` or `.pdf` files:

```text
Use $manuscript-writing in revision mode on this DOCX/PDF.
Create a new revised document. Apply supported edits in the text, keep my original unchanged, and use comments only for unresolved verification notes or author questions.
```

For Claude Code:

```text
/manuscript-writing revision mode: help readers follow the reasoning in this paragraph, tone down any unsupported hype for peer review, and preserve its technical meaning.
```

### Review Mode

Use this when you want referee-style comments without changing the manuscript text:

```text
Use $manuscript-writing in review mode (deep) on this draft.
Do not edit the document. Prioritize scientific and evidentiary gaps before style, and list concrete suggested actions.
```

For `.docx` or `.pdf` files:

```text
Use $manuscript-writing in review mode on this DOCX/PDF.
Create a new commented document. Do not edit the manuscript body; put suggested revisions, citation needs, and verification steps in comments.
```

### Draft Mode (Lab Notes, Captions, and Reviewer Rebuttals)

Use this to turn rough experimental bullets or rebuttal points into clean prose without invented details:

```text
Use $manuscript-writing in draft mode to turn these lab bullets and Figure 3 takeaways into a Results subsection (or point-by-point reviewer response).
Use only the supplied facts and insert [TODO] placeholders wherever parameters or citations are missing.
```

## Version Notes

Latest release: **v1.1.0 (2026-12-13)** — adds `draft` mode, `light`/`standard`/`deep` depth tiers, Git-friendly LaTeX and Markdown support, top-down macro-to-micro checklist ordering (Phases 0–4), section and everyday genre norms (including captions, proposals, and reviewer rebuttals), anti-AI-cliché rules, and `scripts/quick_validate.py`. See [CHANGELOG.md](CHANGELOG.md) for full release notes.

## Repository Layout

```text
LICENSE
CHANGELOG.md
CONTRIBUTING.md
CONTRIBUTORS.md
SKILL.md
README.md
.gitignore
.github/ISSUE_TEMPLATE/skill-feedback.md
.github/pull_request_template.md
assets/hero.png
assets/demo-review.png
assets/detector-check.png
agents/openai.yaml
references/revision-checklist.md
scripts/quick_validate.py
```

## Contributing

Checklist improvements, clearer examples, and install fixes are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Contributors

See [CONTRIBUTORS.md](CONTRIBUTORS.md). Current contributors are derived from git history.

## License

MIT. See [LICENSE](LICENSE).
