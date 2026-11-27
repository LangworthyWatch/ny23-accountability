#!/usr/bin/env python3
"""Weekly roundup, Nov 14-27, 2026 (no Nov 20 roundup, so two weeks). Votes from House Clerk rolls 324-327
(no roll 328 published as of Nov 27). H.R. 8195 House passage by voice vote Nov 17 (BILLSTATUS). Canisteo:
OpenFEMA DR-4825 (remnants of Tropical Storm Debby) PW 425, federal share $264,939.64 of $353,252.85, obligated
Nov 20, 2026. Retained under research/sources/weekly-2026-11-27/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.card_v2 import weekly_roundup
weekly_roundup(
    week_label="November 14 to 27, 2026",
    rows=[("Votes", "4 of 4", "Yes on all four. Each passed with at least 365 votes. No House votes since Nov. 19."),
          ("What we checked", "3 posts", "Rikers release blamed on Gov. Hochul: FALSE ATTRIBUTION. Gas ban and grid warning; air traffic control: both MISSING CONTEXT."),
          ("Cormorant bill", "Passed", "A bill he cosponsors passed the House by voice vote Nov. 17, so there is no recorded vote. Now in a Senate committee.")],
    held_up=("HELD UP", "2 claims", "Canisteo's storm repair grant matches FEMA's record to the cent: $264,939.64. His account of the 2022 map: MOSTLY TRUE."),
    sources="Sources: House Clerk roll calls 324 to 327; Congress.gov H.R. 8195; OpenFEMA DR-4825; his posts",
    url="langworthywatch.org/fact-checks/",
    path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "weekly_2026_11_27_card.png"))
