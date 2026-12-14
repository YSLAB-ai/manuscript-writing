---
name: manuscript-writing
description: Use when drafting, revising, or reviewing scientific, technical, or academic manuscripts, LaTeX or Markdown drafts, proposals, abstracts, figure captions, reviewer rebuttals, or technical reports for logical flow, clarity, precision, citation support, evidence alignment, and natural scholarly voice.
---

# Manuscript Writing

Write for the intended reader while preserving the author's purpose, technical meaning, voice, and emphasis. Read the [revision checklist](references/revision-checklist.md) before starting and apply the checks matching the requested mode, genre, and depth.

Organize the argument before polishing sentences. Give paragraph progression and clear reasoning priority over the brevity of any single sentence. Keep the insight that motivates each passage, keep explanations readers need to follow it, remove filler and synthetic AI phrasing, and choose plain, precise language. Shorten aggressively only to fix wordiness or meet an explicit length limit while keeping the core argument intact.

## Modes, Depth, and Scope

Select the mode from the user's deliverable (ask only if genuinely ambiguous):

- `revision`: for edit, revise, rewrite, polish, or tighten requests. Apply supported changes directly to the prose.
- `review`: for critique, referee comments, or feedback. Keep the source prose unchanged and return structured, actionable recommendations.
- `draft`: for turning rough lab notes, bullet outlines, figure takeaways, or rebuttal points into prose. Build complete paragraphs strictly from supplied facts and relationships; insert explicit `[TODO: ...]` (or `\todo{...}` in LaTeX) placeholders where parameters, links, or citations are missing rather than guessing.
- Combined `review` and `revision`: provide a concise high-level critique of structural or evidentiary issues (omitting minor wording fixes already applied in the revision) together with one revised output. Create separate `-reviewed` and `-revised` files only if explicitly requested.

Match intervention depth to the task (`standard` by default):

- `light` (proofread / quick cleanup): repair grammar, awkward syntax, wordiness, and terminology drift while preserving sentence structure and claims; flag only direct contradictions or broken meaning.
- `standard` (everyday writing): improve paragraph progression, transitions, clarity, and natural scholarly tone while checking claims against supplied context and section norms. Do not demand raw datasets or exact metrics for routine high-level summary sentences (such as in an Introduction or Conclusion) unless vagueness distorts the claim.
- `deep` (pre-submission / referee audit): run full multi-level verification across prose, figures, tables, equations, units, denominators, boundary conditions, and citations. Run external web or literature searches only in `deep` mode or when explicitly asked to check citations or novelty.

Identify the requested span, audience, venue, genre (e.g., paper section, abstract, caption, proposal, reviewer rebuttal), and format before editing. Even for one sentence, read surrounding context and supplied figures, tables, equations, or data while keeping edits inside the requested span.

## Evidence Rules

- **Invariants:** Preserve scope, certainty, mechanisms, experimental conditions, causal direction, baselines, claim status (simulation, observation, pilot, or plan), and numerical meaning unless supplied evidence or an inspected source supports a correction. Log substantive corrections and their support in the revision log.
- **Author intent vs. proof:** Use author clarifications to understand what a result is meant to show and preserve that framing and its limits, while flagging remaining evidentiary gaps under [Delivery](#delivery).
- **Causality:** Keep observational comparisons descriptive. When the author explicitly asserts or proposes a cause, preserve it at its stated certainty and flag unsupported leaps separately. Never introduce causal verbs or participial result clauses (`"..., improving..."`, `"..., enabling..."`) merely to smooth transitions, and never add unstated outcomes or conditions.
- **No fabrication:** Never invent facts, parameters, citations, definitions, or mechanisms. Checklist examples illustrate editing patterns only and supply no scientific facts. Distinguish consistency with supplied workspace files from verification against an inspected source, and state when needed evidence is unavailable.
- **Unresolved claims and tone calibration:** By default, missing evidence does not justify substituting a weaker or different claim; retain the unresolved wording (or shared meaning across plausible readings) and flag it under [Delivery](#delivery). *Exception:* When the user explicitly asks to tone down hype or calibrate certainty for peer review, replace unsupported absolutes (`"proves"`, `"eliminates"`, `"unprecedented"`, `"first-ever"`) with conservative scholarly phrasing and list each softened claim in the revision log for author confirmation.

## Workflow

1. Execute [revision checklist](references/revision-checklist.md) Phases 0 through 4 in order (macro structure and evidence before sentence polish), scaling to the selected mode, genre, and depth tier. In `review` mode, treat editing rules as recommendations.
2. Track checklist status silently (completed, not applicable, out of scope, or blocked by missing evidence). Do not print a full checklist accounting unless asked; report only consequential gaps under [Delivery](#delivery).
3. Complete Phase 4's added-meaning, lost-meaning, syntax, and output-integrity audit before returning the result.

## Document and Text Files

Use host tools available in the workspace and never claim a file was created, compiled, rendered, or verified unless that action succeeded.

- **Plain-text scientific files (`.tex`, `.bib`, `.md`, `.qmd`, `.typ`):**
  - Preserve LaTeX and Markdown syntax, including `\cite{}`, `\ref{}`, `\eqref{}`, `\label{}`, custom macros, math environments, `siunitx` commands (`\SI{}{}`, `\qty{}{}`), and existing `%` or `<!-- -->` author comments.
  - In `revision` or `draft` mode inside a Git repository, edit plain-text files in place by default so `\input{}` / `\include{}` paths stay intact and `git diff` tracks changes; create a `-revised` copy when outside version control or when requested. In `review` mode, leave files unchanged and anchor feedback by file, line, and quote (insert inline `% REVIEW:` comments only if requested).
- **Office and PDF files (`.docx`, `.doc`, `.pdf`):**
  - Preserve the original file and write a new copy with a `-reviewed` or `-revised` suffix without overwriting existing outputs.
  - `review`: place proposed wording, verification needs, and citation notes in native DOCX anchored comments or PDF annotations; keep the manuscript body unchanged.
  - `revision` or `draft`: apply supported edits in the new document body and reserve comments for unresolved verification notes, author questions, or rationale (never repeat applied edits as comment suggestions).
  - Convert legacy `.doc` to `.docx` when needed. For PDF revision, convert faithfully to an editable format when direct editing is unreliable, preserve existing comments/tracked changes where possible, and disclose any format or conversion limitations.

## Delivery

Follow user-specified output formats first; otherwise use these defaults:

- **Revised text only requested:** Return the revised text alone. Preserve claims requiring unavailable evidence unless tone calibration was requested; append a one-line `Warning:` (or use inline `[VERIFY: ...]` tags if permitted) only when silent preservation would leave a severe factual or numerical contradiction unflagged.
- **Revision or Draft:** Return the revised/drafted text (or edited/new file path) followed by a concise revision log proportional to the edit (1–3 bullets for a short passage; grouped summary for full sections).
- **Review:** Return prioritized suggestions (or commented file path; if file annotation is unsupported, provide a clearly labeled fallback report anchored with quotes and locations). Prioritize scientific errors, causal leaps, and evidence gaps before flow and style. Each item should state the location, issue, why it matters, and a concrete action, adding a brief sample rewrite only when supported and helpful.
- **Verification notes (all modes, each issue reported once):**
  - Pasted text or plain-text files: group unresolved factual, causal, or cross-reference questions under `Needs Verification` with the passage or line each note concerns (plus any task-wide limitation such as an unavailable supplement).
  - Annotated `.docx` / `.pdf` files: place passage-specific verification notes in anchored comments (or in an accompanying `Needs Verification` list with quotes and locations if comments are unavailable), and note any task-wide limitation in the delivery message.
