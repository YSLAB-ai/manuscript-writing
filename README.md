# manuscript-writing

![Version: 1.5.2](https://img.shields.io/badge/version-1.5.2-teal.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Skill format](https://img.shields.io/badge/skill-SKILL.md-blue.svg)
![Agents](https://img.shields.io/badge/agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20OpenClaw-purple.svg)

`manuscript-writing` helps AI editors draft, revise, and review scientific manuscripts, LaTeX/Markdown papers, proposals, reviewer rebuttals, and technical reports. It follows the argument across sentences, preserves the author’s tone and level of certainty, and checks that smoother wording still conveys the same scientific claim.

**New in v1.5.2** · Explain the problem as you would to a colleague encountering it for the first time. Introduce a step where the reader can see why it belongs. Once the passage reads as a whole, check it against the original for changes in meaning and repair the affected wording. Routine revision uses 661 words of guidance, down from 4,762 in v1.4.0.

[Install](#install) · [Use the skill](#use) · [Finishing pass](references/finish.md) · [Drafting from notes](references/drafting.md) · [Editorial guide](references/revision-checklist.md) · [Version notes](CHANGELOG.md)

## Revising connected paragraphs with v1.5.2

Blind AI readers preferred the skill overall and for paragraph flow in both samples. It met the planned consistency standard on both. Readers found fewer interruptions and missing connections, but the skill still repeated some explanations in published prose.

Two new tests covered **144 papers** from 2013–2019. Each supplied two or three consecutive paragraphs. Three blind AI readers judged overall quality with the source visible. Another three read the edits for flow alone. Each score compares v1.5.2 with unaided AI. A win earns one point, a tie earns half and 50 out of 100 is an even split. Fidelity is scored out of five.

| Sample | Overall (95% interval) | Flow (95% interval) | Fidelity with skill / unaided |
| --- | ---: | ---: | ---: |
| [Earlier drafts](benchmark/v1.5.2-drafts-sources.csv) | 82.6 (75.5–89.4) | 66.2 (57.6–74.5) | 4.93 / 4.34 |
| [Published prose](benchmark/v1.5.2-articles-sources.csv) | 86.3 (79.6–92.1) | 71.5 (63.0–79.6) | 4.85 / 4.19 |

| Papers won / tied / lost | Overall | Flow |
| --- | ---: | ---: |
| [Earlier drafts](benchmark/v1.5.2-drafts-decisions.csv) | 57 / 3 / 12 | 44 / 5 / 23 |
| [Published prose](benchmark/v1.5.2-articles-decisions.csv) | 60 / 5 / 7 | 48 / 8 / 16 |

The table below counts warnings in 216 readings per editor in each sample. A fidelity rating of 3 or below marks a material concern about meaning. The other three columns show problems identified by readers judging flow. Different readers can flag the same paper.

| Sample | Editor | Meaning | Interruption | Repetition | Missing link |
| --- | --- | ---: | ---: | ---: | ---: |
| [Earlier drafts](benchmark/v1.5.2-drafts-ratings.csv) | v1.5.2 | 0 | 4 | 2 | 12 |
| [Earlier drafts](benchmark/v1.5.2-drafts-ratings.csv) | Unaided AI | 12 | 11 | 7 | 30 |
| [Published prose](benchmark/v1.5.2-articles-ratings.csv) | v1.5.2 | 4 | 9 | 6 | 6 |
| [Published prose](benchmark/v1.5.2-articles-ratings.csv) | Unaided AI | 27 | 12 | 5 | 28 |

The gap count fell from 30 to 12 on early drafts and from 28 to 6 on published passages. Repetition fell on drafts but rose by one flag on published prose. Four material warnings on the published sample concerned three papers. The edits obscured who had conducted a previous study, strengthened a suggested design into a requirement or softened an author’s judgment. A smooth paragraph still merits a check against the source.

In one early manuscript (E08), a PDF page header cut off the last sentence. Both editors saw the same damaged excerpt. Omitting it gave 82.4 overall and 65.7 for flow.

Each test used 12 fresh groups of six papers per editor. Half the prompts explicitly discouraged first person. The two tests used the same frozen instructions and different papers. Each paper appeared in just one of the five paragraph studies, for 336 papers in total. The earlier manuscripts came from 14 journals, mostly in engineering and Earth science. The published sample included eight fields. It tested two edits of each published passage. Readers did not vote on whether to leave the article unchanged.

For a consistent advantage, each sample had to clear 50 at both lower confidence bounds, score above 50 with each request and in each half on both tasks, and match or exceed unaided fidelity. All sessions used the same AI model family. This cannot establish human preference or guarantee performance on other material. Scores average the three judgments within each paper and give each paper equal weight. The 95% intervals resample papers within passage length and prompt in 20,000 draws. The linked tables give sources, paper decisions and rankings with each reader’s letter assignments. They omit manuscript text and reviewer comments.

### A second reading with the order reversed

A separate check gave the same edits to fresh flow readers with the labels reversed. Each edit then appeared first three times and second three times per paper. Across both sets of readings, the skill scored **66.0** on [early drafts](benchmark/v1.5.2-drafts-swapped.csv) and **73.7** on [published passages](benchmark/v1.5.2-articles-swapped.csv). Readers preferred the skill more often when they saw it second. The difference was 17.1 points on drafts and 10.4 on published passages. For early drafts the interval for the skill in first position alone included 50. This check used the same papers and leaves the primary results unchanged.

### How one paragraph motivates the next

In this constructed exercise, the researchers needed an independent test of a displacement model. The first paragraph explains why fitting the model to the test measurements would defeat that purpose. The second gives the solution.

> The numerical model predicts peak displacement, which is sensitive to mount stiffness. The stiffness of each mount was initially unknown. Fitting these values to the displacement data would have made the predictions depend on the measurements used to test the model.
>
> Measuring each mount’s stiffness separately allowed an independent test of the model against displacement measurements from three fixtures. For two of the three fixtures, the predicted peak fell within the corresponding measurement interval.

The example illustrates the intended style. The task supplied the purpose of the independent measurement, and the example contributes no votes to the benchmark.

## Earlier v1.5.1 comparisons on 96 different papers

With v1.5.1, readers preferred the revisions overall in both samples. Both flow intervals included an even split, and readers flagged more missing connections with the skill. The revision fell short of the consistency target.

Two new tests covered **96 papers** from 2014–2019. Each supplied two or three consecutive paragraphs. Three blind AI readers judged overall quality with the source visible. Another three read the edits for flow alone. Each score compares v1.5.1 with unaided AI. A win earns one point, a tie earns half and 50 out of 100 is an even split. Fidelity is scored out of five.

| Sample | Overall (95% interval) | Flow (95% interval) | Fidelity with skill / unaided |
| --- | ---: | ---: | ---: |
| [Earlier drafts](benchmark/v1.5.1-linked-sources.csv) | 77.1 (66.7–86.8) | 52.8 (40.6–65.3) | 4.84 / 4.40 |
| [Published prose](benchmark/v1.5.1-published-sources.csv) | 82.3 (74.0–89.6) | 54.5 (42.7–66.0) | 4.99 / 4.40 |

| Papers won / tied / lost | Overall | Flow |
| --- | ---: | ---: |
| [Earlier drafts](benchmark/v1.5.1-linked-decisions.csv) | 38 / 1 / 9 | 25 / 2 / 21 |
| [Published prose](benchmark/v1.5.1-published-decisions.csv) | 40 / 3 / 5 | 26 / 1 / 21 |

The table below counts warnings in 144 readings per editor in each sample. A fidelity rating of 3 or below marks a material concern about meaning. The other three columns show problems identified by readers judging flow. Different readers can flag the same paper.

| Sample | Editor | Meaning | Interruption | Repetition | Missing link |
| --- | --- | ---: | ---: | ---: | ---: |
| [Earlier drafts](benchmark/v1.5.1-linked-ratings.csv) | v1.5.1 | 5 | 4 | 0 | 18 |
| [Earlier drafts](benchmark/v1.5.1-linked-ratings.csv) | Unaided AI | 5 | 21 | 6 | 11 |
| [Published prose](benchmark/v1.5.1-published-ratings.csv) | v1.5.1 | 0 | 0 | 0 | 22 |
| [Published prose](benchmark/v1.5.1-published-ratings.csv) | Unaided AI | 11 | 13 | 0 | 20 |

In the first sample the skill won both readings on 20 of 48 papers. In the second it won both on 23. Keeping each step of a derivation next to its consequence worked well. In other passages a test appeared without explaining its role in the model, or a reference to a shared principle left the principle itself unstated. The skill also turned an amount of development at risk of flooding into a share of all projected development. The original supplied no denominator.

Each test used 12 fresh groups of four papers per editor. Half the prompts explicitly discouraged first person. The two tests used the same skill and different papers. The earlier manuscripts came from 14 journals, mostly in engineering and Earth science. The published sample included eight fields. It tested two edits of each published passage. Readers did not vote on whether to leave the article unchanged.

All sessions used the same AI model family. This cannot establish human preference or guarantee performance on other material. Scores average the three judgments within each paper and give each paper equal weight. The 95% intervals resample papers within passage length and prompt in 20,000 draws. The linked tables give sources, paper decisions and rankings with each reader’s letter assignments. They omit manuscript text and reviewer comments.

## Earlier v1.5.0 experiment on 96 different papers

**The initial v1.5.0 experiment improved readability but gave up much of v1.4’s protection against changes in meaning.** It missed the predefined consistency target for overall revision quality. Private manuscripts and earlier sentence benchmarks were excluded.

Independent AI sessions edited one earlier passage per paper on the same prompt. Three readers ranked the three anonymous edits with the source in view. Three other readers saw the three edits plus the published passage without the source and judged flow alone. Each comparison below is against unaided AI. One point for a win and half for a tie yields a score of 50 for an even split.

| Editor | Overall score (95% interval) | Flow score (95% interval) | Fidelity / 5 | Material concerns in 288 ratings |
| --- | ---: | ---: | ---: | ---: |
| v1.4.0 | 82.8 (77.1–88.2) | 44.6 (37.7–51.6) | 4.92 | 0 |
| v1.5.0 experiment | 52.3 (44.1–60.2) | 79.9 (73.6–85.9) | 4.25 | 28 |
| Unaided AI | Reference | Reference | 4.24 | 28 |

In 72 passages with linked paragraphs, v1.5.0 scored 82.9 for flow. In the full sample the first-person restriction was explicit for half the prompts. The flow score reached 84.7 in that half and 75.0 in the other half.

| Flags from 288 readings | Detail interrupts the point | Repeated explanation | Missing connection |
| --- | ---: | ---: | ---: |
| v1.4.0 | 10 | 4 | 13 |
| v1.5.0 experiment | 3 | 0 | 13 |
| Unaided AI | 8 | 6 | 20 |

For instance, a comparison between two model predictions is easier to follow if both predictions appear before the next topic. A new transition can also introduce an error. In [H27](https://angeo.copernicus.org/preprints/angeo-2019-55/angeo-2019-55.pdf), an interval used to illustrate ordinary variation became the sampling window for an actual comparison.

The [96 earlier-draft and publication pairs](benchmark/v1.5.0-sources.csv) span 2014–2019 and 22 venues. The selection favors engineering and Earth science. All editors and judges used the same AI model family. The later text is a reading reference because peer review can change the underlying claim. These results do not establish human preference. The 95% intervals use 20,000 bootstrap samples of papers within subject and prompt. A fidelity rating of 3 or below marks a material concern. See the [per-paper decisions](benchmark/v1.5.0-decisions.csv) and [anonymous rankings with their keys](benchmark/v1.5.0-ratings.csv).

## Comparisons with published work

### Initial v1.4 comparison · December 30, 2026

Against unaided AI, v1.4 earned 43 wins, 14 ties and 3 losses across 60 blind judgments, scoring 83.3/100. Against v1.3 it split the points evenly. Judges rated v1.4 higher for fidelity than unaided AI (4.97 versus 4.23 out of 5). Ratings for paragraph flow were close (4.93 versus 5.00).

Three AI reviewers independently ranked four anonymous candidates for each of **20 papers published in 2016–2019**. The three AI editors saw the same earlier passage and a generic revision request. The fourth candidate was the corresponding passage from a peer-reviewed publication or approved version. The initial v1.4 instructions were fixed before the new papers were selected. No original text from a private project entered this test.

| v1.4 compared with | Wins | Ties | Losses | Score / 100 | Papers by majority W / T / L / mixed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Unaided | 43 | 14 | 3 | 83.3 | 14 / 5 / 1 / 0 |
| v1.3 | 6 | 48 | 6 | 50.0 | 2 / 16 / 2 / 0 |
| Published | 60 | 0 | 0 | 100.0 | 20 / 0 / 0 / 0 |

One win earns one point and a tie earns half. Scores give the percentage of the 60 available points. A score of 50 means an even split. The last column counts the 20 papers once each, using at least two of three votes for a win, tie, or loss. One vote each way counts as mixed.

| Editor | Fidelity | Flow | Clarity | Purpose |
| --- | ---: | ---: | ---: | ---: |
| v1.4 | 4.97 | 4.93 | 4.95 | 5.00 |
| v1.3 | 4.95 | 4.98 | 4.90 | 5.00 |
| Unaided | 4.23 | 5.00 | 4.98 | 4.95 |
| Published | 4.00 | 3.22 | 2.87 | 3.72 |

Ratings are out of five. Reviewers prioritized fidelity to the supplied passage, then reasoning and clarity. Purpose was scored only where relevant. Established abbreviations, citation renumbering and first person were neutral. Each version appeared five times in each position per judge. See the [rankings and ratings](benchmark/v1.4.0-publications.csv) and [paper list with both versions](benchmark/v1.4.0-sources.csv).

**Flow without the earlier draft.** Three fresh AI reviewers ranked the same versions for readability and connections alone. They saw no source passage and received new candidate orders. The last two columns of the publication ratings give this separate panel’s candidate positions and ranks.

| v1.4 compared with | Flow wins | Ties | Losses | Score / 100 |
| --- | ---: | ---: | ---: | ---: |
| Unaided | 13 | 7 | 40 | 27.5 |
| v1.3 | 26 | 12 | 22 | 53.3 |
| Published | 58 | 1 | 1 | 97.5 |

For reading flow alone, unaided AI won 40 comparisons and v1.4 won 13, with 7 ties. Reviewers often preferred edits that introduced the question before the method and kept a result close to its comparison. The first v1.4 guide sometimes interrupted a comparison with technical detail or explained the same reason twice.

The sample spans Earth and climate science (6), engineering and physics (3), education and tools (4), language technology (3), and scholarly communication (4). It includes 10 abstracts or abstract excerpts and 10 body passages. Three include linked paragraphs. Sources include [Copernicus discussion manuscripts](https://cp.copernicus.org/articles/14/1/2018/cp-14-1-2018-discussion.html), [F1000Research article versions](https://f1000research.com/articles/3-62/v2), [ACL papers](https://aclanthology.org/P16-1009/) and [Quantum](https://quantum-journal.org/papers/q-2019-02-14-121/).

**Limits.** The first panel preferred v1.4 to the published text in every comparison. The scoring rule rewards adherence to the early draft, including claims authors may have deliberately changed during review. AI judges may also prefer prose similar to their own. A published passage reflects the authors and editorial process. Individual changes cannot be attributed to a reviewer or copyeditor. Some early versions may already have received feedback. Editors and judges used the same AI model family, which may have encountered these public texts before. A small, selected sample of excerpts cannot establish superiority to professional editors or performance on entire papers.

### Refining the paragraph guidance

An experimental revision asked the editor to try a different order and relocate technical detail that interrupted a comparison. It did not improve flow consistently. It won 26 votes against the initial v1.4, tied 7 and lost 27. Unaided AI still read more smoothly in 39 of 60 judgments. The release keeps the initial v1.4 guidance, with one clarification that the voice check applies when voice is in scope.

The follow-up reused the same 20 cases, with a fresh edit under the refined instructions, new anonymous orders and two fresh panels of three AI judges. It replaced v1.3 with the refinement. The other three candidates stayed fixed. The cases informed the refinement, so this is a development check.

| Refinement compared with | Overall W / T / L | Overall score | Flow W / T / L | Flow score |
| --- | ---: | ---: | ---: | ---: |
| Initial v1.4 | 3 / 52 / 5 | 48.3 | 26 / 7 / 27 | 49.2 |
| Unaided | 43 / 15 / 2 | 84.2 | 18 / 3 / 39 | 32.5 |
| Published | 60 / 0 / 0 | 100.0 | 60 / 0 / 0 | 100.0 |

Mean fidelity was 4.98 for the refinement, 5.00 for initial v1.4, 4.23 for unaided AI out of 5. The selection rule required a flow-only preference score above 50 against the initial v1.4, mean fidelity within 0.15 points of the initial guide or higher, and fidelity above unaided AI. See the [follow-up ratings](benchmark/v1.4.0-followup.csv).

## Development tests across four scales

This earlier development test used constructed tasks and research examples, including unreviewed computational physics material. The clearest advantage was on sections and short papers. Across those 12 cases v1.4 received 15 wins, 8 ties and 1 loss against unaided AI. Results on individual paragraphs were mixed.

| Scope | Cases | v1.4 vs unaided W / T / L | Score | v1.4 vs v1.3 W / T / L | Score |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sentences | 6 | 2 / 6 / 4 | 41.7 | 0 / 8 / 4 | 33.3 |
| Paragraphs | 6 | 3 / 5 / 4 | 45.8 | 5 / 5 / 2 | 62.5 |
| Sections | 6 | 6 / 5 / 1 | 70.8 | 7 / 4 / 1 | 75.0 |
| Short papers | 6 | 9 / 3 / 0 | 87.5 | 7 / 5 / 0 | 79.2 |
| **Main comparison** | 24 | 20 / 19 / 9 | 61.5 | 19 / 22 / 7 | 62.5 |
| Separate test with a generic paragraph request | 6 | 7 / 2 / 3 | 66.7 | 2 / 7 / 3 | 45.8 |

Each of two blind AI reviewers ranked three candidates per case. The table counts reviewer votes for v1.4. A win earns one point, a tie earns half and a loss earns zero. The score is the percentage of available points. A score of 50 means an even split. Two reviews of one case still describe a single case.

Across the 24 primary cases, both reviewers preferred v1.4 to unaided AI in 7 cases, tied them in 7, preferred unaided AI in 4, and disagreed in 6. The v1.3 score against unaided AI was 56.3/100 (20 wins, 14 ties, 14 losses).

On the six additional paragraphs, both reviewers preferred v1.4 to unaided AI in 3 cases, tied them in 1, preferred unaided AI in 1, and disagreed in 1. The v1.3 score against unaided AI was 70.8/100 (7 wins, 3 ties, 2 losses).

**How well did the longer texts read?** These are mean ratings out of five for the 18 primary tasks beyond single sentences. Coherence across paragraphs applies to the 12 sections and short papers. The purpose rating applies where a reader needs to understand the role of an action.

| Editor | Fidelity | Clarity and voice | Purpose | Paragraph flow | Coherence |
| --- | ---: | ---: | ---: | ---: | ---: |
| v1.4 | 4.94 | 4.92 | 5.00 | 4.97 | 5.00 |
| v1.3 | 4.86 | 4.97 | 4.64 | 4.81 | 4.96 |
| Unaided | 4.58 | 4.78 | 4.83 | 4.75 | 4.67 |

The second-round editors grouped parallel results more clearly in one section and explained why a follow-up measurement mattered in another. Some meaning still shifted. In one response to a reviewer, the edit widened a claim about a particular difference in resistance into a claim about all differences in heating. The generic paragraph test showed equal mean flow ratings of 4.83 for all three editors.

**Design and limits.** The main set included six tasks at each scale. Three short papers were revisions and three were drafted from notes. A transit study replaced one planned draft before testing. Many requests explicitly asked for logical flow. The six additional paragraphs used only “Please revise this paragraph for a research paper. Return only the revised paragraph.” These results are reported separately.

Each editor worked in two 12-case batches and a separate six-case batch, each in a fresh AI session. Writers received the same requests and sources, with the corresponding instructions for the two assisted conditions. Each reviewer saw the source, request and three anonymous options. All six presentation orders appeared once per group of six in each review. The second reviewer saw the cases in reverse order with rotated labels. Reviewers prioritized fidelity and task constraints, then the scientific argument and natural prose. See the [case ratings and ranks](benchmark/v1.4.0-ratings.csv). The CSV omits manuscript text and reviewer comments. Blank scores are inapplicable.

The [earlier v1.4 pilot](benchmark/v1.4.0-pilot.csv) scored 59.4 against unaided AI and 56.3 against v1.3 on the main set. Pilot feedback led to clearer rules for grouping parallel comparisons and limiting what controls can establish. The second development run used fresh v1.4 edits and blind reviewers, shuffled the candidates again and reused the two baseline drafts for each case. These are two development rounds on the same cases, with no direct vote between pilot and final versions. The sample is small and uses a single AI model family. Results have yet to be tested with independent human reviewers or journal-length papers.

### How a paragraph can carry the reasoning forward

In this invented example, the bend explains the second scan. The cause of the final gap remains unknown.

> A single scan from the cave entrance covered only the first 80 m of the 120 m main passage. At that point, a sharp bend blocked the fixed scanner’s line of sight.
>
> To cover the stretch hidden from the entrance, a second scan was made just beyond the bend. Together, the scans covered 114 m of the passage. Why the final 6 m yielded no return remains unclear.

## Drafting tests

### v1.3.0 · December 2026

**The pilot guide outscored unaided AI on standalone sections. The advantage was smaller on short papers.** Across three blind reviews per case, its preference score was **89.6/100** for eight sections and **54.2/100** for four short papers. The final guide was tested separately against v1.2 and the pilot guide. That follow-up did not include unaided AI. The first v1.4 publication test above compares the final v1.3 guide with unaided AI on a different set of tasks.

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

The skill discourages first person when voice is in scope unless the author specifically asks for it. An author who prefers that voice can say “Use first person plural throughout.” First-person wording in notes alone does not set the style.

A [finishing pass](references/finish.md) checks the reading experience and scientific meaning. The [editorial guide](references/revision-checklist.md) covers whole papers, specialized formats and deep verification. See [file handling](references/files.md) for document defaults. For tracked plain-text targets the default is to edit in place. The skill preserves untracked originals and creates separate Office and PDF outputs. Ask for revised text only to omit the log and verification notes.

## Compatibility

| Agent | Install target | Invocation style |
| --- | --- | --- |
| Codex | `${CODEX_HOME:-$HOME/.codex}/skills/manuscript-writing` | `Use $manuscript-writing ...` |
| Claude Code | `~/.claude/skills/manuscript-writing` or `.claude/skills/manuscript-writing` | `/manuscript-writing ...` |
| Antigravity / Gemini | `~/.gemini/config/skills/manuscript-writing` or `.agents/skills/manuscript-writing` | Automatic on matching tasks or ask to use `manuscript-writing` |
| OpenClaw | `~/.openclaw/skills/manuscript-writing` or `skills/manuscript-writing` | Use when the request matches the skill description |
| Generic AI agent with web or repo access | Send the repo link `https://github.com/YSLAB-ai/manuscript-writing` | Ask it to read `SKILL.md` and follow the linked references for the task |
| Web-based AI chat, such as ChatGPT or Gemini | Send the repo link if the chat can open URLs. Otherwise provide `SKILL.md` and the linked reference files. For a passage, send `references/finish.md` after the first draft | Ask for `revision`, `review`, or `draft` mode (and optional `light`, `standard`, or `deep` depth) |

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

**v1.5.2 · December 30, 2026** puts the reader’s question at the center of the first draft. A separate reading checks the scope and force of the scientific claims, then the connections across paragraphs.

**v1.5.1 · December 30, 2026** protects the meaning of each claim during the initial revision. The finishing pass checks for both lost information and new implications. File handling, drafting and detailed review have separate instructions. See the [changelog](CHANGELOG.md).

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
benchmark/v1.4.0-followup.csv
benchmark/v1.4.0-pilot.csv
benchmark/v1.4.0-publications.csv
benchmark/v1.4.0-ratings.csv
benchmark/v1.4.0-sources.csv
benchmark/v1.5.0-decisions.csv
benchmark/v1.5.0-ratings.csv
benchmark/v1.5.0-sources.csv
benchmark/v1.5.1-linked-decisions.csv
benchmark/v1.5.1-linked-ratings.csv
benchmark/v1.5.1-linked-sources.csv
benchmark/v1.5.1-published-decisions.csv
benchmark/v1.5.1-published-ratings.csv
benchmark/v1.5.1-published-sources.csv
benchmark/v1.5.2-articles-decisions.csv
benchmark/v1.5.2-articles-ratings.csv
benchmark/v1.5.2-articles-sources.csv
benchmark/v1.5.2-articles-swapped.csv
benchmark/v1.5.2-drafts-decisions.csv
benchmark/v1.5.2-drafts-ratings.csv
benchmark/v1.5.2-drafts-sources.csv
benchmark/v1.5.2-drafts-swapped.csv
benchmark/version-comparison.csv
references/drafting.md
references/files.md
references/finish.md
references/revision-checklist.md
scripts/quick_validate.py
```

## Contributing

Checklist improvements, clearer examples, and install fixes are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Contributors

See [CONTRIBUTORS.md](CONTRIBUTORS.md). Current contributors are derived from git history.

## License

MIT. See [LICENSE](LICENSE).
