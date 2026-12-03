# manuscript-writing

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Skill format](https://img.shields.io/badge/skill-SKILL.md-blue.svg)
![Agents](https://img.shields.io/badge/agents-Codex%20%7C%20Claude%20Code%20%7C%20OpenClaw-purple.svg)

`manuscript-writing` helps AI editors revise scientific manuscripts, proposals, and technical reports. It follows the argument across sentences, preserves the author’s level of certainty, and checks that smoother wording still conveys the same scientific claim.

**In a blind test of 42 scientific revisions, both reviewers preferred the skill over unaided AI on 22 examples. They preferred unaided AI on one, tied the editors on 12, and gave mixed votes on seven.**

[Install the skill](#install) · [Try revision or review mode](#use) · [Read the editing checklist](references/revision-checklist.md)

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

- **Revision** edits the supplied text directly. For document inputs, the skill creates a revised copy and reserves comments for unresolved questions or verification needs.
- **Review** gives actionable feedback. For documents, it places comments in a new copy where supported. Otherwise, it provides a separate report with quoted passages and locations.

Both modes follow the [revision checklist](references/revision-checklist.md). For pasted text, unresolved evidence questions appear under `Needs Verification` by default. Ask for revised text only to receive just the passage.

## Compatibility

| Agent | Install target | Invocation style |
| --- | --- | --- |
| Codex | `${CODEX_HOME:-$HOME/.codex}/skills/manuscript-writing` | `Use $manuscript-writing ...` |
| Claude Code | `~/.claude/skills/manuscript-writing` or `.claude/skills/manuscript-writing` | `/manuscript-writing ...` |
| OpenClaw | `~/.openclaw/skills/manuscript-writing` or `skills/manuscript-writing` | Use when the request matches the skill description |
| Generic AI agent with web or repo access | Send the repo link: `https://github.com/YSLAB-ai/manuscript-writing` | Ask it to read `SKILL.md` and follow `references/revision-checklist.md` |
| Web-based AI chat, such as ChatGPT or Gemini | Send the repo link if the chat can open URLs; otherwise paste `SKILL.md` and `references/revision-checklist.md` | Ask for `revision` mode to edit text or `review` mode to list suggestions only |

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

Use this when you want the document edited.

```text
Use $manuscript-writing in revision mode on this manuscript section.
Edit the text directly, preserve technical meaning, and return a revision log plus any Needs Verification items.
```

For document files:

```text
Use $manuscript-writing in revision mode on this DOCX/PDF.
Create a new revised document. Apply supported edits in the text, keep my original unchanged, and use comments only for unresolved verification notes or author questions.
```

For Claude Code:

```text
/manuscript-writing revision mode: help readers follow the reasoning in this paragraph and preserve its technical meaning.
```

### Review Mode

Use this when you want comments only.

```text
Use $manuscript-writing in review mode on this draft.
Do not edit the document. List issues, why they matter, and specific suggested actions.
```

For document files:

```text
Use $manuscript-writing in review mode on this DOCX/PDF.
Create a new commented document. Do not edit the manuscript body; put suggested revisions, citation needs, and verification steps in comments.
```

For Claude Code:

```text
/manuscript-writing review mode: critique this introduction without editing it.
```

## Repository Layout

```text
LICENSE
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
```

## Contributing

Checklist improvements, clearer examples, and install fixes are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Contributors

See [CONTRIBUTORS.md](CONTRIBUTORS.md). Current contributors are derived from git history.

## License

MIT. See [LICENSE](LICENSE).
