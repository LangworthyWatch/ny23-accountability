---
description: Produce a Facebook caption + matching social card for a fact-check entry, in the house scorecard format (headline-first, verdict-consistent), with the length and em-dash checks baked in.
---

# /social-post

Generate a ready-to-post **caption + card** for a published fact-check (or a set of them, for a roundup). The argument is the entry slug/path, or a short description of what the post is about. If nothing is provided, ask.

This command exists so social posts start from the canonical format instead of being reinvented. It sits on top of the card toolkit (`social-media/lib/card.py`) and the post-format rules in `CLAUDE.md` ("Roundup / multi-claim post format") and the `social-post-scorecard-format` memory.

## Steps

1. **Anchor to the published entry(ies).** Read the frontmatter of each entry involved and record its **exact `verdict:`**. The post's verdict labels **must match** the published entry — never upgrade "Misleading" to "False" for punch (this is the whole credibility pitch and pre-publish failure mode #6 territory). If the post quotes the subject, confirm the quote's author is verified (mode #6) before using it.

2. **Draft the caption in the scorecard format:**
   - **Headline first** — the takeaway in one line (e.g., "128 fact-checks. His claims held up as accurate 4 times.").
   - **Then scannable triplets** — one block per claim/item:
     ```
     CLAIM: <his quoted words, or the donor+amount for a follow-the-money post>
     VERDICT: <label matching the entry>   (or "THEN:" for donor -> action)
     <one sentence of the documented reality>
     ```
   - **Framing precision:** "held up as accurate N times," not "X% completely accurate." For donor/pattern posts, keep the "documented sequence, not proof of a deal" line.
   - **Close** with "don't take our word for it, check his own votes and words" + the full URL.
   - Style: no em dashes; arrow bullets where useful; specific figures; cross-aisle tone.

3. **Run the two hard checks:**
   ```bash
   wc -m <<< "$CAPTION"                 # target 600-1,000 (house style v2.2); hard limit 2,200
   grep -F "—" <<< "$CAPTION" && echo "EM DASH — fix" || echo "no em dashes"
   ```

4. **Build the matching card** on the v2.2 house theme (`social-media/lib/card_v2.py`). Pick one template:
   ```python
   import sys, os; sys.path.insert(0, "social-media")
   from lib.card_v2 import one_number, said_vs_record, weekly_roundup
   said_vs_record(title=..., said_items=[(quote, source)], record_points=[(big, small)],
                  fair_line=..., verdict="<PUBLISHED VERDICT>", sources=..., url=..., kicker=...,
                  path="social-media/<slug>_card.png", fair_label="WHAT CUTS HIS WAY", favor_tag=None)
   ```
   - Use `one_number(...)` for a single glanceable figure (`dots=(filled, total)` adds a dot strip).
   - Use `weekly_roundup(...)` for the Friday roundup.
   - Pass `favor_tag="HELD UP"` only for TRUE or MOSTLY TRUE.
   - Copy the PNG to the Desktop.
   - The legacy `lib/card.py` is for re-rendering old cards only.

5. **Card audit (required, before committing).** Read the actual rendered PNG (not just the script) and check it against the two strongest house precedents — `beagle_count_contrast_card.png` (30 vs. 0) and `shared_earmarks_card.png` (54%/46% split bar + $17.7M/$14.9M). Both lead with one **big glanceable number**, not paragraphs. Verify:
   - **Stat-first, not quote-dense.** Is there one number, percentage, or two-word contrast a reader gets in ~2 seconds without reading a full sentence? If the card's main content is quote panels or prose blocks with no hero stat, that's a fail — find the number in the entry (a count, a dollar gap, a day-count, a percentage) and redesign around it; demote the quotes to short supporting snippets underneath.
   - **Title states the finding.** The headline is the conclusion ("Every One of Them Has Lost People Since 2010"), not a table of contents ("Where It Came From. Where It Went.").
   - **One picture beats one table.** If the argument is a comparison across rows, draw it (full-width horizontal bars via `c.rect()`, or a stacked composition bar) instead of a four-column table at 12 pt. A reader on a phone should get it in three seconds.
   - **Numbers budget.** About 12 to 15 figures on the whole card. The entry carries the roster; the card carries the point.
   - **Size follows the thesis.** "Lead with what sounds reasonable" governs order, not type size. Put the fair-reading stats in a slim 22 pt strip; never give the other side's best number the 60 pt hero.
   - **No governor, party or opponent names** unless the claim being checked is about them (the opponent is never named; see the site rule). Cross-aisle shareability is the goal.
   - **Caption lede states the finding, not the setup.** Open on the conclusion or the sharpest number; the quoted claim and context come second.
   - **No dead space.** Look at the gap between the last content block and the footer bar. A large empty gray band means spacing wasn't distributed — enlarge panels/gaps proportionally (see the two Chautauqua-card iterations in git history for the before/after) rather than leaving it.
   - **Color logic (v2.2).** Navy is structure and the "said" side. Amber marks the finding and the "record" side. Slate is the fair case. Gray is context. Red appears only for a FALSE verdict. Never color him red or color the other side green. Meaning must also come from labels or shapes, never color alone (colorblind check: `research/style-refresh-2026-11/colorblind_sheet.py`).
   - **Verdict badge and every rendered figure match the published entry** (re-check against the frontmatter, not memory).
   If any check fails, revise and re-render before moving to step 6 — don't present or commit a card that hasn't passed this pass.

5b. **Claim verification pass (required, before showing the user).** Treat every summarized line on the card and in the caption as a new claim, even when its entry passed review. Shortening a sentence is where facts drift. (November 27, 2026: a roundup said NYISO projects "the first one in 2033." The entry says the first *statewide* shortfall is 2033; local needs start in 2032.)
   - **Claim table.** List each factual line on the card and in the caption next to the exact entry sentence or primary record that supports it. Write the table out. A line with no match is cut or fixed.
   - **Qualifiers survive compression.** Check statewide vs. local, federal share vs. total cost, projected vs. actual, passed the House vs. became law, "as of" dates, and partial-county wording.
   - **Quotes verbatim and attached correctly.** Words in quotation marks must appear verbatim in the entry's quoted statement and describe what he said they describe.
   - **Re-run scriptable facts.** Votes, vote totals and cosponsors go through `python3 .claude/scripts/verify_fact.py` (rollcall / cosponsor / county). A fact that is in no entry (a roundup's grant amount or bill status) needs its primary record retained under `research/sources/<post-slug>/` and named in the card's sources line.
   - **Time and scope words.** Check "this week," "since," "first," "never," "all," "every" against the actual dates and counts.
   - **Staleness.** If an entry is more than two weeks old, check whether its finding has changed (bill status, newer data, a correction) before restating it.
   Fix, re-render, and re-run 5b on any line you changed.

6. **Commit** the card script + PNG and the post `.md` (house practice), EXCEPT do **not** commit third-party/AP-copyrighted photos or composites built from them (milestone/photo cards stay on the Desktop only). Then present the caption (with its character count) and the card image to the user.

## Guardrails
- Verdict labels match the published entry, always.
- No em dashes in rendered card text or caption body (the toolkit enforces the card; grep the caption).
- Caption <= 2200 characters.
- Quotes attributed to a named person need confirmed authorship (failure mode #6).
- Every card passes the Step 5 audit (stat-first, no dead space, correct color logic) before it's committed or shown to the user.
- Every card and caption passes the Step 5b claim verification pass, with the claim table written out, before it's committed or shown to the user.
- Present, don't auto-post — the user posts to Facebook themselves.
