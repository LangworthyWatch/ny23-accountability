#!/usr/bin/env python3
"""Weekly roundup, Nov 28 to Dec 16, 2026 (v2 template C). Rows lead with the catches; the amber box is the
held-up farm bill claim. Entries: 2026-12-16-farm-bill-health-package-my-bills (MOSTLY TRUE; CHECK Act MISSING
CONTEXT), 2026-12-10-permitting-reform-two-bills (MOSTLY TRUE). Food drive location: Census CD119 county-subdivision
file (Buffalo city only in CD 26); sources in research/sources/triage-2026-12-16/ and triage-2026-12-10/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.card_v2 import weekly_roundup
weekly_roundup(
    week_label="November 28 to December 16, 2026",
    rows=[("Health care package", "1 of 2", "He says it includes two of his signature bills. His biosimilars bill is in it. The section credited to his CHECK Act mostly follows another member's bill. CHECK Act: MISSING CONTEXT."),
          ("Permitting law", "165 no", "“Democrats and Republicans worked together,” he posted. Both parties wrote it, but 165 of 211 House Democrats voted no. His two bills are in it. MOSTLY TRUE."),
          ("Food drive posts", "NY-26", "Two posts about a food drive on Buffalo's East Side. The city of Buffalo is in NY-26, not NY-23.")],
    held_up=("HELD UP", "6 of 6", "Farm bill: all six bills he named are in the House-passed text, plus a seventh he didn't claim."),
    sources="Sources: H.R. 11270; Cong. Rec. H7072 (Dec 14); H.R. 9117, 9228, 9661; House roll calls 332, 355, 356; Census CD119 files",
    url="langworthywatch.org/fact-checks/",
    path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "weekly_2026_12_16_card.png"))
