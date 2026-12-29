# manuscript-writing

![Version: 1.3.0](https://img.shields.io/badge/version-1.3.0-teal.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Skill format](https://img.shields.io/badge/skill-SKILL.md-blue.svg)
![Agents](https://img.shields.io/badge/agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20OpenClaw-purple.svg)

`manuscript-writing` helps AI editors draft, revise, and review scientific manuscripts, LaTeX/Markdown papers, proposals, reviewer rebuttals, and technical reports. It follows the argument across sentences, preserves the author’s tone and level of certainty, and checks that smoother wording still conveys the same scientific claim.

**In a blind comparison of 168 scientific revisions, both AI reviewers preferred v1.2.0 over unaided AI in 82 cases and preferred unaided AI in 11.** They tied the editors in 52 cases and gave mixed votes in 23.

[Install](#install) · [Use the skill](#use) · [Drafting guide](references/drafting.md) · [Editing checklist](references/revision-checklist.md) · [Version notes](CHANGELOG.md) · [Revision rankings](benchmark/v1.2.0-rankings.csv)

## Drafting tests

### v1.3.0 · December 2026

**The pilot guide outscored unaided AI on standalone sections. The advantage was smaller on short papers.** Across three blind reviews per case, its preference score was **89.6/100** for eight sections and **54.2/100** for four short papers. The final guide was tested separately against v1.2 and the pilot guide. There was no direct comparison of the final guide with unaided AI.

The [16 fictional studies and 48 drafts](benchmark/v1.3.0-drafts.json) cover two tests. Each case has three drafts and three sets of [rankings and ratings](benchmark/v1.3.0-drafting.csv). Reviewers prioritized fidelity to the notes, followed by the argument, paragraph flow, and voice.

| Test | Writer | Compared with | Wins | Ties | Losses | Score / 100 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Pilot · 12 cases | v1.3 pilot | v1.2 | 15 | 1 | 20 | 43.1 |
| Pilot · 12 cases | v1.3 pilot | Unaided | 26 | 4 | 6 | 77.8 |
| Pilot · 12 cases | v1.2 | Unaided | 30 | 1 | 5 | 84.7 |
| Follow-up · 4 papers | v1.3 final | v1.3 pilot | 5 | 1 | 6 | 45.8 |
| Follow-up · 4 papers | v1.3 final | v1.2 | 5 | 2 | 5 | 50.0 |

Wins, ties, and losses count individual reviewer votes. Each vote earns the first writer one point for a win, half a point for a tie, or zero for a loss. The score is the mean multiplied by 100. Three votes on one case still describe one case.

**First person.** In the pilot, 11 prompts left the voice open. First-person pronouns appeared in 10 of 11 unaided drafts and 10 of 11 v1.2 drafts. The pilot guide used first person only for the paper whose authors explicitly requested it. None of the four follow-up drafts from the final guide used first person. Reviewers had no pronoun targets.

**Paragraph flow.** The pilot exposed abrupt lists of procedures and awkward grammatical subjects. The final guide added a pass for paragraph development and natural attribution. On the four follow-up papers, the final guide averaged 4.58/5 for flow, compared with 4.67 for each alternative. This small test did not demonstrate an improvement in flow.

<details>
<summary>How the reviewers differed</summary>

The third review favored the pilot over v1.2 in seven of 12 cases, with four losses and one tie. The first two reviews together favored v1.2 in 16 of 24 votes. All three reviews are included at equal weight.

| Test | Comparison | Earlier two / 100 | Third / 100 | All three / 100 |
| --- | --- | ---: | ---: | ---: |
| Pilot · 12 cases | v1.3 pilot vs v1.2 | 33.3 | 62.5 | 43.1 |
| Pilot · 12 cases | v1.3 pilot vs Unaided | 70.8 | 91.7 | 77.8 |
| Pilot · 12 cases | v1.2 vs Unaided | 85.4 | 83.3 | 84.7 |
| Follow-up · 4 papers | v1.3 final vs v1.3 pilot | 31.3 | 75.0 | 45.8 |
| Follow-up · 4 papers | v1.3 final vs v1.2 | 43.8 | 62.5 | 50.0 |

Each reviewer also rated four dimensions from 1 to 5, with 5 strongest. The overall rank reflects editorial judgment. Rank 1 is best.

| Test | Writer | Fidelity | Argument | Paragraph flow | Voice and audience |
| --- | --- | ---: | ---: | ---: | ---: |
| Pilot · 12 cases | v1.3 pilot | 4.92 | 4.92 | 4.56 | 4.94 |
| Pilot · 12 cases | v1.2 | 4.97 | 4.94 | 4.78 | 4.94 |
| Pilot · 12 cases | Unaided | 4.67 | 4.64 | 4.50 | 4.89 |
| Follow-up · 4 papers | v1.3 final | 4.83 | 5.00 | 4.58 | 5.00 |
| Follow-up · 4 papers | v1.3 pilot | 5.00 | 4.67 | 4.67 | 5.00 |
| Follow-up · 4 papers | v1.2 | 4.75 | 4.92 | 4.67 | 5.00 |

</details>

<details>
<summary>Design and limitations</summary>

- **Pilot.** Two agents created separate sets of six prompts. Cases 1–6 informed development and cases 7–12 were reserved for a separate check. The pilot guide is available at [commit 17c45c3](https://github.com/YSLAB-ai/manuscript-writing/commit/17c45c3f7e045dd9554ca1a0fbadd332bcb18e18).
- **Follow-up.** A third agent created four new prompts for short papers. Each set used a separate writer per condition. All writers received the same prompts and evidence within each case. Preliminary drafts were excluded.
- **Original reviews.** Two AI reviewers per case saw anonymous candidates in varied orders. In each six-case set, each reviewer saw all six possible orders once. The second reviewer saw each candidate in a different position and read the cases in reverse order. Writers and original reviewers were from the same model family.
- **Additional review.** A third set of ratings came from a separately shuffled blind packet. Its model and settings were unverified. Review 3 in the CSV omits packet labels and uses the original case numbers. All submitted ratings were retained. One rationale incorrectly said a 182-word abstract exceeded a 190-word limit.
- **Scope.** The two tests used different prompts and writers. Neither establishes human preference or performance on full-length manuscripts. The older 240-case revision comparison below tested v1.2.

</details>

## Scientific editing results

### v1.2.0 · December 14, 2026

The editors received the same prompts and source passages. One used this skill and the other worked unaided. Two AI reviewers per case ranked both revisions and a reference edit in varying order, with identities hidden. They judged fidelity first, followed by clarity, flow, grammar, natural voice, and fit to the request.

| Material | Cases | Skill wins | Unaided wins | Both tie | Mixed | Skill score / 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Academic sentences | 144 | 64 | 9 | 52 | 19 | 69.6 |
| Research passages with earlier context | 24 | 18 | 2 | 0 | 4 | 83.3 |
| **Scientific subtotal** | 168 | 82 | 11 | 52 | 23 | 71.6 |
| General proofreading | 72 | 28 | 3 | 35 | 6 | 67.4 |
| **All cases** | 240 | 110 | 14 | 87 | 29 | 70.3 |

Wins and ties require agreement. Mixed votes include a preference paired with a tie or opposite preferences. The score averages individual reviewer votes, giving one point for a skill win, half for a tie, and zero for a loss, then scales the result to 100. The scientific score of **71.6** comes from 180 votes for the skill, 35 for unaided AI, and 121 ties. The two ratings of each passage describe one case.

### What the comparisons tell us

- **Manuscript context.** In 20 passages, earlier excerpts defined 31 terms used again in the target, counting a term once per passage. The v1.2 editor, the unaided editor, and a separate v1.1 editor each reused all 31 short forms without repeating the definitions. No improvement over v1.1 was demonstrated on this check.
- **Human references.** Only the 24 research passages had verified human edits. Both reviewers preferred each AI revision to the tracked edit in all 24. A tracked edit can change just one detail or reflect information elsewhere in the manuscript. The AI editors revised the entire excerpt, and the reviewers saw selected context. This result cannot establish superiority over human editing.
- **Limitations.** The editors and reviewers were separate agents from the same model family. The 216 external references have distinctive punctuation spacing that may have biased rankings against those references. Shared preferences and repeated projects limit generalization. These scores measure editorial preference. Scientific accuracy still requires checking the evidence. The 240-case study compared v1.2 with unaided AI. The direct comparison with v1.1 below uses just the research subset.

<details>
<summary>Sample, scoring data, and separate behavior checks</summary>

The sample used 144 academic sentences from `sft_scientific`, 72 general sentences from `sft_pro_editor`, and 24 tracked passages from nine research projects. Reference authorship in the two sentence datasets is unverified. The main comparison uses the two AI edits within each ranking. The external sentences were sampled across seven editing prompts with seed `20261214`, screening for duplicates, previously tested originals, and extraction quality. The tracked set includes two full paragraphs and 22 complete-sentence excerpts from longer paragraphs. Selection favored available context.

The 24 research cases included earlier text supplied to both editors and reviewers as prior context in the same section for the exercise. This setup tests continuity in excerpts. The model did not edit complete manuscripts. An isolated sentence received no automatic advantage for expanding or retaining abbreviations. Figure captions were excluded from the scored sample because tracked caption changes can anticipate later artwork.

After editing, four fresh reviewers each ranked 120 cases. Candidate positions were balanced by source group and rotated for the second review. In 61 cases the two AI versions were identical after whitespace normalization. Both reviewers tied each of those pairs.

The [anonymous rankings](benchmark/v1.2.0-rankings.csv) contain one row per case. Each reviewer’s three rank columns use 1 for the best candidate and equal numbers for ties. Compare the skill and unaided ranks within each reviewer, then apply the agreement and score rules above. The reviewer numbers identify two passes per item. Source passages, manuscript paths, and unpublished edits are omitted.

Separately, v1.1 and v1.2 each met the criteria for 12 constructed tasks covering abbreviation reuse, figure versions and callouts, qualifiers, notation, fragments, causality, drafting, review, and author intent. The figure tasks supplied descriptions of the artwork. These checks are outside the 240 scored cases.

</details>

### How did v1.2 compare with v1.1?

Two additional blind reviewers compared the versions on the same 24 research passages with the same preceding context. The order was reversed between reviewers.

| Cases | v1.2 wins | v1.1 wins | Both tie | Mixed | v1.2 score / 100 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 24 | 11 | 4 | 2 | 7 | 62.5 |

This [exploratory comparison](benchmark/version-comparison.csv) reuses the research subset. It is too small to establish a general advantage or isolate the effect of an individual rule. In case 237, both reviewers preferred v1.1. It kept the broader phrase “prepared by” for a list of processing methods. The v1.2 edit changed it to “grown by,” implying that every listed step was a growth method.

A separate blind AI reviewer comparing all 72 research edits with their source text flagged substantive differences in 0 of 24 v1.2 edits, 6 of 24 unaided edits, and 13 of 24 tracked human edits. Those flags measure departures from the excerpt, including possible corrections. The reviewer missed the wording issue in case 237.

## Two examples from the blind test

These short excerpts show one preference in each direction. The case numbers refer to the anonymous rankings.

| Case | With the skill | Unaided AI | What mattered |
| --- | --- | --- | --- |
| 014 · Optimization | “The optimal parameter values” | “the best-fit parameters” | The source mentions minimization. Both reviewers preferred the skill because fitting was unspecified. |
| 118 · Mixing temperature | “in thicker hydrogen layers” | “for thicker hydrogen layers” | Both preferred unaided AI. “In” can imply a location, while the source gives a condition. |

<details>
<summary>Historical comparisons on earlier versions</summary>

Before v1.1, a 54-case study recorded 24 unanimous wins for the skill, 2 for unaided AI, 19 ties, and 9 mixed cases. Its 42 scientific cases gave 22, 1, 12, and 7 respectively. An earlier 82-case study gave 26, 9, 36, and 11. Both rounds preceded the [causality and scope refinements](https://github.com/YSLAB-ai/manuscript-writing/commit/2a5c854039bafb74ede7cf5c7a91f536ca86240d).

The earlier 240-case v1.1 study included captions and used different inputs. It recorded 83 unanimous skill wins, 30 unaided wins, 86 ties, and 41 mixed cases. The caption subset included a table title and repeated artwork. In several cases a later figure supported a human change that readers of the caption alone had questioned. Differences in sampling, context, and judging prevent attributing score changes across studies to a particular rule.

</details>

## What It Does

- **Revision** edits existing prose. It keeps the reasoning that connects sentences, checks definitions across the manuscript, and preserves qualifiers, symbols, and attribution.
- **Review** gives prioritized feedback while leaving the body unchanged. It identifies the relevant version when captions and artwork disagree.
- **Draft** organizes supplied evidence around the reader’s question. It distinguishes an author’s established voice from lab shorthand, connects comparisons to their limits, and checks the paper from introduction to conclusion. Necessary missing inputs receive explicit placeholders. Research requests can also use evidence from inspected sources.
- **Depth** ranges from `light` proofreading through `standard` everyday editing to `deep` verification of the relevant evidence, calculations, and references.

The skill discourages first person unless the author specifically asks for it. An author who prefers that voice can say “Use first person plural throughout.” First-person wording in notes alone does not set the style.

The [checklist](references/revision-checklist.md) starts with the reading context and ends with an audit for added or lost meaning. For tracked plain-text targets the default is to edit in place. The skill preserves untracked originals and creates separate Office and PDF outputs. Ask for revised text only to omit the log and verification notes.

## Compatibility

| Agent | Install target | Invocation style |
| --- | --- | --- |
| Codex | `${CODEX_HOME:-$HOME/.codex}/skills/manuscript-writing` | `Use $manuscript-writing ...` |
| Claude Code | `~/.claude/skills/manuscript-writing` or `.claude/skills/manuscript-writing` | `/manuscript-writing ...` |
| Antigravity / Gemini | `~/.gemini/config/skills/manuscript-writing` or `.agents/skills/manuscript-writing` | Automatic on matching tasks or ask to use `manuscript-writing` |
| OpenClaw | `~/.openclaw/skills/manuscript-writing` or `skills/manuscript-writing` | Use when the request matches the skill description |
| Generic AI agent with web or repo access | Send the repo link `https://github.com/YSLAB-ai/manuscript-writing` | Ask it to read `SKILL.md` and follow the linked references for the task |
| Web-based AI chat, such as ChatGPT or Gemini | Send the repo link if the chat can open URLs. Otherwise paste `SKILL.md`, `references/revision-checklist.md`, and for drafts `references/drafting.md` | Ask for `revision`, `review`, or `draft` mode (and optional `light`, `standard`, or `deep` depth) |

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

Everyday paragraph or LaTeX section revision (`standard` depth by default; add `light` for quick proofreading or `deep` for a pre-submission audit).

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
Create a new commented document. Keep the manuscript body unchanged. Put suggested revisions, citation needs, and verification steps in comments.
```

### Draft Mode

For a complete paper, give the intended audience and the evidence, including the limits of each comparison. The [drafting guide](references/drafting.md) includes a worked example.

```text
Use $manuscript-writing in draft mode to write a short paper from these notes for a materials science journal.
Use plain English for researchers. Cover the full study, including the control that changed our interpretation.
```

For a single section or reviewer response, specify the target span.

```text
Use $manuscript-writing in draft mode to turn these lab bullets and Figure 3 takeaways into a Results subsection (or point-by-point reviewer response).
Use only the supplied facts and insert [TODO] placeholders wherever parameters or citations are missing.
```

## Version Notes

**v1.3.0 · December 28, 2026** adds a drafting workflow for scientific papers and sections, with guidance on author voice, paragraph development, audience, and continuity across sections. See the [changelog](CHANGELOG.md).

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
benchmark/v1.2.0-rankings.csv
benchmark/v1.3.0-drafting.csv
benchmark/v1.3.0-drafts.json
benchmark/version-comparison.csv
references/drafting.md
references/revision-checklist.md
scripts/quick_validate.py
```

## Contributing

Checklist improvements, clearer examples, and install fixes are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Contributors

See [CONTRIBUTORS.md](CONTRIBUTORS.md). Current contributors are derived from git history.

## License

MIT. See [LICENSE](LICENSE).
