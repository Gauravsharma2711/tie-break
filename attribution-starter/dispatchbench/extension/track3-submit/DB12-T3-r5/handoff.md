# DB12-T3-r5 · REVIEW_READY

2026-12-14T07:06:05.139466+00:00 · Private Track 3 candidate. Fresh independent Claude Code review required. The r5 editor wrote the prior r4 verdict. Neither that editor nor the earlier authors should review r5.

## SHA-256

~~~text
3dec0c5caf3be946d31101cd0c557b08c1d113278a13008003935eca3110a9c0  candidate/DispatchBench.pdf
76996c9a1abf795255acd83e5884fd13dccad9796f9a964bd92615a63ee65e20  candidate/support-only.zip
7137f0bb25ed99994d4453df5d43e6ff6ed7890682548c2cc8f5d39dfd6a75ef  scope.sha256
~~~

25 entries in the LF-only scope. Excludes historical state, mutable state, manifest, handoff and review outputs. Compute this handoff digest separately.

## Independent review request

Read [R1](../DB12-T3-r4/review/verdict.md), [edit request](edit-requests.md) and [editor handoff](edit-complete.md). Verify that on page 8 only, “It is not a violation” became “Missing evidence alone does not establish a violation”. The rest of the sentence is unchanged. An unresolved case is neither cleared nor condemned. Review the single change and the packet hashes. Write only review/verdict.md with reviewer independence, UTC, revision, four SHA-256s including this handoff, checks, limitations and verdict.

## Production checks

- Verified all 17 intake hashes, six edit-completion entries, 24 r4 scope entries and 21 r3 entries. Compared manuscript bytes with r4 after exactly one replacement. Worksheet, 207-word abstract, historical disclosures, evidence, figures, renderer and ZIP preserved. Worksheet r4 label is historical. Use the [r5 checklist](checklist.md) for file selection.
- From here, kit Python ../../../../.venv/Scripts/python.exe -B editorial/render.py --create built 2,902,814 bytes. Omit --create for verification. Eight main pages, four links on reference page 9, ethics appendix on page 10. Page 8 ends at y=618, maximum y=727, limit 745. Full source, embedded figures, footer and page 7 “at least” checks passed.
- pdftoppm -scale-to 680 -png candidate/DispatchBench.pdf proofs/page. Only page 8 differed from the previously inspected ten proofs. Visually inspected its new wrapping and table. No overlap or clipping. PyMuPDF confirmed identical text and pixels on the other nine pages. Bundled pypdf confirmed exact normalized-text substitution across all pages. pdftotext unavailable on this PATH.
- Kit Python -B verify.py passed. ZIP identical to r4 at 97,504 bytes. Its only change from r3 remains README disclosure. Verified 15 allowlisted members, CRC, fixed score check, 13 rebuilt outputs, seven CSVs, card and two print figures using clean temporary extraction. Rechecked numerical claims against aggregates. No scoring rerun or scientific changes. Initial demo and 43-test suite passed at intake. No tracked code changes.
- Public form rechecked for the 25 MB limit and 17:29 IST deadline. Template parity, aggregate-only support acceptance, eligibility, registration, access, receipt and author approval remain unverified. No upload or submission performed. Stop discretionary revisions at 14:45 IST and aim for 15:45 IST. Only eligible, approved pairs may be used.
