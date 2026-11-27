#!/usr/bin/env python3
"""Weekly roundup v2, Nov 14-27, 2026. Rows carry the findings (city jail / 2033 / no bill) instead of counts.
Amber box is IN HIS FAVOR (attendance: rolls 324-327, 4 of 4), a record, not a claim. Canisteo FEMA match and the
cormorant voice vote move to the caption. Sources as v1: research/sources/weekly-2026-11-27/ and the three entries."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.card_v2 import weekly_roundup
weekly_roundup(
    week_label="November 14 to 27, 2026",
    rows=[("Rikers release", "City jail", "He blamed Gov. Hochul. Rikers is run by the city under city detainer law. FALSE ATTRIBUTION."),
          ("Gas ban and the grid", "2033", "He says “the facts are at our front door.” The grid operator projects the first statewide shortfall in 2033. MISSING CONTEXT."),
          ("Air traffic control", "No bill", "In May 2025 he vowed to “lead the fight.” Since then: yes votes and one co-signed letter. MISSING CONTEXT.")],
    held_up=("IN HIS FAVOR", "4 of 4", "He voted on every House roll call this stretch. All four bills passed with at least 365 votes."),
    sources="Sources: House Clerk roll calls 324 to 327; NYISO 2026 Reliability Needs Assessment; NYC Admin. Code",
    url="langworthywatch.org/fact-checks/",
    path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "weekly_2026_11_27_card_v2.png"))
