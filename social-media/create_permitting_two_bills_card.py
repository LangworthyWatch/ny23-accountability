#!/usr/bin/env python3
"""Permitting law, entry 2026-12-10-permitting-reform-two-bills (MOSTLY TRUE). Template B with a HELD UP tag.
Figures: CRS R49506 (Secs. 1105, 2233, 2234); H.R. 9806 and H.R. 2783 introduced text; House roll 332 (2026);
Senate vote 270 (119th Congress, 2nd session); White House signing release, Dec 3, 2026."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.card_v2 import said_vs_record
said_vs_record(
    title="Two of His Bills Are in the New Permitting Law. His Post Holds Up.",
    said_items=[("Proud to have two of my bills included in this bipartisan victory.", "Official Facebook page, December 4, 2026"),
                ("Democrats and Republicans worked together to deliver landmark permitting reform", "Same post")],
    record_points=[("2 bills", "Both working sections of his hydropower bill (FLOWS Act) are in the law as Secs. 2233-34. A clause from his second bill is Sec. 1105."),
                   ("Both parties", "Two Republican and two Democratic senators wrote it. It passed the Senate 62-33 and the House 249-176, with his vote.")],
    fair_line="Most Democrats voted no: 165 of 211 in the House, 30 of 44 in the Senate. The $366-a-year savings figure is the White House's own projection.",
    fair_label="THE ONE CATCH",
    verdict="MOSTLY TRUE", favor_tag="HELD UP",
    sources="Sources: CRS Report R49506; H.R. 9806; H.R. 2783; House Roll Call 332 and Senate Vote 270 (2026); White House, Dec 3, 2026",
    url="langworthywatch.org/fact-checks/2026-12-10-permitting-reform-two-bills/",
    kicker="WHAT HE SAID / THE RECORD",
    path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "permitting_two_bills_card.png"))
