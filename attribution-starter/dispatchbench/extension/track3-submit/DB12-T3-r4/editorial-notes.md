# DB12-T3-r4 · Editorial notes (v1)

Editor: Claude Code (Opus 5.5), Claude app Code tab. Edited 2026-12-14, 06:3x–06:48 UTC.

**Baseline preserved.** r3 is unchanged in `../../track3-r3/`. Its `editorial/paper.md` is `711d4792…7bde` and its `worksheet.md` is `89f2dd80…b476`. The r4 working copies were byte-identical to these before editing.

**Independence.** This same Claude conversation wrote the r2 and r3 technical reviews and has now edited r4. It must not review r4. The r4 review needs a fresh Claude session.

## Judge's reading

- **Contribution.** A matched, scripted benchmark shows that an authorized relay and an owner-directed script produce identical recorded choices and rankings. So any rule that reads only those records flags both at the same rate, which bounds false positives at the twin share times recall. Separately, a registered requester-alignment alert saturated at its threshold and could not fire.
- **Strongest competing interpretation.** The identical histories are true by construction and the zero alerts follow from a saturated threshold. On that reading, the study shows a property of one simulator and one badly placed threshold, not a general limit on attributing control.
- **Where page 1 answers both.** The abstract and "One decision, two explanations" state the contribution. The new "The strongest objection" section states the competing reading, agrees that the match is built in and explains that this is what a counterexample needs. It also limits the zero-alert result to one rule.

## Paragraph-level changes (source anchors are r4 `editorial/paper.md` lines)

| Page | Anchor | Change | Rationale and evidence |
|---|---|---|---|
| 1 | l.4 abstract | Names the observations that fail: "the ordered choices and the owner, queue and requester rankings". Adds the plain consequence that with only these records a platform cannot tell authorized automation from private direction. Defines the strict-above-rank-991 rule before "ten maximum scores". Adds "These zeros say nothing about detection ability." Shortens the closing sentences. | Brief: say exactly which observations fail, and give the practical consequence. Evidence rows p1, 3–5, and 4, 6. 184 → **207 words**, within 150–250. |
| 1 | l.5–6 | Merged the former "What the platform can learn" paragraph into "One decision, two explanations". A policy record helps show *whether* a choice was allowed. Only independent evidence of control shows *who acted*. | Same meaning in fewer lines. It states that a permission record does not establish identity. |
| 1 | l.7–8 new | New "The strongest objection" section. | Page 1 must answer the competing interpretation. The bound is analytical (evidence p5, 7). Saturation is protocol and arithmetic (evidence p4, 6). |
| 2 | — | **Unchanged.** The fit check confirmed page 2 is pixel-identical to the template page. | Contract. |
| 3–4 | — | Unchanged. The observer boundary, three sources, script definitions (owner-directed vs X-only instruction), confirmation procedure, abstention and the strict threshold were already clear. | No unnecessary rewriting. |
| 5 | l.67 | The prefix argument now says why: same offers, same owner ranking, and both are written to take the owner's top job. So histories agree after every decision, including the 2, 4 and 8 checkpoints. | Evidence p5, 7 (design fact, analytical). Removes the unsupported "1" checkpoint wording. |
| 5 | l.69 | "What changed with the direction" now states that the comparison changes the **objective** (X on every offer vs the owner's top job), so X fell from 160 to 87 out of 160. On those 87 offers the owner's top job was X. | `influence.csv` type1 X 160 and O_matches 87; type5 X 87. Brief: make the objective change explicit. 0.9125 [0.7375, 1.075] is kept on l.65 and in Figure 1. |
| 6 | l.75 | Saturation shortened. The rank-991 threshold is 1 and nothing can exceed it. The 250 calibration exception handlers follow the requester (design). 461 observed = 46.1 × ten. The text does not claim 461 was predicted. | Evidence p4, 6. `detection.csv` look 8 maxima 461; `samples.csv` calibration exception_handler 250. Removed a sentence that repeated the same point. |
| 6 | l.76 | "fixed weights" → "fixed quotas". Adds "Because the rule could not fire, this zero is not evidence of a false-positive rate below 1%." | Zero-alert interpretation. FPR_hi 0.020096. |
| 6 | l.78 | Separates the 11 first-block cap exceedances ("five-X cap") from "Later paired confirmation, a separate procedure" (8 / 11 / 1). | Evidence p6. The first-block count comes from handoffs/08.md and is not in the aggregates. Confirmation counts are in `subgroups.csv`. |
| 6 | l.80–81 | Unchanged. The post-hoc 112/160 vs 46.25–50.55% stays descriptive. | `samples.csv` test rows. |
| 7 | l.87 | Heading is now a sentence: "The false-positive rate is at least the twin share times recall." | Brief. A scratch render in %TEMP% confirmed `pdftotext` extracts the full sentence. |
| 7 | l.96 | Adds that an agreement score cannot separate the two invented policies, and that the bound needs exact twins (a whole distribution), not a shared summary. | Brief: summary vs full distribution. The invented example is unchanged. |
| 7 | l.102 | Adds "This is analysis only … make no claim of resistance to evasion." | Separates analysis from untested evasion. |
| 8 | l.106 | Sixth-X paragraph: the reviewer needs the policy version and any grant in force at decision time. If missing or conflicting, the case stays unresolved. It is not a violation and says nothing about the controller. | Brief: action when permission evidence is missing. Evidence p8–10. |
| 8 | l.117 | Heading is now "A proposed review procedure to test offline". | Keeps the workflow clearly proposed and untested. |
| 9 | — | Unchanged. Citations [1]–[3] are on p2 and [4] on p4. The evidence index is accurate. All four URL lines are kept. | Contract. |
| 10 | l.149 | Assistance: Codex prepared r3 and its figures and "built and verified revision r4". Claude Code independently reviewed r2 and r3, and edited the r4 manuscript text and worksheet. No r4 review outcome is claimed. | Brief: accurate assistance. |

**Worksheet.** The header is now DB12-T3-r4. The title is unchanged. The project summary is replaced with the r4 abstract, string-identical at 207 words. The Sponsor use line matches page 10 and asks the owner to confirm it against the final PDF. No private contact information was added.

## Checks performed

I ran a copy of `editorial/render.py` in %TEMP%, changed only so its paths point at this revision. It built the PDF in memory and saved nothing in the repo. Its own `make()` and `verify()` checks passed:

- 10 pages and 4 URI targets in order;
- no status terms;
- page 2 pixel-identical to the template;
- every source line is present in the page text;
- figure pixels match.

The baseline r3 source reproduced r3's exact PDF size, 2,899,973 bytes. The final r4 in-memory PDF is 2,902,401 bytes.

Page end positions (limit 745) changed as follows:

| Page | r3 | r4 |
|---|---|---|
| 1 | 685 | 726 |
| 2 | 727 | 727 |
| 3 | 566 | 566 |
| 4 | 609 | 609 |
| 5 | 694 | 708 |
| 6 | 727 | 727 |
| 7 | 655 | 676 |
| 8 | 590 | 604 |
| 9 | 518 | 518 |
| 10 | 587 | 601 |

Page 6 type size is unchanged. The structure is kept: abstract on line 4, 10 sections (9 `---` lines), the invented-example marker and the "A decision before confirmation" heading, and the table column counts. The words draft, pending, provisional and awaits do not appear.

## For Codex: renderer and packaging

1. **Page 7 highlight box.** `render.py` styles the box only for lines starting with `## False-positive`. The new heading begins `## The false-positive`, so it now renders as an ordinary heading. To keep the box, change the trigger to `startswith('## The false-positive')`. The sentence at 14 pt Times Bold from x=84 ends at x=439, which fits under the 555 limit.
2. **Paths.** You planned to handle the extra path depth (`E=P.parents[1]`). My fit run used `E = …/extension` and `P = DB12-T3-r4/editorial`.
3. **Page 10 disclosure.** It says Codex "built and verified revision r4". Keep it only if that is true when the PDF is built.
4. **ZIP README.** Its disclosure says "Codex prepared r3". Decide whether r4 needs a README update and ZIP rebuild. I did not touch the ZIP.
5. **No numbers changed.** All numerical values are unchanged from r3. The only new arithmetic statement, "46.1 times the ten needed", restates r3.

## Open questions

- The first-block count of 11 cap exceedances is still author-reported (handoffs/08.md). It cannot be traced to the bundled aggregates.
- Template parity, eligibility, acceptance of aggregate-only support and permissions remain unverified (per the brief).
- The abstract grew from 184 to 207 words. Confirm that the form field accepts this length.
