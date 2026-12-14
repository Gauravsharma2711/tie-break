# Independent review · DB12-T3-r3

**PASS (technical only)** | DB12-T3-r3 | reviewed 2026-12-14 05:25–05:27 UTC (10:55–10:57 IST)

Reviewer: Claude Code (Opus 5.5) in a Claude app Code session. This session did not edit r1, r2 or r3. Page 10 says Codex prepared r3. **Independence note:** this same session wrote the r2 review whose five optional corrections r3 answers. The author may want that weighed. The r2 PASS and the DB13-r2 approval were not used as evidence for r3.

## Packet reviewed (SHA-256)

```
48bfa58113b51a1c06d57c9a14cd0312b50b87e9d90f0055d79e9931fac46387  candidate/DispatchBench.pdf   (2,899,973 bytes, 10 pages, Letter)
1fd802a0e82ed2fc7f22019082103ff22ac11c1b3bbb70c101ee9d4be189aaaf  candidate/support-only.zip   (97,445 bytes, 15 members)
189a8c8ccb29087ea9822a7c3ed65e954b1ae58c4891d062759c0a432221ed75  scope.sha256                 (matches handoff.md)
f317799eed574ebcf4fda2b4497bfbff05e6beab5bf6a453a2617255c4404d23  handoff.md
```

Comparison pair, r2 (`../track3-r2/candidate`): PDF `f401d2f0…66fc4b` and ZIP `ce27c47e…284bc`. Both are unchanged on disk and match `../track3-r2/review.md`.

## Verdict

**PASS.** All five r2 optional corrections are addressed without introducing errors. Every number reproduces from the bundled aggregates. The over-cap and ambiguous counts are kept distinct, and the assistance disclosure is consistent across page 10, the worksheet and the ZIP README. One optional nit remains below. PASS is a technical judgment. It is not author approval, and it does not establish eligibility or template acceptance.

## Checked evidence

1. **Scope.** `sha256sum -c scope.sha256` gives 21/21 OK. The file now uses LF line endings, as the handoff states.
2. **r2→r3 diff.** Diffs of `editorial/paper.md` and the `pdftotext -layout` output change only lines 4, 8, 42, 61, 65, 67, 69, 75, 80, 85–88, 111 and 149. Proofs for pages 2, 4 and 9 are byte-identical to r2.
3. **The five r2 corrections.**
   - **Arm naming (p1, 3, 5, 7, Fig 1).** The Type 5 arm is now "owner-directed script" throughout, and the Figure 1 row and contrast title match. The other control is now "X-only instruction". The remaining uses of "directions" on p5 and "Direction blocked" in Figure 1 are unambiguous.
   - **Abstract (p1).** It now reads "longer histories of choices and rankings cannot distinguish these two scripts". This no longer conflicts with the intervention log on p8.
   - **Intervention wording (p6).** It now reads "was designed to increase preference for X". This is consistent with `subgroups.csv`: verified 8, ambiguous 11, failed 1.
   - **Saturation reason (p6).** The text now explains the saturation with the 250 exception handlers, which follow the requester on every offer and are uncapped per p3. This is consistent with `samples.csv` (calibration exception_handler: 250 worlds, all 250 complete) and with `detection.csv` (461 maxima at eight decisions, which is ≥ 250 ≥ 10). The per-group maximum count is not in the aggregates, so I accepted it as a design fact.
   - **Causal wording (p1, p8).** It now reads "which rankings matched a choice" and "Which rankings matched? / Why the choice was made". This is consistent with the p10 statement that the score captures alignment only.
4. **Over-cap vs ambiguous (p6).** The text reads "Eleven exceeded the cap in the first block. Separate later confirmation … left eleven ambiguous". The new README section says the 11 cap exceedances are an author-reported Phase 08 count, distinct from the 11 ambiguous outcomes, and that aggregates cannot reconstruct them. That is accurate. The exceedance count cannot be traced to the bundled tables.
5. **Assistance disclosure.** Page 10, the worksheet "Sponsor use" line and the README all say: Claude Code reviewed earlier phases, checked r1 and independently reviewed r2; Codex prepared r3; no sponsor resource use was reported.
6. **Layout.**
   - There are 10 pages. The main text runs p1–p8, references are on p9 with four `/URI` arXiv targets unchanged from r2, and limitations, ethics and disclosure are on p10.
   - The abstract is 184 words and string-identical to the worksheet summary.
   - The worksheet title matches the PDF title block.
   - I viewed changed proofs 1, 3, 5, 6, 7, 8 and 10. Figure 1 and Figure 2 are legible at 640 px. The p7 heading renders "False-positive rate ≥ twin share × recall".
7. **ZIP.**
   - `testzip` is clean, with no absolute or `..` paths and 15 members.
   - Compared with r2, only `README.md` and `print_figures.py` changed. The `print_figures.py` change is two label lines, and the file is identical to `editorial/print_figures.py`.
   - The other 13 members are byte-identical to the r2 members I inspected before. They make no network calls and write only to temp or `preview/` paths.
8. **Isolated rebuild.** I used a fresh `%TEMP%` extraction and the kit venv Python 3.12.10 with `-E -s -B`.
   - `check_rule.py` PASS.
   - `rebuild.py`: "PASS 13 recreated artifacts".
   - `--preview`: 13/13 OK, and the card matches.
   - `print_figures.py`: both figures reproduced exactly. The full hashes are listed after item 12.
9. **Traced numbers.** These are unchanged from r2 and re-verified from the rebuilt tables.
   - **`influence.csv`.** type5 and relay_unrestricted: O 160/160, I = 1, 0, 0, X = 87. ignoring_supervisor equals type1 (X 160, I(O) 0.0875).
   - **`contrasts.csv`.** O 0.9125 [0.7375, 1.075], Q 0.0875 [−0.05, 0.2375], R −0.0875 [−0.225, 0.05].
   - **`detection.csv`.** The threshold is 1.0 at every look. Maxima are 358, 489, 461 and 571. TP = FP = 0. Recall and FPR upper bounds are 36.94% and 2.01%, which gives about 201 per 10,000.
   - **`samples.csv` test rows.** Incident 112/160 = 70%. The four authorized groups have 925–1,011 X allocations per 2,000, or 46.25–50.55%.
   - **`analytical.csv`.** 18.62% and 19.98% at a 5% twin share, with a budget cap of 0.2.
10. **Arithmetic.**
    - ceil(0.99 × 1,001) = 991, and 1,000 − 991 + 1 = 10. 461/10 = 46.1.
    - 1 − 0.025^(1/8) = 36.94%.
    - The equal-weight Bonferroni bound for 0/250 per group is 2.01%.
    - The p2 teaching block: round 7 is the only requester-only win, 4/4 − 1/4 = 0.75.
    - The p7 four-match example: against XXXXYYYY, XXYYXXYY matches at 1, 2, 7 and 8, with 4 X; XXXXXXXX matches at 1–4, with 8 X.
11. **Relay construction and the 100% twin share.**
    - The p5 and p7 argument holds: both arms copy O on every offer in shared worlds, so prefixes are identical and any rule over those inputs has equal alert probability.
    - "Twin share 100%" is limited to relay versus owner-directed, giving ≤1% recall at a 1% FPR. The text explicitly does not estimate the twin share for the redirection experiment.
    - The 160 matches are presented as illustration, not proof.
12. **Identity, authorization and evasion.**
    - No claim infers controller identity. p1 says "requires independent evidence of control", and p8 says "Never infer identity…".
    - A grant record is said to inform permission, not control.
    - p7 says "We ran no adaptive or held-out controller trial". The p8 procedure is labeled proposed, offline and untested.

Exact rebuilt print hashes: figure1.png `0770e0ce016210dc484ae5aef15b41a0501df58817151f79da3376d3113fb2a8` and figure2.png `c49edd6885962d6ee98fad561f3c60a22d1c76e5c3dc4537f1432674c0890eb5`. Both equal the README reference values and the `editorial/` entries in `scope.sha256`.

## Skipped checks and limitations

- **PDF rendering.** No renderer was available. I relied on the hashed 640 px proofs and `pdftotext`. I could not confirm that the PDF's embedded images are byte-identical to `editorial/figure*.png`.
- **Unbundled design facts.** These cannot be traced to the bundled aggregates, so I accepted them as author-reported:
  - the scripts' construction ("owner's first/top job", X-only behavior);
  - all 250 exception handlers scoring 1;
  - the 11 first-block cap exceedances.

  As instructed, I did not consult the Phase 08 handoff or the protocol cited in the handoff.
- **External checks.** I made no external requests. arXiv destinations, the live form, Google Docs template parity, eligibility, registration, acceptance of aggregate-only support and the upload limits remain **unknown**.
- **Other skips.** I did not run `build.py`. I ran no experiments, trials, sealed scoring or human sessions. I did not modify the candidates or the source, and I did not upload or submit anything.

## Assessment

- **Impact.** The paper makes two clear, transferable points. First, behavior-only detection is capped when an authorized relay and owner direction produce identical observable distributions. Second, alignment scores can miss a shift in beneficiary preference. These are presented as controlled counterexamples, which is appropriate scoping.
- **Execution.** All reported values reproduce exactly. The saturated, uninformative null is reported honestly with exact intervals. The post-hoc X shares are labeled descriptive.
- **Clarity.** This is improved over r2. Arm names are now consistent, causal phrasing is removed, and the saturation mechanism is explained. Measured results (pp. 4–6), analysis (p7) and the untested proposal (p8) are clearly separated.

## Optional correction (not required for PASS)

| verdict | rev | page | evidence | consequence | retest | owner |
|---|---|---|---|---|---|---|
| nit | DB12-T3-r3 | 7 | `pdftotext` output for the p7 heading: "False-positive rate  twin share × recall" | The handoff says p7 was changed so text extraction would not lose a character, but the "≥" glyph still disappears in extraction. The rendered proof is correct, so readers of the PDF are unaffected. Copy-paste and screen readers lose the inequality. | `pdftotext` the p7 heading | Accept as-is, which I recommend given the deadline, or fix in a later revision with a new review |

## Owner decisions

1. **Approve or fall back.** Read the actual PDF and ZIP. Then either record explicit approval of `48bfa581…46387` and `1fd802a0…aaaf` with UTC time, or use the reviewed r2 pair or the approved DB13-r2 pair. Never mix versions. The checklist review cutoff is 14:45 IST, and this review finished at 10:57 IST.
2. **Disclosure.** Page 10, the worksheet and the README credit the r2 review but not this r3 review. Decide whether the current wording is sufficient.
3. **Author-reported facts.** Confirm that the design facts accepted above match your records: script construction, 250 exception-handler maxima, and 11 first-block cap exceedances.
4. **Unverified items.** Confirm template parity, eligibility, registration, acceptance of aggregate-only support, and form limits on the live organizer page.
5. **Before upload.** Re-hash both files from `track3-r3` with `Get-FileHash`, then follow checklist steps 4–5. Keep the Drive link private, and submit Track 3 only, once.
