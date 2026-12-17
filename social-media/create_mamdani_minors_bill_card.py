#!/usr/bin/env python3
"""Mamdani minors bill, Dec 16, 2026, v2: age-bar version (built on lib/card_v2 parts, not a template).
Entry 2026-12-16-mamdani-minors-bill-jacky-liang (MISLEADING). Bill claim only; the "days later" timeline claim moves
to the roundup. 2021 law = S4051-A/A4982-A (Ch. 810 of 2021): Family Court juvenile delinquency floor 7 -> 12 (FCA
301.2(1)(i)); under-12 exception list (301.2(1)(ii)) is homicide offenses only: murder 1/2, aggravated murder,
manslaughter, vehicular manslaughter/homicide, aggravated criminally negligent homicide. The 12-and-up bound is
unchanged. Youngest accused was 12 (NY Post, Dec 13). Mamdani cosponsor, voted Yes, 102-47. Minors are not named."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.card_v2 import (Card, _measure, NAVY, INK, WHITE, AMBER, AMBER_TXT, AMBER_TINT, SLATE, SLATE_TINT,
                         SLATE_LINE, GRAY, LINE, FRAME_INSET, CONTENT_BOTTOM)

c = Card()
top = c.top_bar("THE BILL HE BLAMES") + FRAME_INSET
L, R = 64, 1016
y = top + 52
c.verdict(L, y, "MISLEADING")
y += 58
y = c.wrap(L, y, "Whatever You Think of New York’s Juvenile Laws, the Bill He Blames Didn’t Shield the 12-Year-Old Accused.",
           R - L, size=38, bold=True, fill=NAVY, leading=1.15) + 18
y = c.wrap(L, y, "He says Mamdani “voted for a bill that would keep minors from prosecution.”",
           R - L, size=22, fill=INK, leading=1.3) + 6
y = c.wrap(L, y, "Campaign Facebook page, about December 15, 2026", R - L, size=16, fill=GRAY) + 40

# Section label
c.text(L, y, "WHO CAN FACE A FAMILY COURT CASE, BY AGE, SINCE THE 2021 LAW", size=15, bold=True, fill=GRAY, anchor="lt")
y += 54   # room for the marker above the bar

# Age bar: ages 7..17, one cell each
ages = list(range(7, 18)); n = len(ages); cw = (R - L) / n; bar_t = y + 30; bar_b = bar_t + 72
for i, a in enumerate(ages):
    x0 = L + i * cw
    if a < 12:
        c.rect(x0 + 2, bar_t, x0 + cw - 2, bar_b, fill=SLATE_TINT, outline=SLATE_LINE, width=2)
    else:
        c.rect(x0 + 2, bar_t, x0 + cw - 2, bar_b, fill=NAVY)
    c.text(x0 + cw / 2, bar_b + 22, str(a), size=20, bold=True, fill=INK, anchor="mm")

# Marker at age 12
mx = L + 5 * cw + cw / 2
c.d.polygon([(c._p(mx - 16), c._p(bar_t - 26)), (c._p(mx + 16), c._p(bar_t - 26)), (c._p(mx), c._p(bar_t - 4))], fill=AMBER)
c.text(mx + 26, bar_t - 30, "The youngest accused was 12", size=19, bold=True, fill=AMBER_TXT, anchor="lm")

# Segment captions under the age numbers
cap_y = bar_b + 52
split = L + 5 * cw
c.rect(L + 2, cap_y, split - 2, cap_y + 4, fill=SLATE_LINE)
c.rect(split + 2, cap_y, R - 2, cap_y + 4, fill=NAVY)
c.text(L, cap_y + 22, "AGES 7 TO 11", size=15, bold=True, fill=SLATE, anchor="lt")
c.wrap(L, cap_y + 46, "What the 2021 law changed: only homicide charges now go to Family Court.", split - L - 24, size=19, fill=INK, leading=1.28)
c.text(split + 14, cap_y + 22, "AGES 12 AND UP", size=15, bold=True, fill=NAVY, anchor="lt")
yy = c.wrap(split + 14, cap_y + 46, "Unchanged by the 2021 law. The 12-year-old is charged in Family Court.", R - split - 14, size=19, fill=INK, leading=1.28)

# Bottom strips
y = max(yy, cap_y + 46 + _measure(c, "What the 2021 law changed: only homicide charges now go to Family Court.", split - L - 24, 19, leading=1.28)) + 40
note = "The 18-month limit for a 12-year-old isn’t in the 2021 law."
h = 30 + _measure(c, note, R - L - 48, 20, leading=1.28)
c.rect(L, y, R, y + h, fill=AMBER_TINT, outline=AMBER, width=2, radius=6)
c.wrap(L + 24, y + 15, note, R - L - 48, size=20, fill=INK, leading=1.28)
y += h + 18
fair = "Mamdani cosponsored the 2021 law and voted for it. It passed the Assembly 102 to 47."
h2 = 44 + _measure(c, fair, R - L - 48, 18, leading=1.25) + 14
c.rect(L, y, R, y + h2, fill=SLATE_TINT, outline=SLATE_LINE, width=2, radius=6)
c.text(L + 24, y + 22, "WHAT CUTS HIS WAY", size=15, bold=True, fill=SLATE, anchor="lm")
c.wrap(L + 24, y + 40, fair, R - L - 48, size=18, fill=INK, leading=1.25)
print("bottom of content:", round(y + h2), "limit:", CONTENT_BOTTOM)

c.foot("Sources: NY Assembly, S4051-A vote and A4982-A text (2021); New York Post, Dec. 13, 2026",
       "langworthywatch.org/fact-checks/2026-12-16-mamdani-minors-bill-jacky-liang/")
c.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mamdani_minors_bill_card.png"))
