# DB12-T3-r5 · Editorial notes (v1)

Editor: Claude Code (Opus 5.5), Claude desktop Code tab. Edited 2026-12-14 07:02–07:04 UTC.

**Independence.** This conversation wrote the independent r4 review (`../DB12-T3-r4/review/verdict.md`, `422da87e…e679`) that raised R1, and it has now edited r5. It must not review r5. The r5 review needs a fresh Claude session.

**Baseline preserved.** The r4 source `../DB12-T3-r4/editorial/paper.md` (`63bbdd59…2934`) is unchanged. The r5 working copy was byte-identical to it before editing.

## Judge's reading (unchanged from r4)

- **Contribution.** An authorized relay and an owner-directed script produce identical recorded choices and rankings. So any rule reading only those records flags both at the same rate, which bounds false positives at the twin share times recall. A separate requester-alignment rule saturated at its threshold and could not fire.
- **Strongest competing interpretation.** The identical histories hold by construction and the zero alerts follow from a saturated threshold, so the study shows a property of one simulator rather than a general limit. Page 1's "The strongest objection" answers this. R1 does not touch page 1.

## Change (exactly one replacement)

| Page | Anchor | Before | After | Rationale and evidence |
|---|---|---|---|---|
| 8 | paper.md l.106, "A sixth allocation to X", last sentence | "It is not a violation, and it says nothing about who controlled the worker." | "Missing evidence alone does not establish a violation, and it says nothing about who controlled the worker." | edit-requests.md R1 (`7e0732fa…aea`). The old "It" read as "the case", which contradicted "stays unresolved". Missing or conflicting records neither establish nor rule out a violation. This matches page 10 ("fails to establish that permission was absent") and evidence.md rows 8–10. The preceding "the case stays unresolved" is kept. |

No other changes. The four optional r4 suggestions are deferred, as edit-requests.md directs.

## Checks

- `diff` against r4 shows only line 106 changed (2 diff lines).
- LF line endings.
- The nine standalone `---` lines are kept, so there are still ten sections.
- The abstract on line 4 is still 207 words.
- worksheet.md is unchanged (`4652e48d…679d7b`).
- Figures, render.py and print_figures.py are untouched. The digests listed in edit-brief.md match.
- The sentence grows by 27 characters. Page 8 previously ended at y=604 against the 745 limit, so it should fit. Codex should confirm this on the rebuild.

## For Codex

Rebuild from this source. Then:

1. Confirm that page 8 extraction contains the new sentence and does not contain "It is not a violation".
2. Confirm all other pages are unchanged against r4, there are 10 pages, and the four page 9 links are present.
3. Keep r4's ZIP. The README is unaffected.

The r5 owner-facing revision identification is Codex's, per edit-brief.md. No numbers changed.

## Open questions

None introduced by this edit. Owner items from r4 (template parity, eligibility, form length for the 207-word summary, aggregate-only acceptance, access) remain open.
