# Changelog

All notable changes to `manuscript-writing` are documented in this file.

## [1.5.2] - 2026-12-30

### Changed

- Give readers the reason for each step when the source supports it. Keep related findings close together and place technical detail where it helps explain the result.
- Check meaning independently against the original. Repair a change in scope without breaking the connection between sentences.
- Clarify the difference between review alone and a combined request to review and revise.
- Evaluate v1.5.2 on [72 earlier drafts](benchmark/v1.5.2-drafts-sources.csv) and [72 published passages](benchmark/v1.5.2-articles-sources.csv). Record blind ratings, meaning concerns and flow problems for each comparison with unaided AI.

## [1.5.1] - 2026-12-30

### Changed

- Let the order of explanation change while preserving the scope, strength and attribution of each claim. Bring related results together and explain the purpose of a step when the manuscript supports it.
- Check the edited text against the original in both directions. Recover secondary points and remove unsupported implications. Distinguish an illustration from a requirement and a possibility from a completed result.
- Remove an unsupported detail from the hypothetical drafting example.
- Compare v1.5.1 with unaided AI on [48 early drafts](benchmark/v1.5.1-linked-sources.csv) and [48 published passages](benchmark/v1.5.1-published-sources.csv). Keep the two results separate. Include scores, fidelity ratings, flow issues and paper decisions.
- Repair an older comparison link and check for malformed Markdown destinations in the repository validator.

## [1.5.0] - 2026-12-30 (experimental)

### Changed

- Write the complete passage first. Use a separate [finishing pass](references/finish.md) to check the argument, voice, omissions and unsupported implications against the original.
- Give a step its supported purpose, keep comparisons together and remove repeated explanations across paragraph boundaries. Preserve connections that take a full sentence to explain.
- Load [file handling](references/files.md), [drafting](references/drafting.md) and [specialized checks](references/revision-checklist.md) when relevant. Keep proofreading narrow and the body unchanged in review mode.
- Keep uncertainty and author judgments separate from an editor’s verification notes. Reuse established abbreviations. Preserve the choice of first person when explicitly requested.
- Compare both versions and unaided AI on [96 papers](benchmark/v1.5.0-sources.csv) using different blind panels for revision quality and reading flow.

## [1.4.0] - 2026-12-30

### Changed

- Rebuild disconnected paragraphs around a question or finding. Check how each paragraph leads to the next and trace the main questions through to the paper’s conclusions.
- Explain a step’s stated purpose or the function evident from the design. Avoid inventing motives or causes, and distinguish intended outcomes from observed results.
- Show how to connect a limitation to a follow-up measurement and retain uncertainty about what remains unexplained. Preserve the scope of narrow edits.
- Compare v1.4, v1.3, and unaided AI on 24 tasks spanning sentences through short papers and six additional paragraphs without explicit guidance on flow. Report [pilot ratings](benchmark/v1.4.0-pilot.csv) and [final ratings](benchmark/v1.4.0-ratings.csv) separately from earlier studies.
- Evaluate the fixed skill on [20 historical papers](benchmark/v1.4.0-sources.csv) in a separate [four-way comparison](benchmark/v1.4.0-publications.csv) with v1.3, unaided AI and the published text.
- Separate fidelity-first rankings from a source-free flow comparison. Retest a paragraph revision on the same excerpts with fresh AI judges. The release retains the initial paragraph instructions.

## [1.3.0] - 2026-12-28

### Changed

- Add a [drafting guide](references/drafting.md) for planning a section or paper from evidence. Group findings with the comparisons, controls, and qualifications readers need to interpret them.
- Distinguish technical plain language from writing for general readers. Discourage first person unless the author explicitly requests it. Preserve attribution without repetitive passive constructions.
- Check how paragraphs develop a point, how sentences express relationships, and whether the main question receives a supported answer across sections.
- Evaluate drafting separately from sentence and passage revision. Include a third blind review of the same 48 drafts and report results for the pilot and final guides separately.

## [1.2.0] - 2026-12-14

### Changed

- Check first use across the document, reuse established abbreviations, and revisit definitions after moving text. Account for standalone abstracts, captions, tables, and partial excerpts.
- Clarify relationships supported by the source, repair missing grammar, and preserve the author’s reasoning, qualifications, judgments, and notation.
- Match captions to the intended figure version. Distinguish requested artwork changes from content visible in the current draft.
- Clarify review, drafting, proofreading, and text-only delivery. Restrict default in-place edits to tracked text targets and check annotated outputs for unintended changes.
- Report a new blind comparison and separate context and behavior checks in the [README](README.md#scientific-editing-results).

## [1.1.0] - 2026-12-13

### Added
- **`draft` mode for everyday science writing:** Turn rough lab notes, bullet outlines, figure takeaways, or point-by-point reviewer rebuttal notes into connected scientific prose using only supplied facts and explicit `[TODO: ...]` (or `\todo{...}`) placeholders for missing details.
- **Edit-depth tiers (`light`, `standard`, `deep`):** Match editing intensity to the task so quick proofreading or single-paragraph revisions stay focused without triggering full pre-submission verification lists, while `deep` mode runs comprehensive cross-reference, unit/denominator, and optional literature checks.
- **First-class LaTeX, Markdown, and Git workflows:** Explicit syntax preservation for `.tex`, `.bib`, `.md`, `.qmd`, and `.typ` (`\cite{}`, `\ref{}`, `\eqref{}`, `\label{}`, math environments, `siunitx` macros, and author comments), defaulting to in-place edits inside Git repositories so `\input{}` builds and `git diff` work naturally.
- **Section and everyday genre guidance:** Tailored micro-rules in [references/revision-checklist.md](references/revision-checklist.md) for abstracts, introductions, methods, results vs. discussion, figure/table captions, point-by-point reviewer responses (rebuttals), and grant proposals/technical reports.
- **Concrete anti-LLM-tic guardrails:** Explicit prohibitions against synthetic AI participial commentary tails (`"..., highlighting its potential for..."`, `"..., paving the way for..."`) and cliché filler vocabulary.
- **Repository validator (`scripts/quick_validate.py`):** Automated check for `SKILL.md` frontmatter, internal Markdown links/heading anchors, and `README.md` repository layout consistency.
- **Antigravity / `.agents` installation support:** Added Antigravity and `.agents/skills` install targets to [README.md](README.md).

### Changed
- **Reordered checklist top-down (Phases 0–4):** Moved macro argument structure, paragraph flow, and evidence alignment ahead of word-level precision and tone polishing so execution order matches the macro-first editing principle.
- **Opt-in tone calibration for peer review:** Preserved strict non-alteration of unverified claims by default, while allowing conservative softening of unsupported absolutes (`"proves"`, `"unprecedented"`, `"first-ever"`) when the author explicitly asks to tone down hype (logged in the revision log).
- **Clarified literature search, dual-mode output, and silent check tracking:** Scoped external literature searches to `deep` mode or explicit requests, consolidated combined `review` + `revision` deliverables to avoid duplicate comment churn, and made internal checklist tracking silent by default.
- **Fixed boundary-condition example in checklist:** Explicitly labeled the supplied temperature and bias inputs in Phase 2 so models do not imitate adding unstated `"and bias conditions"` qualifiers.

## [1.0.0] - 2026-12-13

Baseline commit: `3787a59`

### Added
- **Blind scientific editing evaluation (2026-12-02):** Published 3-way blind review benchmarks across 42 scientific passages (22 unanimous wins for the skill vs. 1 for unaided AI) and side-by-side causal/condition preservation examples in [README.md](README.md).
- **Author voice, causal scope, and paragraph progression safeguards (2026-12-02 – 2026-12-13):** Strengthened rules protecting author intent, motivating insights, observational vs. causal grammar, and added/lost meaning checks.

## [0.2.0] - 2026-09-26

### Changed
- **Document output and evidence alignment (2026-05-18 – 2026-09-26):** Defined non-destructive `-reviewed` and `-revised` file handling for `.docx` and `.pdf`, anchored comment conventions, and streamlined scope rules in [SKILL.md](SKILL.md).

## [0.1.0] - 2026-04-30

### Added
- **Initial release:** Core `SKILL.md` and `references/revision-checklist.md` supporting `revision` and `review` modes across Codex, Claude Code, OpenClaw, and generic AI chat workflows.
