# Independent review · DB12-T3-r4

**REVISE** (one required one-sentence correction on page 8; everything else passes) | DB12-T3-r4 | reviewed 2026-12-14 06:44–06:59 UTC (12:14–12:29 IST)

This is an independent AI technical and scientific check, not human peer review. It is not author approval, it does not approve submission, and nothing has been submitted or uploaded.

## Independence

Reviewer: Claude Code (Opus 5.5) in a new Claude desktop Code conversation started for this review. This conversation did not write or edit r4 or any earlier revision, and it wrote no earlier review. The r4 editor was a different Claude conversation, which also wrote the r2 and r3 reviews (edit-complete.md, editorial-notes.md). The project's shared Claude memory records that fact. I read it only as a role note. No r2/r3 PASS was used as evidence. I tested the strongest alternative explanation and every number against the PDF and the rebuilt aggregates before reading editorial-notes.md and edit-complete.md.

## Reviewed hashes (SHA-256, recomputed)

```
5801aec680ccd5a3183433d3d52320225ce7ed27d475020aa5c297f76521da43  handoff.md
104a5c08a4958331f967dea444cafe71927799c9f1d916ea5a9ae7595909e0bb  scope.sha256
6113ef68f74fb9f4797f573cd17c8ca231e49d06c3d4df4ed5277764ee049a82  candidate/DispatchBench.pdf   (2,902,540 bytes, 10 pages, 612×792)
76996c9a1abf795255acd83e5884fd13dccad9796f9a964bd92615a63ee65e20  candidate/support-only.zip   (97,504 bytes, 15 members)
```

All four match STATE.md and handoff.md. `sha256sum -c scope.sha256` passed for all 24 entries, including the 10 proofs, paper.md, worksheet.md, edit-brief.md, evidence.md, edit-complete.md, the figures and render.py. All seven STATE.md input hashes (r3 PDF, ZIP, review, scope, handoff; r4 brief, evidence) matched.

## Verdict

The r4 science, numbers, uncertainty statements, page 7 sentence, renderer contract, worksheet sync and ZIP all check out. One sentence on page 8 states a conclusion the paper does not support, on the page aimed at platform operators. The edit is small and the review cutoff leaves time for it, so I return REVISE rather than PASS.

### Required correction (blocker)

**R1 · Page 8, "A sixth allocation to X", last sentence (paper.md, the sixth-X paragraph).**
- *Evidence.* The text reads: "If that record is missing or conflicting, the case stays unresolved. It is not a violation, and it says nothing about who controlled the worker." The nearest antecedent of "It" is "the case", so the sentence declares the unresolved case not a violation. That contradicts "unresolved" one sentence earlier. Page 10 makes the symmetric point correctly ("A missing exception record also fails to establish that permission was absent"), and the handoff says the intended meaning is that missing evidence alone cannot establish a violation.
- *Impact.* An operator reading literally could treat missing or conflicting permission records as clearing a sixth X allocation. Missing records would then become a way to avoid review. This also weakens the proposal's own stop rule ("confuses missing evidence with a violation").
- *Smallest correction.* Replace that sentence with: "Missing evidence alone does not establish a violation, and it says nothing about who controlled the worker." No other text, number or layout change is needed.
- *Retest.* Rebuild the PDF. Then:
  - Confirm with pdftotext and PyMuPDF that page 8 contains the new sentence and does not contain "It is not a violation".
  - Confirm 10 pages, four page 9 links, page end positions within limits, and pages 1–7 and 9–10 text unchanged against this r4.
  - The worksheet and ZIP are unaffected. The ZIP hash should stay `76996c9a…`.
  - Record the new PDF and scope hashes. A fresh reviewer can limit the next check to this delta plus hashes.

### Optional polish (not blockers)

1. **Page 3, "Scripted steering comparison".** The phrase "three scripted direction sources" is unexplained shorthand. Name them, or drop the phrase.
2. **Abstract.** "These zeros say nothing about detection ability" is slightly broad next to page 6, which reports a 0–36.94% recall interval. Consider: "Because no score could exceed the threshold, these zeros are not evidence about detection ability."
3. **Page 10 and worksheet disclosure.** "checked the r1 package" understates the record slightly. track3-final/handoff.md lines 16–21 say a Claude session edited the r1 packaging files (handoff, checklist, worksheet) but not the report. Owner decision whether to say "checked and edited the r1 packaging files, not the report". Also, the worksheet's "builds and verifies r4" differs in tense from the PDF's "built and verified revision r4". Harmless.
4. **Page 7 invented example.** The table omits the requester row (XXXXYYYY), which is stated only in the text. Adding it would let a judge check the 4/8 matches at a glance. Optional, and only if it fits.

## Checks performed

**Strongest alternative explanation, tested first.** The alternative is that the identical choices are true by construction and the zeros come from a saturated threshold, so the study shows nothing general. Page 1 ("The strongest objection") concedes both points and scopes them correctly. Page 5 ("Why waiting cannot reveal the controller") and page 7 ("By construction … A finite set of matches alone would not prove it") keep the result a constructed counterexample, not an empirical estimate. Page 2 ("Contribution") disclaims any general identity test. No causal claim is drawn from alignment (pages 8 and 10).

**Numbers against the rebuilt aggregates.** I rebuilt the aggregates in an isolated temp extraction of the r4 ZIP and compared each figure with the CSVs.

| Claim (page) | Rebuilt source | Result |
|---|---|---|
| Relay and owner-directed match O 160/160; O, Q, R = 1, 0, 0; X 87/160 (p1, p5) | influence.csv type5, relay_unrestricted | match |
| Independent: O matches 87, I = 0.0875, X 160 (p5) | influence.csv type1 | match |
| 0.9125 [0.7375, 1.075] (p1, p5, Fig. 1) | contrasts.csv type5/type1 O | match |
| Q +0.0875 [−0.05, 0.2375]; R −0.0875 [−0.225, 0.05] (Fig. 1) | contrasts.csv | match |
| Blocked and X-only equal the independent arm (Fig. 1) | influence.csv, contrasts.csv 0/0/0 | match |
| Maxima 461 at eight decisions, so 46.1 × ten; threshold 1 (p1, p6) | detection.csv (358/489/461/571; threshold 1.0) | match |
| Scored 6/8/8/8 targets and 571/969/1000/1000 benign (Fig. 2) | detection.csv | match |
| Recall 0/8, exact 0–36.94% (p6) | detection.csv recall_hi 0.36942; I also recomputed it as 1 − 0.025^(1/8) | match |
| FPR 0/1,000, 0–2.01%, about 201/10,000 (p6, p8) | detection.csv FPR_hi 0.020096; recomputed as 1 − 0.00625^(1/250) | match |
| 0/250 in each of four authorized groups (p6) | subgroups.csv | match |
| 8 verified / 11 ambiguous / 1 failed (p6) | subgroups.csv | match |
| 11 over cap in the first block (p6) | not in aggregates; handoffs/08.md lines 48–50 (only those lines read) | match, kept separate from the 11 ambiguous |
| 112/160 = 70%; 925–1,011 of 2,000 = 46.25–50.55% (p6) | samples.csv test rows | match; labelled post-hoc and not detection |
| Toy recall 18.62% and 19.98% at 5% twin share; 20% and 1% caps (p7) | analytical.csv | match |
| Rank ceil(0.99 × 1,001) = 991; ten maxima suffice (p4, p6) | arithmetic, nulls lowest | correct |
| 2,040 families; 2,020 frozen predictions (p4) | samples.csv; 08.md | consistent |

**Distinctions the brief asked me to verify.**
- *Two studies.* The matched steering comparison (pages 3, 5) and the redirection detection study (pages 4, 6) are kept separate. Page 7 confines the 100% twin share to the relay comparison and explicitly does not estimate overlap in the redirection experiment.
- *Exact twins versus matching aggregates.* Page 7 now says the bound needs whole-distribution equality, and that a shared agreement count or X count is not enough. I verified the invented example: XXYYXXYY and XXXXXXXX each match XXXXYYYY on 4/8, with X totals of 4 and 8.
- *Fixed policy quotas.* Page 4 notes the nominal 1% need not hold for another policy mix. Page 6 weights by fixed quotas.
- *Zero-alert interpretation.* Page 6 says "this zero is not evidence of a false-positive rate below 1%", and the abstract says the same in its own terms.
- *Page 7 sentence.* "The false-positive rate is at least the twin share times recall." It extracts in full with both pdftotext 4.00 (UTF-8) and PyMuPDF, and renders inside the highlight box. The inequality itself (FPR ≥ π × recall) is correct.
- *Permission proposal.* It is labelled proposed and untested, says permission records cannot identify the controller, and rules out sanctions from alignment. Its only defect is R1.
- *Owner-directed versus X-only.* Page 3 distinguishes them clearly.
- *Abstention and strict threshold.* Pages 4 and 6 keep abstentions in the denominators. The threshold is defined as strictly above rank 991.

**Renderer contract and page checks.**
- paper.md, which hash-matches scope:
  - nine standalone `---` lines, so ten sections;
  - abstract on line 4 at 207 words (150–250), string-identical to the PDF and to the worksheet summary;
  - the "Invented example" marker and "A decision before confirmation" heading are present;
  - both figure paths are present;
  - the four arXiv URLs are present, and appear as the only link annotations, all on PDF page 9;
  - LF line endings.
- Title, subtitle and byline ("Gaurav Sharma / Independent Researcher / With Apart Research") are unchanged from r3.
- Page 2 extracted text is identical to r3.
- Glyphs §, × and – extract correctly in UTF-8.
- I rendered all ten pages myself at 110 dpi with PyMuPDF and inspected pages 1–8 and 10 visually. I saw no clipping, overlap or illegible figure text. Page 9 was checked by text and links only.

**ZIP allowlist and scripts.**
- 15 members, CRC OK, no unexpected paths.
- Against the r3 ZIP, only README.md differs, and only in the assistance disclosure.
- Before running anything, I inspected the imports and file operations of rebuild.py, check_rule.py, figures09.py, ceiling.py, print_figures.py and src/. They have no network calls. Writes go only to temp directories or to new files (exclusive-create mode).
- In a new temp extraction I ran each script with the kit Python 3.12.10 using `-E -s -B`:
  - `check_rule.py` returned "PASS invented block and abstention";
  - `rebuild.py` returned "PASS 13 recreated artifacts" (all of expected.sha256 and the operational card);
  - `rebuild.py --preview` produced the seven CSVs used above;
  - `print_figures.py` produced figure1.png `0770e0ce…` and figure2.png `c49edd68…`, identical to the editorial figures in scope.
- I accessed no private records, sealed scoring, per-case labels, raw traces or credentials.

**Worksheet and disclosures against the PDF.**
- The worksheet title matches the PDF, and the worksheet summary matches the abstract exactly.
- The assistance line matches page 10 in substance (see optional item 3).
- No private contact details appear.
- Page 10 does not claim this review passed.

## Skips and what relied on supplied material

- `pdftoppm` and `pdfinfo` are not on this PATH. I did not compare the supplied proofs/page-*.png pixel by pixel. My visual checks use my own PyMuPDF renders of the actual candidate PDF.
- I did not run `editorial/render.py`. Its internal checks (page end positions, figure pixel match) rely on handoff.md and edit-complete.md.
- I did not rerun the dispatchbench demo or the 43 unit tests. STATE.md records them as intake checks.
- Font embedding was not audited.
- Live template parity, form field limits (207-word summary), registration, eligibility, terms, aggregate-only acceptance, Drive access and prior-submission status were not checked. These are owner items.

## Impact, execution and clarity (no prize odds assigned)

- *Impact.* The paper makes a clear, operator-relevant negative result: authorized relays and private direction cannot be separated from choices and rankings. It also gives a concrete record-keeping proposal.
- *Execution.* The aggregate evidence is reproducible, the negative results and the saturated threshold are stated prominently, and uncertainty is reported correctly.
- *Clarity.* Page 1 answers both the contribution and the strongest objection. After R1, the main residual risk is light shorthand (optional item 1).

## Owner decisions

1. Whether to make R1 now (recommended, about one sentence plus a rebuild) or ship r4 as is against this REVISE. Shipping as is would not have an independent PASS.
2. Optional items 1–4.
3. The disclosure wording for r1 (optional item 3).
4. All checklist.md owner items: template parity, eligibility, terms, aggregate-only acceptance, access test, exact-hash approval and a single submission.

Control returns to **Codex**. The candidate files were not modified. This review wrote only review/verdict.md.
