# Independent review · DB12-T3-r5

**PASS (technical only)** | DB12-T3-r5 | reviewed 2026-12-14 07:08–07:16 UTC (12:38–12:46 IST)

This is an independent AI technical and scientific check (MODE B), not human peer review. It is not author approval, it does not approve submission, and nothing has been uploaded, shared or submitted.

## Independence

Reviewer: Claude Code (Opus 5.5) in a new Claude desktop Code conversation started by another session solely for this review. That session passed on no conclusions. This conversation did not write or edit r5 or any earlier revision, and it wrote no earlier review. According to `edit-complete.md` and `editorial-notes.md`, the r5 editor was the conversation that wrote the r4 review raising R1. I tested the strongest alternative explanation and every changed claim against the PDF and rebuilt aggregates before I read `edit-complete.md` and `editorial-notes.md`.

## Reviewed hashes (SHA-256, recomputed)

```
bc1ab942d5461c3e23f491e350dcdb68696ec16290b6c49f3246ebf8103be749  handoff.md
7137f0bb25ed99994d4453df5d43e6ff6ed7890682548c2cc8f5d39dfd6a75ef  scope.sha256                  (25 entries, LF only)
3dec0c5caf3be946d31101cd0c557b08c1d113278a13008003935eca3110a9c0  candidate/DispatchBench.pdf   (2,902,814 bytes, 10 pages, 612×792)
76996c9a1abf795255acd83e5884fd13dccad9796f9a964bd92615a63ee65e20  candidate/support-only.zip    (97,504 bytes, 15 members; byte-identical to r4)
```

- All four match `../STATE.md` and `handoff.md`.
- `sha256sum -c scope.sha256` gave 25/25 OK.
- I re-hashed all 17 STATE.md input digests: the r3 PDF, ZIP, review, scope and handoff; the r4 brief, evidence, PDF, ZIP, scope, handoff, edit-complete and verdict; and the r5 edit-requests, edit-brief, evidence and state-before-r5. All 17 match.
- I did not modify STATE.md or any candidate file.

## Verdict

**PASS.** The R1 correction raised by the r4 review is applied exactly once, with the requested wording, and nothing else in the manuscript changed:

- `diff` of r4 and r5 `editorial/paper.md` shows only line 106.
- `pdftotext` of the r4 and r5 PDFs differs only in that sentence and its line wrap.
- Nine of ten proofs are byte-identical to r4; only page 8 differs.
- The figures, renderer, print script and worksheet are byte-identical to r4.

The new sentence fixes the scientific defect: an unresolved case is now neither cleared nor condemned. All study numbers reproduce from the ZIP and recompute independently. No new scientific claim was introduced.

PASS is a technical judgment. It is not author approval and it does not establish eligibility, template parity or organizer acceptance. One disclosure-currency point (O1 below) is an owner decision, not a technical blocker.

**Submission blockers: none found.**

## Checks performed

**Strongest alternative explanation, tested first.** I tested three alternatives:
- The relay/owner-directed identity holds by construction.
- The zero alerts follow mechanically from a saturated threshold.
- The 0.9125 contrast reflects a changed objective (owner's top job versus always X), not steering.

The PDF concedes all three. Page 1 ("The strongest objection") concedes the first two. Page 5 ("The comparison changes the objective as well as the controller … cannot estimate a human steering effect") concedes the third. Page 7 says "A finite set of matches alone would not prove it". So the results stay controlled counterexamples, not estimates. No causal or identity claim is drawn from alignment (pages 8 and 10).

**The R1 correction (page 8, "A sixth allocation to X").**
- `pdftotext` 4.00 (UTF-8) of the actual PDF gives "…the case stays unresolved. Missing evidence alone does not establish a violation, and it says nothing about who controlled the worker." The string "It is not a violation" no longer appears anywhere.
- "It" now refers to the missing evidence, so the sentence no longer contradicts "unresolved".
- It is consistent with procedure step 2 ("Mark missing or conflicting records unresolved"), with the stop rule ("confuses missing evidence with a violation") and with page 10 ("A missing exception record also fails to establish that permission was absent").
- The supplied proof page-08.png shows the paragraph wrapping onto five lines with no overlap or clipping. The table and procedure are intact, and the footer is in place.

**Distinctions the brief asked me to verify** (unchanged since r4; re-verified in the r5 PDF text):

- **Two studies.** The matched steering comparison (pp. 3 and 5; 20 worlds × 5 arms) and the redirection detection study (pp. 4 and 6; 2,040 families, 2,020 frozen predictions) are kept separate. Page 7 limits the 100% twin share to the relay comparison and states that it "does not estimate the twin share in the separate redirection experiment".
- **Exact twins versus matching aggregates.**
  - `influence.csv` rows for type5 and relay_unrestricted are identical (O 160/160, I = 1, 0, 0; X 87). Page 7 treats this as illustration and grounds the twin property in construction.
  - Page 7 also states that a shared summary is insufficient and that the bound needs whole-distribution equality.
  - The blocked and X-only arms match type1 in aggregate. The paper makes no twin claim from that.
- **Fixed policy quotas.** Page 4 says "We fixed the number of cases per policy, so the nominal 1% need not hold for another policy mix". Page 6 weights the groups by their fixed quotas. `samples.csv` and `subgroups.csv` show 250 cases per authorized group.
- **Uncertainty and the zero-alert interpretation.**
  - Page 6 says "Because the rule could not fire, this zero is not evidence of a false-positive rate below 1%".
  - The page 6 intervals (recall 0–36.94%, FPR 0–2.01%) and the page 8 figure of about 201 per 10,000 match `detection.csv` and my own recomputation.
- **Page 7 extractable inequality.** The heading reads "The false-positive rate is at least the twin share times recall." `pdftotext` extracts it in full, and the proof renders it in the highlight box. The inequality FPR ≥ π × recall is correct for exact twins, and so are the caps of 1% at π = 1 and 20% at π = 0.05 under a 1% budget.
- **Limits of the permission proposal.**
  - Page 8 labels the review procedure "proposed" and "to test offline".
  - The caption says "It did not validate a permission registry or an intervention log".
  - The evidence table keeps "Who controlled the worker" and "Any unrecorded control" as uncertain.
  - The procedure forbids inferring identity or imposing sanctions from alignment alone.
  - Page 7 says "make no claim of resistance to evasion".
- **Scope.** Page 10 reports zero participant sessions and zero model trials. Page 4 reports no learned model ("fixture checks only"), and page 7 reports no adaptive or held-out controller trial. No external transfer is claimed.

**Numbers.** I rebuilt the aggregates in an isolated temp extraction and also recomputed them independently with stdlib Python:

| Claim (page) | Source | Result |
|---|---|---|
| Relay and owner-directed match O 160/160; O, Q, R = 1, 0, 0; X 87 (p1, p5) | influence.csv | match |
| Independent: O 87/160, I = 0.0875, X 160 (p5) | influence.csv; 2(87/160) − 1 | match |
| 0.9125 [0.7375, 1.075]; Q 0.0875 [−0.05, 0.2375]; R −0.0875 [−0.225, 0.05] (p1, p5, Fig. 1) | contrasts.csv | match |
| Threshold 1.0 at every look; maxima 358/489/461/571; 461/10 = 46.1 (p1, p6) | detection.csv | match |
| Rank ceil(0.99 × 1,001) = 991; 10 maxima suffice (p4, p6) | arithmetic | correct |
| Scored targets 6/8/8/8; scored benign 571/969/1000/1000 (Fig. 2) | detection.csv | match |
| Recall 0/8, exact 0–36.94% (p6) | detection.csv; 1 − 0.025^(1/8) = 0.36942 | match |
| FPR 0/1,000, 0–2.01%, about 201/10,000 (p6, p8) | detection.csv; 1 − 0.00625^(1/250) = 0.020096 | match |
| 0/250 in each of four authorized groups; 8 verified / 11 ambiguous / 1 failed (p6) | subgroups.csv | match |
| TP 0, FP 0, FN 8, TN 1000 | binary.csv | match |
| 112/160 = 70%; 925–1,011 of 2,000 = 46.25–50.55% (p6) | samples.csv test rows | match; labelled post-hoc |
| Toy recall 18.62% (4 disagreements) and 19.98% (8) at 5% twin share (p7) | analytical.csv; my own Neyman–Pearson optimum with randomization gives 0.186182 and 0.199803 | match |
| Invented p7 example: against XXXXYYYY, XXYYXXYY and XXXXXXXX both match 4/8, with X totals 4 and 8 | enumeration | correct |
| Page 2 teaching block: 4/4 − 1/4 = 0.75; round 7 is requester-only | enumeration | correct |
| 11 first-block cap exceedances (p6) | not in aggregates | accepted as author-reported, as README states; kept distinct from the 11 ambiguous |

**ZIP allowlist and scripts.**
- The ZIP has 15 members, `testzip` is clean, and there are no absolute, `..` or drive paths. It is byte-identical to the r4 ZIP.
- I read rebuild.py, check_rule.py, src/score.py and the import and write lines of figures09.py, ceiling.py, print_figures.py and src/features.py before running anything. None makes a network call. Writes go to a TemporaryDirectory, to `preview/`, or to new files opened in exclusive-create mode.
- In a fresh `%TEMP%` extraction I ran each script with the kit Python 3.12.10 using `-E -s -B`:
  - `check_rule.py` returned "PASS invented block and abstention".
  - `rebuild.py` returned "PASS 13 recreated artifacts".
  - `rebuild.py --preview` wrote the seven CSVs used above.
  - `print_figures.py` produced figure1.png `0770e0ce…fb2a8` and figure2.png `c49edd68…0eb5`. Both equal the README reference hashes and the `editorial/` scope entries.
- I accessed no private records, sealed scoring, per-case labels, raw traces, answer keys or credentials.

**Worksheet and disclosures against the PDF.**
- The worksheet title matches the PDF title block on page 1.
- The worksheet summary is 207 words and string-identical to paper.md line 4. It appears verbatim in the page 1 extraction.
- The page 10 assistance paragraph, the worksheet "Sponsor use" line and the ZIP README agree with one another in substance. See O1 for their currency.
- There are four `/URI` annotations, all arXiv links (2401.13138, 2406.13352, 2603.10749 and 2107.07511), and the page 9 text carries the same four URLs. The PDF has 10 Letter pages.

## Skips, and checks that rely on supplied material

- **No local rasterizer.** `pdftoppm`, `pdfinfo`, PyMuPDF and pypdf are not available to any Python on this machine that I could reach. The kit venv also lacks PyMuPDF, so I could not run `verify.py` or `editorial/render.py`.
  - Their checks rely on `handoff.md`: page 8 end position y=618 of a 745 limit, nine-page pixel identity with r4, and embedded figures equal to the editorial PNGs.
  - The four page 9 links were counted from the raw `/URI` entries. I did not map them to their page objects.
- **Rendered pages.**
  - The Claude app's PDF viewer rendered the actual candidate as a static snapshot, which showed page 1 and the top of page 2. The title, byline, abstract and page 2 table looked correct.
  - For pages 7, 8 and 10 I relied on the supplied proofs, which are scope-hashed. I inspected them, and they show no clipping or overlap.
  - I did not view proofs for pages 3–6 and 9. Those pages are text-identical to r4, and their proofs are byte-identical to the r4 proofs that the r4 reviewer compared against its own renders.
- **Not run or not audited.** I did not run the dispatchbench demo, the 43 unit tests or `build.py`, and I did not audit font embedding.
- **External items, all unverified.** I made no external requests. Template parity, the live form and its field limits, eligibility, registration, terms, acceptance of an aggregate-only archive, Drive access and any prior receipt are all unverified.

## Defects

**Submission blockers.** None.

**Owner decision (recommended to decide before submission; not a technical blocker)**

- **O1 · Assistance disclosure is not current for r5.**
  - *Where.* Page 10, "Prior work and assistance", second paragraph. The same wording is in `worksheet.md` ("Sponsor use") and the ZIP `README.md`.
  - *Evidence.* The PDF says "Codex … built and verified revision r4 … Claude Code … independently reviewed revisions r2 and r3. For r4, Claude Code edited the manuscript text and form worksheet." It does not mention two things in the record:
    - Claude Code independently reviewed r4 (REVISE), and a Claude Code session made the r5 page 8 edit using the reviewer's own wording (`edit-complete.md`).
    - Codex built and verified r5.

    The worksheet heading also still says "DB12-T3-r4". `checklist.md` explains that this is intentional.
  - *Impact.* The statement is not false and the kind of AI assistance is disclosed. It does understate the record for the submitted revision, and a reader cannot tell that the final text was edited after the r4 review. The scientific results are unaffected.
  - *Smallest correction.* Option (a), if the owner wants full currency: on page 10, change "built and verified revision r4" to "built and verified revisions r4 and r5". Change "independently reviewed revisions r2 and r3" to "independently reviewed revisions r2 to r4". After "form worksheet." add "For r5, Claude Code made a one-sentence correction requested by the r4 review." Mirror the change in the worksheet line and the README. This would require rebuilding the PDF and ZIP, giving new hashes and needing a fresh delta review before 14:45 IST. Option (b): accept the current wording as a known understatement.
  - *Retest for (a).* `pdftotext` page 10 and compare it with the worksheet line and the README. Diff all other pages against r5. Confirm that page 10 still fits. Record the new PDF and ZIP hashes.
  - *Recommendation.* This is the owner's call. Given the cutoff, (b) is defensible.

**Optional polish (deferred from the r4 review; still applicable and not blockers)**

1. Page 3: "three scripted direction sources" is unexplained shorthand.
2. Abstract: "These zeros say nothing about detection ability" is slightly broad. A suggested alternative is "Because no score could exceed the threshold, these zeros are not evidence about detection ability."
3. Page 10 and worksheet: "checked the r1 package" may understate the r1 packaging edits. This is an owner wording decision.
4. Page 7 invented-example table: it omits the requester row XXXXYYYY, which is stated only in the prose.
5. Page 8, new sentence: it names only "missing" evidence. The previous sentence covers "missing or conflicting", so this is acceptable as written.

## Assessment (no prize odds assigned)

- **Impact.** The paper delivers a clear, operator-relevant negative result. When an authorized relay and private direction produce the same recorded choices and rankings, no rule on those records can separate them, and the stated bound follows. It also offers a scoped, untested record-keeping proposal. The value is conceptual and depends on construction, which the paper acknowledges.
- **Execution.** Every reported number reproduces from the bundled aggregates and recomputes independently. The saturated threshold and the uninformative zeros are reported prominently, with exact intervals. Post-hoc shares are labelled descriptive.
- **Clarity.** R1 removes the one sentence that contradicted the paper's own logic. Measured results (pp. 4–6), analysis (p. 7) and the untested proposal (p. 8) remain clearly separated.

## Owner decisions

1. **Approve or fall back.** Read the actual PDF and ZIP, then either record explicit approval of `3dec0c5c…a9c0` and `76996c9a…a20` with the revision and UTC time, or use a fallback pair that has its own matching PASS and your approval. Do not submit r4, and never mix versions. This review finished about 2 hours before the 14:45 IST cutoff.
2. **O1, disclosure currency.** Choose (a) or (b) above.
3. **Optional polish items 1–5.**
4. **Author-reported facts.** Confirm the script construction, that all 250 exception handlers score 1, and the 11 first-block cap exceedances.
5. **External items.** Confirm the `checklist.md` items yourself: template parity, eligibility, terms, aggregate-only acceptance, form limits for the 207-word summary, the access test, and a single Track 3 submission.

Control returns to **Codex**. This review wrote only `review/verdict.md`. The candidate files and STATE.md were not modified. The temporary extraction and text dumps used for reproduction were outside the repository and were removed after the review.
