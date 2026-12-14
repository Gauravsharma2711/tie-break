# EDIT_COMPLETE · DB12-T3-r4

- Revision: DB12-T3-r4
- Completed: 2026-12-14T06:49Z (UTC)
- Editor: Claude Code (Opus 5.5), Claude app Code tab. This conversation also wrote the r2 and r3 reviews, so the r4 review must run in a fresh session.
- Next owner: **Codex**

## Inputs

```
2e8a986f1247c26d8a52ba158e4691aa9bf95d9bd220185ddc987cfe91552752  edit-brief.md
dbbe498f51d93ea1d19ff0003edf45be62501d4d4a51cf4c25183fb848cf55cf  evidence.md
```

- Correction request: none. `edit-requests.md` is absent.
- Starting `editorial/paper.md` `711d4792…7bde` and `worksheet.md` `89f2dd80…b476` matched the brief and r3.
- All seven STATE.md input hashes verified OK before editing.

## Saved outputs (SHA-256)

```
63bbdd59d2ed77919bcc72abb883dc5b347587da32e327b481e378dde85a2934  editorial/paper.md
4652e48dee665517d4696384856c76f2c9cd7afb78c12a90c7f29a732b679d7b  worksheet.md
41da4e4c8fc19dd474850e76642a7e334bbe2dab7a059176a8e61495d5ffda39  editorial-notes.md
```

No other files were written. STATE.md, the figures, renderer, evidence, proofs, the candidate and the ZIP are untouched.

## Changes (details and anchors in editorial-notes.md)

- **Abstract.** 207 words (was 184). It names the observations that fail, states the practical consequence, defines the strict rank-991 rule and says the zeros carry no detection evidence.
- **Page 1.** The two opening sections are merged. A new "The strongest objection" section answers the construction and saturation objection.
- **Page 5.** The prefix argument now gives its reason, and the change of objective is explicit: X falls from 160 to 87 out of 160.
- **Page 6.** Saturation wording is tighter. The fixed quotas are named. The zero-alert interpretation is added. The 11 first-block cap exceedances are separated from the 8/11/1 confirmation outcomes.
- **Page 7.** The heading is a sentence that extracts in full. A sentence on summary vs full-distribution matching is added. The analysis is explicitly separated from untested evasion.
- **Page 8.** An action for missing or conflicting permission evidence is added. The procedure heading now says "proposed".
- **Page 10 and worksheet.** The assistance disclosure is updated, and the worksheet summary is synchronized.
- **Unchanged.** Pages 2, 3, 4 and 9, the title, byline, all numbers, figures and references.

## Checks

A copy of the renderer, with only its paths redirected, ran in memory in %TEMP%. It saved nothing in the repo. The renderer's own checks passed:

- 10 pages and 4 URIs;
- page 2 pixel-identical;
- all source text present in the page text;
- figure pixels match;
- no status terms.

Every page ends at y ≤ 727, under the 745 limit. `pdftotext` on a scratch render extracts the full page 7 sentence. The worksheet summary is string-identical to the abstract.

## Limitations and handoff to Codex

1. The page 7 highlight-box trigger in `render.py` must become `## The false-positive`, or the heading renders as a plain heading. It fits the box (ends at x=439, limit 555).
2. The page 10 phrase "built and verified revision r4" must be true when the PDF is built.
3. Decide whether the ZIP README disclosure needs updating, which would mean a ZIP rebuild.
4. The 11 first-block cap exceedances remain author-reported and are not in the aggregates. Template parity, eligibility, aggregate-only acceptance and permissions are unverified.
5. This is not a review and not author approval. r4 needs a fresh independent review session.
