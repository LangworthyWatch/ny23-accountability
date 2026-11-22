#!/usr/bin/env python3
"""NYISO shortfall / gas ban, Nov 22, 2026. Entry 2026-11-19-nyiso-shortfall-gas-ban (MISSING CONTEXT).
Template B. His Nov 19 official-page post and follow-up post against NYISO's 2026 Reliability Needs Assessment
and fact sheet: first statewide shortfall 2033 ("an early warning"); 2,700 MW of planned large loads including
1,700 MW of data centers; the All-Electric Buildings Act paused since Nov 2025 (Spectrum News), upheld by the
2d Cir. June 30, 2026, cert petition filed Nov 13, 2026 (PHLC tracker). The report never mentions the law.
Fair strip: building electrification adds demand; the NYPA small gas plant retirements under state law worsen
every need; NYISO lists new and repowered generation among solutions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.card_v2 import said_vs_record
said_vs_record(
    title="He Says a Grid Warning Proves the Gas Ban Is Dangerous. The Report Never Mentions the Law.",
    said_items=[("These findings are exactly what I’ve been warning about", "Official Facebook page, November 19, 2026"),
                ("the facts are at our front door. We are going to run out of power", "Follow-up post, same page")],
    record_points=[("2033", "First statewide shortfall projected. The grid operator calls it an early warning."),
                   ("2,700 MW", "of planned large customers, 1,700 MW of them data centers: the top driver."),
                   ("ON HOLD", "The gas hookup law is paused while a Supreme Court petition is pending.")],
    fair_line="Electrification adds demand. A state law retiring gas plants worsens every shortfall. New plants help.",
    verdict="MISSING CONTEXT",
    sources="Sources: NYISO 2026 Reliability Needs Assessment; 2d Cir. (2026); Spectrum News; his Nov. 19 release",
    url="langworthywatch.org/fact-checks/2026-11-19-nyiso-shortfall-gas-ban/",
    kicker="WHAT HE SAID / THE RECORD",
    path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "nyiso_gas_ban_card.png"))
