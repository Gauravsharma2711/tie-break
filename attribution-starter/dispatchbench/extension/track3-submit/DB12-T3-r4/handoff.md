# DB12-T3-r4 | REVIEW_READY

2026-12-14T06:54:04.508001+00:00 · Local only. The r4 editor reviewed r2 and r3. Use a fresh Claude conversation. See [editor handoff](edit-complete.md), [claim register](evidence.md), [worksheet](worksheet.md) and [owner checklist](checklist.md).

## SHA-256

~~~text
6113ef68f74fb9f4797f573cd17c8ca231e49d06c3d4df4ed5277764ee049a82  candidate/DispatchBench.pdf
76996c9a1abf795255acd83e5884fd13dccad9796f9a964bd92615a63ee65e20  candidate/support-only.zip
104a5c08a4958331f967dea444cafe71927799c9f1d916ea5a9ae7595909e0bb  scope.sha256
~~~

24 LF-only manifest entries including all ten proofs. Excludes manifest, handoff, mutable state and review outputs. Recompute this handoff's hash for review/verdict.md and declare independence.

## Integration and checks

Seven intake hashes, five editor hashes and 21 r3 entries matched. Compared paper and worksheet with r3. Claude's outputs preserved exactly. No scientific numbers changed. The strongest objection, prefix reasoning, saturation, separate confirmation, analytic limits, permission evidence and assistance disclosure were clarified. Page 8 means missing evidence alone cannot establish a violation. Check that reading for clarity.

Codex adapted the renderer path, highlight trigger and extraction/footer checks. Used the edited Markdown directly. No prior builder ran. Commands below used the kit interpreter ../../../../.venv/Scripts/python.exe from this directory.

- python -B editorial/render.py --create. Verify again without --create. 2,902,540 bytes, eight main pages, references and ethics. Title, affiliation, byline, worksheet, 207-word abstract, source text, footer numbers, four links and figure pixels checked. PyMuPDF and bundled pypdf both extracted the full page 7 sentence including “at least”. pdftotext unavailable on this PATH.
- pdftoppm -scale-to 680 -png candidate/DispatchBench.pdf proofs/page. All ten pages inspected without visible clipping or overlaps.
- python -B verify.py --create-zip. First run created ZIP then failed on a report path. Corrected verifier and reran python -B verify.py successfully. ZIP 97,504 bytes, 15 allowlisted members, CRC and privacy checks passed. Only README.md changed for the r4 assistance disclosure. Other 14 members equal r3. In fresh temporary extraction, check_rule.py, rebuild.py --preview and print_figures.py with -E -s -B verified 13 reference outputs, seven frozen CSVs, the card and both figure PNGs. Independently checked counts, contrasts, intervals and toy percentages. The first-block count of 11 comes from Phase 08 handoff lines 48–50.
- Intake at Git d473d266c07d5f9fec8062634fc32e61e0f672e9 passed demo and 43/43 tests separately. No new experiments or sealed scoring.

Public form confirmed 17:29 IST, 25 MB limit, Track 3 scope and privacy guidance. Live template parity, eligibility, registration, aggregate acceptance, access and prior submission status unverified. No uploads or approval. Fresh independent review and author approval outstanding.
