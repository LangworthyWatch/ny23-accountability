#!/usr/bin/env python3
"""Rules Committee "only the third New Yorker," Dec 17, 2026, v2 (built on lib/card_v2 parts, not a template).
Entry 2026-12-17-rules-committee-third-new-yorker (FALSE). Chairs and years from the House Rules Committee's
"History of the Chairs" page (research/sources/news-scan-2026-12-17/rules-history-chairs.txt), confirmed in the
Biographical Directory: Snell 1923-31, O'Connor 1935-39, Delaney 1977-78 (resigned Dec 31, 1978), Solomon 1995-99,
Slaughter 2007-11. His release names only Slaughter and Solomon. WIVB (Dec 16) and the Observer (Dec 17) repeated
the claim. v2 (after review): numbered bars so the count reads at a glance, the committee's own sentence as the
anchor, two-line title. The "160 years" line is not rated and stays off the card."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.card_v2 import (Card, _measure, NAVY, INK, WHITE, AMBER, AMBER_TXT, AMBER_TINT, SLATE, SLATE_TINT,
                         SLATE_LINE, GRAY, LINE, FRAME_INSET, CONTENT_BOTTOM)

c = Card()
top = c.top_bar("RULES COMMITTEE HISTORY") + FRAME_INSET
L, R = 64, 1016
y = top + 64
c.verdict(L, y, "FALSE")
y += 56
y = c.wrap(L, y, "His Office Says He’s the “Third New Yorker.” The Committee’s Own Records List Five Before Him.",
           R - L, size=38, bold=True, fill=NAVY, leading=1.15) + 34

# The committee's own sentence, as the anchor
q = "“More Members from New York (5) have chaired the committee than any other state.”"
qh = _measure(c, q, R - L - 30, 23, True, 1.25)
c.rect(L, y, L + 6, y + qh + 34, fill=NAVY)
yq = c.wrap(L + 26, y + 2, q, R - L - 30, size=23, bold=True, fill=INK, leading=1.25)
c.text(L + 26, yq + 8, "House Rules Committee, “History of the Chairs,” rules.house.gov", size=16, fill=GRAY, anchor="lt")
y = yq + 8 + 60

c.text(L, y, "NEW YORKERS WHO HAVE CHAIRED THE HOUSE RULES COMMITTEE, AND HIM", size=15, bold=True, fill=GRAY, anchor="lt")
y += 34

# Timeline 1918-2032
Y0, Y1 = 1918, 2032
def X(yr): return L + 24 + (yr - Y0) / (Y1 - Y0) * (R - L - 48)
axis = y + 86
c.rect(L, axis - 2, R, axis + 2, fill=LINE)
for dec in range(1920, 2031, 20):
    c.rect(X(dec) - 1, axis - 8, X(dec) + 1, axis + 8, fill=LINE)
    c.text(X(dec), axis + 24, str(dec), size=14, fill=GRAY, anchor="mm")

chairs = [  # n, name, start, end, named_in_release, label above?
    (1, "Snell", 1923, 1931, False, True),
    (2, "O’Connor", 1935, 1939, False, False),
    (3, "Delaney", 1977, 1978, False, True),
    (4, "Solomon", 1995, 1999, True, False),
    (5, "Slaughter", 2007, 2011, True, True),
]
for n, name, a, b, named, above in chairs:
    fill, outline, txt = (SLATE_TINT, SLATE_LINE, NAVY) if named else (AMBER, AMBER_TXT, AMBER_TXT)
    x0, x1 = X(a), max(X(b), X(a) + 16)
    c.rect(x0, axis - 14, x1, axis + 14, fill=fill, outline=outline, width=2, radius=4)
    mid = (x0 + x1) / 2
    ny, yy = (axis - 62, axis - 36) if above else (axis + 56, axis + 82)
    c.text(mid, ny, f"{n}. {name}", size=21, bold=True, fill=txt, anchor="mm")
    c.text(mid, yy, f"{a}–{str(b)[2:]}", size=15, fill=GRAY, anchor="mm")

# Langworthy marker, 2027
lx = X(2027)
c.rect(lx - 8, axis - 14, lx + 8, axis + 14, fill=NAVY, radius=3)
c.text(R, axis + 56, "6th: Langworthy", size=21, bold=True, fill=NAVY, anchor="rm")
c.text(R, axis + 82, "2027, ranking member", size=15, fill=GRAY, anchor="rm")

# Legend
ly = axis + 124
c.rect(L, ly, L + 22, ly + 22, fill=AMBER, outline=AMBER_TXT, width=2, radius=3)
c.text(L + 32, ly + 11, "Left out of his release", size=17, fill=INK, anchor="lm")
c.rect(L + 300, ly, L + 322, ly + 22, fill=SLATE_TINT, outline=SLATE_LINE, width=2, radius=3)
c.text(L + 332, ly + 11, "Named in his release", size=17, fill=INK, anchor="lm")
y = ly + 58

note = "WIVB News 4 and the Observer (Dunkirk) reported the “third New Yorker” claim as fact."
h = 30 + _measure(c, note, R - L - 48, 20, leading=1.28)
c.rect(L, y, R, y + h, fill=AMBER_TINT, outline=AMBER, width=2, radius=6)
c.wrap(L + 24, y + 15, note, R - L - 48, size=20, fill=INK, leading=1.28)
y += h + 16
fair = "Slaughter and Solomon did lead the committee, and his appointment as its top Republican is confirmed."
h2 = 44 + _measure(c, fair, R - L - 48, 18, leading=1.25) + 14
c.rect(L, y, R, y + h2, fill=SLATE_TINT, outline=SLATE_LINE, width=2, radius=6)
c.text(L + 24, y + 22, "WHAT HOLDS UP", size=15, bold=True, fill=SLATE, anchor="lm")
c.wrap(L + 24, y + 40, fair, R - L - 48, size=18, fill=INK, leading=1.25)
print("bottom of content:", round(y + h2), "limit:", CONTENT_BOTTOM)

c.foot("Sources: House Rules Committee, History of the Chairs; Biographical Directory of Congress; WIVB, Dec. 16; The Observer, Dec. 17",
       "langworthywatch.org/fact-checks/2026-12-17-rules-committee-third-new-yorker/")
c.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rules_third_new_yorker_card.png"))
