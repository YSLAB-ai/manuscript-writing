# Scientific and Academic Writing Checklist

Execute Phases 0 through 4 in order (macro structure and evidence before sentence polish), scaling to the requested mode (`revision`, `review`, or `draft`), genre, and depth tier (`light`, `standard`, or `deep`). Preserve the author's technical meaning, including unresolved claims that require verification.

Example sentences in this checklist illustrate editing patterns only. Never treat their technical content as verified facts or insert them into a manuscript unless supported by the supplied material or cited sources.

## Phase 0: Scope, Genre, and Depth Setup

- [ ] **Identify Task Constraints and Depth Tier**

Identify the intended reader, purpose, venue, format (`.tex`, `.md`, `.docx`, `.pdf`, or pasted text), and length or style constraints. Explicit user and venue rules override stylistic defaults; ask only when missing context would materially alter the result.

Scale checks to the depth tier:
- `light`: skip structural reordering and deep literature/metric gap flags; focus on grammar, syntax, wordiness, terminology consistency, causal preservation, and Phase 4 meaning checks.
- `standard`: apply full paragraph-flow, evidence-alignment, precision, and natural-voice checks within supplied context without demanding raw datasets for routine high-level summary statements.
- `deep`: apply every check across text, figures, tables, equations, and citations; run external literature searches for priority/novelty claims only in `deep` mode or when explicitly requested.

For narrowly scoped tasks (such as abbreviation cleanup or grammar proofreading), run only the checks relevant to that task without adding unrelated verification requests. In `review` mode, treat all editing actions below as recommendations.

- [ ] **Apply Section and Everyday Genre Norms**

Tailor flow, detail level, and formatting to the specific scientific genre:
- **Abstracts:** Make standalone (context → specific gap → approach → key quantitative finding → implication). Respect strict word/character limits and avoid undefined or one-off acronyms.
- **Introductions:** Move from established knowledge to the specific unresolved limitation and how the present work addresses it. Allow high-level summary claims when supported later in the manuscript.
- **Methods:** Prioritize chronological or modular reproducibility over stylistic variety. Never trim calibration steps, sampling intervals, tolerances, equipment models, or software versions for brevity.
- **Results vs. Discussion:** Anchor Results paragraphs in observations and figures/tables while keeping observation distinct from speculation. In Discussion, allow mechanistic interpretation and literature comparisons matched to stated certainty (`"consistent with"`, `"suggests"`).
- **Figure and Table Captions:** Keep standalone clarity (concise title phrase or takeaway, panel-by-panel mapping `(a)... (b)...`, units, sample sizes, and error-bar definitions). Preserve noun-phrase caption titles where venue style expects them.
- **Point-by-Point Reviewer Responses (Rebuttals):** Maintain a courteous, direct, evidence-backed register. Keep a clear mapping: *Reviewer Comment → Direct Answer & Supporting Evidence → Exact Manuscript Change & Location*.
- **Grant Proposals and Technical Reports:** Preserve scannable structure, including numbered aims, bolded lead-ins, milestone lists, and explicit feasibility/risk-mitigation framing.

- [ ] **Anchor Author Intent, Draft Notes, and Claim Boundaries**

Before editing, identify what the author wants readers to take away, which observations or decisions make that point specific to this work, and which outcomes are primary, optional, or conditional. Use explicit author clarifications or an authoritative version designated by the author to resolve intent, and flag consequential ambiguities that remain.

Trace referents such as `"these results"` to the exact quantity, group, or event in surrounding sentences, and verify what a modifier describes before moving it. If context leaves several readings open, edit around the ambiguity and keep the original term when a narrower one would pick an unverified reading.

Match fragment handling to the mode:
- In `revision` mode on existing prose, repair ordinary grammar and clear omissions while preserving placeholders (`[cite]`, `\cite{?}`, `TBD`), links to neighboring sentences, and genuinely open fragments (do not invent a missing subject, action, or outcome).
- In `draft` mode from lab notes, outlines, or bullets, form complete, connected sentences strictly from supplied facts and relationships, inserting explicit `[TODO: ...]` (or `\todo{...}` in LaTeX) placeholders where needed parameters, steps, or citations are missing.

Decision rule: Change scope, certainty, mechanism, conditions, material system, or causal direction only when supplied evidence or an inspected source supports the correction (and log it in the revision log). Otherwise retain the claim and flag the unresolved issue — unless the user explicitly requested conservative tone calibration (see Phase 3).

Source: "The data proves that cryogenic operation eliminates current collapse."

With supplied measurements showing a reduction with a nonzero residual: "The data indicate reduced current collapse under the tested cryogenic conditions."

Without those measurements (default): retain the reported outcome and flag `"proves"` and `"eliminates"` under `Needs Verification` rather than guessing whether collapse was reduced or eliminated.

## Phase 1: Macro Argument and Paragraph Flow

- [ ] **Audit Multi-Level and Section Flow**

Plan logical order within the requested scope before polishing individual words. If readers must hunt for the question, finding, or decision that gives details meaning, move that anchor earlier or group related material while respecting required headings and procedural order.

For multi-paragraph passages, mentally set headings aside and check how each paragraph break advances the argument. Connect only relationships stated in the source or supported by supplied evidence; if a logical bridge is missing, flag it or suggest relocation rather than inventing a mechanism or experimental motive. Independent reference entries and step-by-step protocols may stand on their own.

Before: "The resistance increased from 10 ohms to 15 ohms. This increase occurred after thermal cycling. The cause of the increase was not determined."

After: "After thermal cycling, the resistance increased from 10 ohms to 15 ohms. The cause of this increase was not determined."

- [ ] **Develop the Paragraph Without Introducing Unstated Causality**

Read each paragraph as a unit: identify the question it answers and where a reader could lose the thread. When moving from a finding to a next step, restore or state the open question connecting them if the source supplies that relationship; if uncertain, preserve the uncertainty or flag it.

Draft: "We log when each parcel leaves the warehouse. We log when it is delivered. We want to know where delays occur. We plan to record when it reaches the depot."

Revision: "The dispatch and delivery records give us the total transit time for each parcel. On their own, those records cannot tell us how much of that time elapsed before the parcel reached the depot. We therefore plan to record its arrival there so we can examine the two legs separately."

Read every new transition and subject–verb pairing as a scientific claim:
- Participial links (`"allowing"`, `"thereby"`, `"leading to"`) and causal verbs (`"improves"`, `"reduces"`, `"prevents"`) can silently turn simultaneous observations or group comparisons into causal mechanisms.
- Keep observational comparisons descriptive unless the author makes the causal attribution or supplied evidence establishes it. Adding `"may"` to an invented mechanism still introduces a new hypothesis.

Comparison vs. cause: `"Samples stored indoors showed less wear"` reports an observed difference; `"Indoor storage reduced wear"` attributes the difference to storage. Likewise, `"The seal held and the pressure remained stable"` supports `"The pressure remained stable while the seal held"`, whereas `"The seal held, keeping the pressure stable"` asserts causation.

- [ ] **Verify Sentence Purpose**

Judge each sentence by its job in the paragraph (defining a gap, justifying a choice, documenting reproducible methods, reporting observations, interpreting results, or bounding limitations). An orienting or scale-bridging sentence can be essential even when it adds no new measurement. Cut or relocate detail only when full context confirms it plays no useful role; in an excerpt where relevance is uncertain, keep the sentence and ask for clarification.

- [ ] **Preserve the Point When Combining Sentences**

When tightening prose, keep what was found, why the author presents it, and any condition on the inference. Combine sentences only when subjects and logical relationships stay unmistakable. Under a word limit, trim incidental phrasing before cutting the central implication; if the source leaves an implication open, keep it open.

Draft: "Both explanations predict the first observation. Their predictions diverge later. Later observations could distinguish them if the difference is detectable."

Concise revision: "Both explanations predict the first observation, but later observations could distinguish them if they resolve the difference between the predictions."

- [ ] **Make Transitions Informative**

Use transitions that state the true logical relation (shared key term, `"because"`, `"however"`, `"under these conditions"`). Delete stock throat-clearing transitions (`"Furthermore, it is worth noting that..."`) that add no relational meaning. Remember that adjacent facts establish neither cause nor purpose on their own.

## Phase 2: Scientific Rigor and Evidence Alignment

- [ ] **Preserve the Status of Each Claim**

Keep verbs faithful to how something is known and how far the work has progressed: a model or simulation *predicts*, a measurement *records* or *shows*, an interpretation *proposes* what a result means, and a future plan differs from a completed test or confirmed commitment.

Example: If a pilot report times single runs of two procedures at 8 and 11 minutes and proposes repeated trials, the 3-minute difference describes those two runs; the pilot alone does not establish that one procedure is consistently faster.

- [ ] **Validate Problem Statements and Boundary Conditions**

When a passage states a research gap, verify what remains unknown and why it matters against supplied context or inspected literature (flagging unverified broad sweeps like `"No one has studied this material carefully"`).

State boundary conditions (temperature range, bias, geometry, sample size, model assumptions) where conclusions depend on them and supplied evidence specifies them; if boundaries are unknown, flag them rather than inventing qualifiers.

Bad: "The device is stable at cryogenic temperatures."

With supplied measurements spanning 4–77 K under 5 V forward bias: "The device remained stable across the tested cryogenic temperature range (4–77 K) and bias condition."

Without those supplied details: retain `"at cryogenic temperatures"` and flag which temperature range and operating conditions were actually tested — never append boilerplate such as `"and bias conditions"` unless bias was tested and reported.

- [ ] **Evaluate Evidence Presentation**

Read each conclusion alongside the observations, calculations, or citations supporting it. When a result informs a design or experimental decision, keep the decision criterion paired with the action (flagging missing thresholds rather than inventing them).

Decision rule: Never convert correlation into causation, bounded measurements into universal laws, or a single-device result into a technology-wide guarantee.

Bad: "The reduced resistance proves that the interface mechanism controls device reliability."

Suggested action: Flag both the causal interface attribution and the reliability leap for supporting evidence; do not substitute an unverified alternative mechanism.

- [ ] **Verify Citation Coverage and Specificity**

Check that published benchmarks, prior-work claims, and established mechanisms carry specific citations placed close enough to identify which clause each source supports, following venue style. Verify study results against the study's own data.

Bad: `"Cryogenic operation improves reliability [1]"` where `[1]` only describes cryogenic thermometry setups. Flag the mismatch rather than rewriting the claim merely to match `[1]`.

For `"novel"` or `"first"` priority claims: in `deep` mode (or when citation checking is requested), inspect available literature, report the scope inspected, and retain foundational references (recency alone is not superiority). In `light` or `standard` mode without literature search, flag unverified priority claims concisely.

- [ ] **Cross-Examine Data, Calculations, and Equations**

After combining or reordering sentences, check that every number retains its exact quantity, comparator, denominator, unit, uncertainty, significant figures, and time bounds. Compare prose values against figures and tables, and reproduce simple derived percentages or rates when inputs are present (allowing for stated rounding).

Example: With `B = 100` and `A = 120`, `"A is 20% higher than B"` does not equal `"B is 20% lower than A"` (20% below 120 is 96).

Verify that every equation variable, symbol, and relevant unit is defined at first use or in a notation table, redefining symbols only when scope intentionally changes.

- [ ] **Check Figure, Table, and Markup References**

Match every figure, panel, table, and equation callout against captions, axes, legends, and labels, rechecking after moving text. Fix unambiguous numbering slips; when a cited panel conflicts with a caption and multiple fixes are plausible, retain the callout and flag the conflict rather than guessing or dropping the panel letter. In LaTeX or Markdown, keep `\ref{}`, `\eqref{}`, `\cite{}`, `\label{}`, and link targets intact.

## Phase 3: Sentence Precision, Scholarly Tone, and Natural Voice

- [ ] **Write for the Intended Reader**

Read the draft without relying on private chat history. Supply brief context or definitions from supplied material when readers need to know *why* a comparison or step was chosen; flag missing premises. Replace private shorthand with concrete descriptions when the author has defined it (e.g., if `"cleared records"` is explained as `"entries checked by two cataloguers"`, use the concrete phrase; without that definition, retain and flag it). Keep drafting chatter out of reader-facing text.

- [ ] **Specify Vague Language and Ambiguous Adjectives**

Replace vague claims (`"This is an unresolved problem"`) and multi-meaning adjectives (`"fragile"`, `"strong"`, `"good"`) with exact physical, statistical, or operational terms (`"mechanically brittle"`, `"phase-unstable"`, `"low breakdown voltage"`) when supplied material supports them. In `standard` mode, allow concise high-level framing in Introductions, Abstracts, or Conclusions when nearby sentences or linked sections supply the specifics.

- [ ] **Quantify Qualitative Adverbs ("Show, Don't Tell")**

Replace rhetorical intensifiers (`"changes dramatically"`, `"very fast"`) with reported values, percentages, or orders of magnitude when available. Strictly separate rhetorical `"significantly"` from statistical significance (`p`, confidence intervals, test statistics); never infer statistical significance from effect size alone.

- [ ] **Standardize Terminology and Abbreviations**

Use one consistent term per concept rather than synonym cycling (`"elegant variation"`). Check abbreviations within the document's reading unit:
- Full manuscript: check body, captions, and tables; remove parenthetical acronyms defined once and never reused (`"Long-term potentiation (LTP) strengthens..."` → `"Long-term potentiation strengthens..."`).
- Standalone abstract: evaluate acronym reuse inside the abstract alone.
- Excerpt from a larger draft or LaTeX `\gls{}` macro workflow: keep definitions when downstream reuse cannot be ruled out.

- [ ] **Cut Repetition, Tautologies, and Ornate Phrasing**

Delete redundant modifiers (`"completely eliminate"` → `"eliminate"`, `"new innovation"` → `"innovation"`, `"future potential"` → `"potential"`) and restatements of points already clear, while keeping deliberate key-term repetition that bridges sentences and required summaries in standalone sections. Replace generic openings that could fit any paper with the study's actual choice, result, or reasoning.

- [ ] **Strip Hyperbole and Calibrate Scientific Certainty**

Remove empty subjective praise (`"groundbreaking"`, `"remarkable"`, `"exciting"`). Match certainty verbs (`"demonstrates"`, `"indicates"`, `"is consistent with"`, `"suggests"`) to the evidence while preserving mathematically or deductively proven certainty.
- **Default rule:** Do not silently alter substantive priority or outcome claims (`"first-ever"`, `"unprecedented"`, `"proves"`, `"eliminates"`) without evidence; retain and flag them.
- **Tone-calibration opt-in:** When the user explicitly asks to tone down hype or make claims conservative for peer review, replace unsupported absolutes with measured scholarly phrasing (`"proves"` → `"indicates"`, removing `"unprecedented"`) and list every softened claim in the revision log so the author can restore any claim backed by evidence.

- [ ] **Choose Voice to Fit Emphasis and Eliminate LLM Editorial Tics**

Pick grammatical subjects that carry the logic forward while keeping agency clear (`"It was demonstrated by the model that..."` → `"The model demonstrates that..."`; use first person where it clarifies author decisions and venue style permits). Keep concrete, natural phrasing that reflects the author's voice.

Strip synthetic AI writing habits:
- **No participial commentary tails:** avoid tacking `"..., highlighting the importance of..."`, `"..., underscoring its potential for..."`, `"..., paving the way for..."`, or `"..., demonstrating enhanced performance"` onto factual sentences.
- **No AI cliché vocabulary:** avoid filler such as *delve, pivotal, intricate, meticulous, tapestry, landscape, shed light on*, mechanical *"not only X, but also Y"* pairings, and routine *"Notably,"* / *"Importantly,"* sentence openers.
- **Functional cadence:** vary sentence length naturally — use short sentences for key findings or turns in the argument and compound sentences for genuine conditional or comparative relationships.

- [ ] **Fit Lists and Punctuation to the Genre**

Use cohesive paragraph prose in journal sections where narrative is expected, while preserving structured bullet lists, numbered aims, and parallel checklists in proposals, reports, protocols, and reviewer rebuttals. Break up sprawling dash-bridged clauses into clean sentences, preserving compound-word hyphens, minus signs (`−`), numeric ranges, and LaTeX notation (`--`, `---`, math mode).

## Phase 4: Final Output Audit

- [ ] **Check for Added Meaning**

Compare the draft sentence-by-sentence against the source: could the original be true while any part of the revision is false? Remove added list pairings, broadened categories, carried-over conditions that applied to only one finding, or implied causes (e.g., turning `"lower costs"` into `"lower costs and faster delivery"` or `"better overall performance"`).

- [ ] **Check for Lost Meaning**

Could every revised sentence be grammatically clean while the reader misses the author's central insight or motivation? Restore the reason for an experimental choice, the magnitude of the signal of interest, and stated conditions. Remove dismissive modifiers like `"only"` or `"negligible"` when they downplay the author's target signal, while keeping `"only"` when it restricts technical scope (`"only the annealed samples"`).

- [ ] **Perform Final Accuracy, Agency, and Markup Review**

Read continuously for rhythm, clarity, and faithful modality (who performed an action and whether it was possible, required, planned, or completed — `"The team need not repeat the test"` leaves open whether it was repeated). Recheck moved definitions, citations, and callouts. For `.tex` and `.md` inputs, confirm braces, math delimiters, `\cite{}`, `\ref{}`, `\SI{}{}`, tables, and code/comment blocks remain syntactically valid.

- [ ] **Verify Output Integrity and Deliver Cleanly**

Follow the requested format and [Delivery](../SKILL.md#delivery). Keep checklist accounting silent (do not output a 28-item status dump unless asked), report each unresolved verification issue once, and scale the revision log to the passage size.

For file tasks, confirm `.docx` / `.pdf` originals are untouched, generated files open with intact comments/tracked changes, or Git-tracked `.tex` / `.md` edits touch only the intended span. Disclose any tool, conversion, or missing-supplement limitations honestly.
