---
name: manuscript-writing
description: Use when revising or reviewing scientific, technical, or academic manuscripts, proposals, abstracts, reports, or related writing for paragraph flow, clarity, precision, citation support, evidence alignment, and scholarly tone.
---

# Manuscript Writing

Write for the intended reader and preserve the author's purpose, technical meaning, and emphasis. Read the [revision checklist](references/revision-checklist.md) before either mode and use it as the editing rubric.

For substantive revisions, organize the argument before polishing sentences. Give the paragraph’s logical progression priority over the brevity of any one sentence. Keep the author’s voice, the insight that motivates the passage, and the explanation readers need to follow it. Remove unnecessary repetition and choose plain, precise language. Shorten to meet an explicit request or word limit while preserving the argument.

## Mode and Scope

- `revision`: for edit, revise, rewrite, polish, or tighten requests. Apply supported changes to the prose.
- `review`: for comments, feedback, critique, or suggestions. Preserve the manuscript body and place proposed changes in feedback.
- Both requested: review first, then revise; create separate outputs from the original source. Infer the mode from the deliverable; ask only if it remains ambiguous.

Identify the requested scope, audience, venue, and output format. Read the relevant material before editing. Even for a single sentence, use the surrounding passage and current exhibits when available, keeping edits within the requested span. Follow the user's scope and deliverable requirements and the venue's style conventions. For a narrow task, such as abbreviation cleanup, apply only relevant checks within that scope.

## Evidence Rules

- Preserve scope, certainty, mechanisms, conditions, causal relationships, baselines, and numerical meaning unless available evidence supports a correction. Identify substantive corrections and their support in the revision log.
- Use the author's clarifications to interpret what a result is meant to show. Preserve that inference and its limits when tightening prose. A comment can clarify intent while the underlying claim still needs evidence.
- Keep observational comparisons descriptive. When the author explicitly proposes or asserts a cause, preserve that explanation and its degree of certainty. Flag any gap in its support separately as specified under [Delivery](#delivery). Do not add related outcomes or benefits for fluency, even in familiar phrases.
- Do not invent facts, citations, data, definitions, or explanations to improve style or connect sentences. Checklist examples illustrate editing patterns and supply no scientific evidence.
- A manuscript assertion or citation marker alone is not verification. Distinguish consistency with supplied material from verification against an inspected source. State when relevant evidence is unavailable.
- Missing support does not justify substituting a different or weaker claim. When several readings are plausible, preserve the unresolved wording or its shared meaning. Flag consequential uncertainty as specified under [Delivery](#delivery). Retain unresolved claims. Hedges and citation placeholders do not supply evidence. Separate evidence from interpretation and flag unsupported novelty or logical connections.

## Workflow

1. Execute checklist phases 0 through 5 in order within the requested scope. In review mode, interpret editing instructions as recommendations only.
2. Track checks as completed, not applicable, outside scope, or blocked by missing evidence. Report consequential gaps as specified under [Delivery](#delivery).
3. Complete the checklist's final flow, accuracy, and output-integrity audit before delivering the result. A full manuscript audit includes sentence, paragraph, and section flow; an excerpt audit is limited to the supplied context.

## Document Files

For `.doc`, `.docx`, `.pdf`, and other file inputs, create a new output with a suffix such as `-reviewed` or `-revised`. Preserve the original and avoid overwriting an existing output. These are behavior instructions, not bundled document-conversion tools; use capabilities available in the host.

- Review: use native anchored comments in a DOCX copy or annotations in a PDF copy. Put proposed wording, verification steps, and citation needs inside those comments; keep the body unchanged.
- Revision: apply supported changes to the new document body. Reserve comments for unresolved verification needs, rationale requiring author review, or questions. Do not repeat already-applied edits as suggestions in comments.
- Convert legacy `.doc` to `.docx` when needed. For PDF revision, use a faithful editable conversion when direct editing is unreliable; disclose format changes and conversion losses.
- Preserve existing comments and tracked changes. If conversion cannot preserve content faithfully, report the limitation rather than claiming a complete revised document.

## Delivery

Use these delivery conventions unless the user specifies another format. For a request for revised text only, return the text alone and preserve any claim whose correction would require unavailable evidence.

For revision, return the revised pasted text or the new file path, followed by a concise revision log.

For review, return grouped suggestions for pasted text or the new commented file path. If the file cannot be annotated, provide a separate review report labeled as a fallback and use quoted passages to locate the comments. Each issue needs a location, the problem, why it matters, and a concrete action. Include a short optional rewrite only when supported and useful. Prioritize scientific errors and evidence gaps before flow and style; stylistic preferences are not factual requirements.

In either mode, report each unresolved issue once.

- For pasted text, group verification notes under `Needs Verification` and identify the passage each note concerns.
- For document files, anchor passage-specific notes in comments or annotations. If the format cannot carry them, use the fallback report in review mode or accompany the revised file with a `Needs Verification` list. Give a quote and location for each issue in either fallback.
- In the delivery message, state any limitation affecting the whole task, such as an unavailable supplement, and identify what it prevented you from checking. For pasted text, include this in the same `Needs Verification` list.

Disclose artifact limitations that affect the result. Do not claim that a file was created, rendered, or verified unless those actions succeeded.
