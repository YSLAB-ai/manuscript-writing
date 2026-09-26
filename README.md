# manuscript-writing

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Skill format](https://img.shields.io/badge/skill-SKILL.md-blue.svg)
![Agents](https://img.shields.io/badge/agents-Codex%20%7C%20Claude%20Code%20%7C%20OpenClaw-purple.svg)

![manuscript-writing hero](assets/hero.png)

`manuscript-writing` is an installable `SKILL.md` skill for revising and reviewing scientific, technical, and academic writing.

A few years ago, dissertation polishing meant a committee comment, a reference manager, and a 2 a.m. argument with Track Changes. This repo plays the toughest committee member for your AI assistant: every claim gets questioned, every vague flourish gets circled, and only evidence-bounded prose gets to walk across the stage.

## What It Does

This skill has two modes:

- `revision`: edits the manuscript or supplied text directly. For `.doc`, `.docx`, or `.pdf` inputs, it creates a new revised document and leaves the original unchanged; comments are reserved for unresolved verification needs, rationale, or author questions.
- `review`: comments on issues without editing the source. For pasted text, it lists actionable suggestions. For `.doc`, `.docx`, or `.pdf` inputs, it creates a new commented document with suggested revisions in the comments.

Both modes read `references/revision-checklist.md` before acting and follow the checklist sequentially. The skill uses verified facts only and flags unavailable evidence under `Needs Verification`.

## AI Slop Smoke Test

![AI detector smoke test](assets/detector-check.png)

In a user-reported GPTZero check of an earlier revision of this example, the original paragraph was reported as `100% AI-written`, while that revision was reported as human-written. The current example has since changed and has not been retested. The generated graphic illustrates the reported result; it is not a detector screenshot or a reproducible benchmark. The checklist targets unsupported praise, metaphor-heavy explanations, overconfident causality, missing citation boundaries, and disconnected fact-stacking.

This is not a promise that every output will pass any detector, and it is not a claim that detector scores prove authorship. GPTZero's own support documentation describes AI-detection results as probabilistic and advises against using a detector result as the only proof for academic punishment or discipline. Use this section as a practical "less AI slop" demonstration, not as an authorship guarantee. See GPTZero's note on [interpreting AI-detection results](https://support.gptzero.me/articles/7549392421-how-do-i-interpret-results-from-gptzero-s-advanced-sentence-scanning).

## Example

The image below demonstrates `review` mode: the source text remains unchanged while the skill marks weak spots and explains why they need attention.

![manuscript-writing review demo](assets/demo-review.png)

The paragraph below is a user-provided example of AI-written prose. The revision demonstrates editing with no supporting sources supplied: remove rhetorical flourishes, preserve the source's scientific claims, and flag what needs verification. The retained claims are not verified neuroscience or publication-ready conclusions. Citation placeholders do not add evidence or resolve the listed issues.

### Before

> Memory formation in the human brain is one of the most remarkable and intricate processes in biology, transforming fleeting moments of experience into lasting knowledge, emotions, and skills that define who we are. It begins the instant we perceive the world through our senses--sights, sounds, smells, and touches are rapidly converted into electrical and chemical signals that travel along neural pathways. These signals first enter short-term or working memory, a temporary "holding area" supported by the prefrontal cortex. For information to endure, it must undergo encoding and consolidation, a process heavily orchestrated by the hippocampus, which acts as a kind of "memory librarian," indexing new experiences and linking them to existing knowledge.
>
> At the cellular level, memory formation relies on synaptic plasticity--the brain's ability to strengthen or weaken connections between neurons. When we repeat an experience or pay close attention to it, synapses fire more efficiently through a mechanism called long-term potentiation (LTP), essentially "hard-wiring" the memory into neural circuits. Emotional events receive extra reinforcement from the amygdala, which is why we vividly remember where we were during major life moments. Over hours and days (especially during deep sleep), these fragile traces are stabilized and distributed across the cortex for long-term storage.
>
> In short, every memory we form is the result of billions of neurons communicating, adapting, and reorganizing themselves--an elegant biological symphony that turns the chaos of daily life into the coherent story of our lives.

### Review Mode Comments

- **Strip hyperbole**
  - Flagged text: "remarkable", "intricate", "elegant biological symphony"
  - Suggested action: Remove subjective praise; add specific mechanisms only when supported by available evidence.

- **Explain or remove metaphors**
  - Flagged text: "memory librarian", "hard-wiring"
  - Suggested action: Retain the explanation already present in the source; do not invent a mechanistic replacement for an unsupported analogy.

- **Calibrate certainty**
  - Flagged text: "which is why we vividly remember"
  - Suggested action: Flag the causal claim for evidence. Change its certainty only when evidence supports the new wording.

- **Verify numerical claims**
  - Flagged text: "billions of neurons"
  - Suggested action: Request evidence for the magnitude and its scope. Do not silently replace the number or remove a substantive claim.

- **Use transitions logically**
  - Flagged text: "In short"
  - Suggested action: Keep the transition only if the sentence accurately summarizes the preceding evidence; revise the overgeneralized claim.

- **Verify citation coverage**
  - Flagged text: claims about working memory, hippocampus, LTP, amygdala, sleep, and cortical distribution
  - Suggested action: Add citations or mark these claims as needing verification.

- **Audit multi-level flow and logic**
  - Flagged text: the paragraph sequence moves from sensory encoding to working memory, hippocampal consolidation, synaptic plasticity, emotional modulation, and cortical distribution.
  - Suggested action: Clarify relationships supported by the source. Flag missing relationships rather than inventing a single sequence or causal connection.

### Revision Mode Output

> Memory formation transforms experiences into lasting knowledge, emotions, and skills. It begins the instant we perceive sensory inputs, which are rapidly converted into electrical and chemical signals that travel along neural pathways [citation needed]. These signals first enter short-term or working memory, a temporary store supported by the prefrontal cortex [citation needed]. For information to endure, it must undergo encoding and consolidation. The hippocampus coordinates this process by indexing new experiences and linking them to existing knowledge [citation needed].
>
> At the cellular level, memory formation relies on synaptic plasticity, the strengthening or weakening of connections between neurons [citation needed]. When an experience is repeated or receives close attention, synapses fire more efficiently through long-term potentiation [citation needed]. Emotional events receive additional reinforcement from the amygdala, which explains vivid recall of major life events [citation needed]. Over hours and days, especially during deep sleep, these memory traces stabilize and become distributed across the cortex for long-term storage [citation needed].
>
> In short, every memory results from billions of neurons communicating, adapting, and reorganizing [citation needed].

### Revision Log

- Removed subjective intensifiers and metaphor-heavy phrasing.
- Used explanations already present in the source in place of the librarian and hard-wiring metaphors.
- Removed the unused abbreviation after long-term potentiation.
- Kept the systems-to-cellular paragraph transition without adding a new causal bridge.
- Retained unresolved scientific claims and marked them for verification rather than treating softer wording as a correction.

### Needs Verification

- Verify the asserted sequence from perception to working memory and consolidation, including the scope of the hippocampus and prefrontal-cortex claims.
- Verify the description of synapses firing more efficiently, its relationship to long-term potentiation, and the claimed causal explanation for emotional recall.
- Verify the timing, sleep-stage, and cortical-storage claims and the assertion that every memory involves billions of neurons.
- Confirm whether the paragraph should remain general or be narrowed to a specific memory type, organism, method, or evidence base.
- Supply references for retained scientific claims before treating this as a publication-ready revision.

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
/manuscript-writing revision mode: edit this paragraph for academic precision and concision.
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
