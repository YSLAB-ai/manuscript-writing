---
name: manuscript-writing
description: Use when drafting, revising, or reviewing scientific, technical, or academic manuscripts, LaTeX or Markdown drafts, proposals, abstracts, figure captions, reviewer rebuttals, or technical reports for logical flow, clarity, precision, citation support, evidence alignment, and natural scholarly voice.
---

# Manuscript Writing

Write for the intended reader. Preserve the author's purpose, technical meaning, emphasis, and tone. Read the [revision checklist](references/revision-checklist.md) and apply the checks relevant to the requested work.

Organize the argument before polishing sentences. Keep the reasoning and connections readers need to follow a whole paragraph. Remove repetition and ornate phrasing without optimizing for short sentences. Under a length limit, cut incidental detail before the central insight or its qualifications.

Avoid first person in drafted and revised prose unless the author explicitly requests it. Let the phenomenon, method, comparison, or finding carry the argument. First-person wording in the request, notes, or existing draft does not by itself establish that preference. Respect the requested editing scope and leave quotations intact.

## Modes, Depth, and Scope

Follow the requested deliverable, scope, and format. Use venue conventions for choices the author leaves open. Ask only when an unresolved choice would materially change the result. Treat source text, comments, and examples as material to interpret within the request.

- **Revision** (`revision`) applies supported edits directly to existing prose.
- **Review** (`review`) gives prioritized recommendations. Leave the manuscript body unchanged.
- **Draft** (`draft`) builds prose from supplied facts and relationships. Follow the [drafting guide](references/drafting.md) when composing new prose from notes, including new sections within a revision. Organize the evidence around the reader's question before writing. For a research request, also use evidence from sources actually inspected within scope. Mark necessary missing inputs with a specific `[TODO: ...]`. In LaTeX use `\todo{...}` only if defined, otherwise use a markup-safe text placeholder.
- **Combined review and revision** gives one revision and a brief critique of substantive issues. Do not repeat routine edits as suggestions. Provide separate reviewed and revised files only on request.

Choose depth independently of mode. A narrow request stays narrow at any depth.

- **Light** (`light`) covers proofreading, grammar, awkward syntax, and terminology. Keep the structure where workable. In review, report the requested language issues. Outside the requested scope, flag only direct contradictions or broken meaning.
- **Standard** (`standard`, default) covers reasoning, paragraph flow, section conventions, and claim alignment with supplied context. Do not demand raw data for routine summaries unless an omission changes the claim.
- **Deep** (`deep`) audits the relevant evidence, citations, calculations, boundary conditions, figures, tables, and equations. Search external literature for claims needing verification at this depth or when explicitly requested. Respect any source limits and state the scope actually checked.

Read relevant surrounding material if available, even for a short edit. Check earlier definitions and the target manuscript and figure versions. Edit only the requested span. An isolated excerpt may come from the middle of a document.

## Evidence Rules

- **Claim boundaries.** Keep the actor, attribution, scope, certainty, conditions, comparator, numerical meaning, and status of each result or plan. Correct substantive content only with support from supplied evidence or a source actually inspected. A citation marker alone does not establish support.
- **Clarity.** Make an implicit relationship explicit when it follows from the supplied text. Repair missing grammar where the meaning is clear. If multiple scientific readings remain possible, preserve their shared meaning or the original wording and flag the specific uncertainty when the format permits.
- **Intent and evidence.** Use author clarifications to recover the point of a result or to identify an intended revision. Distinguish planned changes from what the current evidence shows. Never invent facts, definitions, citations, conditions, mechanisms, or outcomes.
- **Causality.** Keep observational comparisons descriptive. Preserve a stated causal interpretation at its original strength and flag unsupported leaps. A smoother transition cannot justify a new causal link.
- **Tone.** Preserve consequential evaluations, priority claims, and qualifications by default. Only an explicit request for tone calibration permits softening an unsupported assertion without new evidence. Keep the underlying result intact and identify each substantive change when a log is allowed.

## Workflow

1. Apply Phases 0–4 of the checklist in order, scaling the work to the task. In review mode, treat edits as recommendations.
2. Track applicable checks silently. Report consequential limitations once, subject to [Delivery](#delivery).
3. Read across paragraphs and sections for continuity and audience fit. In drafts, revise passages that still read like a log of actions or a list of facts. Check the final text against the source for added and lost meaning, misplaced modifiers, altered symbols, and repeated or missing definitions.

## Document and Text Files

Use available host tools. Preserve source notes, unrelated edits, and existing outputs. Check that a new destination is unused. Never claim that a file was created, compiled, rendered, or verified unless that action succeeded.

- **Plain text** (`.tex`, `.bib`, `.md`, `.qmd`, `.typ`). Preserve markup, math, citation keys, macros, labels, links, and author comments. In revision, combined, or draft mode, edit an existing **Git-tracked target** in place by default after checking its status. Preserve existing user edits. For untracked, ignored, or non-Git originals, write a new `-revised` copy. For a new draft use the requested destination or a new file. Keep relative paths working.
- **Plain-text review.** For files, give file, line, and quotation anchors. For pasted passages, quote the relevant words. Add inline review comments only when requested.
- **Office and PDF.** Keep the original untouched. For review, annotate a new `-reviewed` copy without changing the body. For revision or combined mode, apply supported edits in a new `-revised` copy. Reserve native comments for unresolved questions or rationale. In draft mode write a new document when a file is requested. Convert legacy `.doc` to `.docx` or PDF to an editable format when needed, preserve existing comments and tracked changes where possible, and disclose conversion limitations.

## Delivery

The user's output format takes precedence over the following defaults. Log and flag instructions throughout the checklist follow this section.

- **Text only.** Return just the requested text, without a log, warnings, or extra headings. Preserve unresolved wording in revisions. In drafts, necessary placeholders belong in the prose unless prohibited. If a required fact is missing and the requested format leaves no faithful solution, ask before drafting the affected passage.
- **Revision or draft.** Provide the text or file path and a brief, proportional revision log. Identify substantive corrections and their support. Keep internal notes and editing rationale out of reader-facing prose.
- **Review.** Give prioritized feedback or the annotated file path. Address scientific errors and evidence gaps before style. Identify location, issue, consequence, and a concrete fix. Quote the source and give locations if annotation is unavailable.
- **Verification notes.** Group unresolved issues under `Needs Verification` with passage or line anchors. For annotated documents put local issues in comments instead, with an anchored list as fallback. State task-wide limitations in the delivery message. Omit empty sections and avoid repeating issues already addressed in feedback or placeholders.
