"""
Agent 1 — PartyStrategyAgent — generator.

v2.2 §3.3 schema. Sources cited inline; all claims grounded in public reporting
gathered 2026-04-25 (see manifest.json).

Note (v2.2 §1 source discipline): the four source files (F1-F4) define the
analytical framework. The factual claims about leaders, statements, and
positions are sourced from the public reporting noted in `sources` per claim.
"""
import datetime as dt
import json
from pathlib import Path

OUT = Path(__file__).parent / "agent1_party_strategy.json"

snapshot = {
    "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    "agent": "PartyStrategyAgent",
    "spec": "v2.2 §3",
    "monitoring_phase": "Baseline (T-365+)",
    "election_window": "Mandatory by 20 June 2027 [F1 §0]; concurrency with GE16 actively discussed",
    "parties": {
        "UMNO_BN": {
            "strategy_summary": (
                "Defend two-thirds supermajority via incumbency advantage and the Onn Hafiz Ghazi "
                "personal brand. State-level success story (record RM2.55bn 2026 Budget; RM110bn "
                "investment intake 2024) is the campaign anchor. Strategic ambiguity on whether to "
                "exit the federal unity government — Zahid signals continuity; Akmal Saleh's UMNO "
                "Youth pushes exit. In Johor specifically, MB stays decoupled from federal "
                "controversies."
            ),
            "sub_questions": {
                "1_strategy_against_PH_PN": (
                    "Run on delivery: investment, water security, Visit Johor 2026, palace alignment. "
                    "Avoid attacking unity-government partner DAP at state level (Liew Chin Tong's Mahkota "
                    "by-election help in Sept 2024 confirmed BN-PH transferability). Frame PN as instability."
                ),
                "2_internal_cohesion": (
                    "Onn Hafiz holds Johor UMNO chair (since Dec 2023) and BN chair (since Feb 2024) — "
                    "consolidation reduces faction risk vs Hasni-era. Zahid loyalists dominant. "
                    "Tok Mat camp quiet in Johor. Najib-era networks largely retired."
                ),
                "3_royal_factor": (
                    "Strongest of any party. Onn Hafiz is great-great-grandson of first Johor MB Jaafar "
                    "Muhammad and great-grandson of UMNO founder Onn Jaafar; relationship with Sultan "
                    "Ibrahim (now Agong until Jan 2029) and Tunku Ismail (TMJ, current Regent) flagged "
                    "by analysts (Akademi Nusantara, UTM) as a fence-sitter draw."
                ),
                "4_too_establishment": (
                    "Risk on cost-of-living: 33pc inflation concern in Merdeka May 2025 survey. "
                    "Mitigated by RM209m direct-benefit allocation Sept 2025 and Infaq Jumaat (TMJ-inspired)."
                ),
                "5_unity_govt_dilemma": (
                    "Federal-state divergence: Johor BN remains pure BN at state level (no PH ministers in EXCO), "
                    "but cooperates electorally (Mahkota 2024). State campaign can ignore unity-government "
                    "frictions; federal exit pressure from grassroots may force a posture shift before nomination."
                )
            },
            "key_seats": [
                "N26 Machap (MB seat — must hold by wide margin)",
                "N53 Benut (former MB Hasni's seat)",
                "All N17-N22 Parit Sulong/Sri Gading rural Malay belt (high Malay-bin, bin5)",
                "Bin-2/3 mixed seats N40 Tiram, N43 Permas, N44 Larkin, N47 Kempas (vulnerable to PN)",
            ],
            "cell_focus": ["Malay_majority_rural_bin5", "Mixed_bin2_bin3_JB_metro", "Felda_north"],
            "internal_cohesion_notes": (
                "High under Onn Hafiz consolidation. National-level Akmal Saleh / Zahid tension on "
                "DAP is a risk vector imported from KL — Johor MB has so far insulated state from it."
            ),
            "coalition_tensions": (
                "BN-PH electoral cooperation in Johor proven viable (Mahkota 2024 + Simpang Jeram 2023). "
                "Open question: do MCA and MIC give up seats to DAP/AMANAH in 2027? Mahkota / Tangkak "
                "are flashpoint candidates."
            ),
            "confidence": 0.75,
            "sources": [
                "FMT 2026-03-17: 'Johor BN likely to retain Onn Hafiz as MB candidate'",
                "Malay Mail 2025-11-13: 'Johor unveils record RM2.55b 2026 Budget'",
                "The Star 2025-09-11: 'RM209mil to benefit 1.9 million Johoreans'",
                "Wikipedia 2026 Onn Hafiz Ghazi: family lineage; BN/UMNO chair dates",
                "ISEAS Fulcrum (James Chai) 2026-01: 'Heading Into GE16: Desires and Dissensions'"
            ]
        },
        "PAS_PN": {
            "strategy_summary": (
                "Build on the lone 2022 win (Maharani N15 by-PAS) and translate Green Wave momentum "
                "from Kelantan/Terengganu/Kedah into Johor's high-Malay-bin seats. Bersatu is the "
                "Johor face of PN (Muhyiddin Yassin in Pagoh, MP for the Pagoh federal seat); "
                "PAS provides the rural ulama infrastructure. Internal coup in Perlis and Muhyiddin's "
                "PN-chair resignation (per Fulcrum 2026-01) have weakened PN cohesion materially."
            ),
            "sub_questions": {
                "1_north_south_divide": (
                    "PAS Johor structure remains thin vs Kelantan/Terengganu. Mosque/surau penetration "
                    "concentrated in Muar/Pagoh interior (N07, N08, N15). Southern Johor PAS branches weak."
                ),
                "2_PAS_Bersatu_seat_allocation": (
                    "Bersatu retains N07 Bukit Kepong (Sahruddin Jamal) and N32 Endau (Alwiyah Talib). "
                    "PAS retains only N15 Maharani. Allocation tension expected in any non-Malay-majority "
                    "seat where both parties want to contest; Bersatu's 2022 share 14% statewide vs PAS 7% "
                    "argues for Bersatu primacy at allocation table — but PAS grassroots pressure rising."
                ),
                "3_non_Malay_outreach": (
                    "Effectively abandoned at PN level in Johor. No Chinese-facing surrogates in current "
                    "Johor PN roster. Maharani-style narrow win not replicable in mixed seats without it."
                )
            },
            "key_seats": [
                "N15 Maharani (PAS hold target)",
                "N07 Bukit Kepong + N32 Endau (Bersatu hold targets)",
                "N08 Bukit Pasir, N16 Sungai Balang, N21 Parit Yaani (high-Malay-bin BN gain attempts)",
            ],
            "cell_focus": ["Malay_majority_rural_bin5", "Felda_north"],
            "internal_cohesion_notes": (
                "Muhyiddin's PN-chair departure and Perlis coup are headline-level cohesion problems. "
                "Hadi Awang's age and succession uncertainty (Tuan Ibrahim / Samsuri Mokhtar mooted) "
                "reduce ceramah cadence vs 2023 levels."
            ),
            "coalition_tensions": (
                "PAS pushes for MCA/MIC to leave BN and join PN (Tuan Ibrahim Aug 2024 statement); "
                "creates a parallel pull on BN component parties. Hamzah Zainuddin as Opposition Leader "
                "is the new PN public face; Muhyiddin's own Pagoh seat (P143) is now uncertain."
            ),
            "confidence": 0.65,
            "sources": [
                "ISEAS Fulcrum 2026-01: 'Heading Into GE16'",
                "East Asia Forum 2026-02-08: 'Malaysia enters election mode in 2026'",
                "Mutiara Sentinel 2024-11: 'Is DAP ready to give seats to MCA, MIC come GE16?'",
                "Wikipedia 2022 Johor state election: PN seat allocation"
            ]
        },
        "DAP_PH": {
            "strategy_summary": (
                "Hold the urban Chinese-majority core (10 seats from 2022, all DAP). Test BN-PH "
                "electoral cooperation as the route to state-government re-entry — Liew Chin Tong "
                "publicly endorsed PH-to-BN vote transferability post-Mahkota. Internal pressure "
                "from grassroots (post-Sabah wipeout 2025; July 2026 special congress on Cabinet "
                "withdrawal) creates 'reassess' optionality. PKR/AMANAH thin in Johor — DAP carries "
                "the PH brand alone in most contestable seats."
            ),
            "sub_questions": {
                "1_chinese_consolidation": (
                    "GE15-style 80%+ Chinese PH preference is the working assumption — but 2025 Chinese "
                    "dissatisfaction with DAP for 'compromising in government' (East Asia Forum Feb 2026) "
                    "is a turnout risk in standalone scenario. Concurrent with GE16 (Welsh 2023's "
                    "43%->68% Chinese turnout shift cited in F1 §1.2) protects the floor."
                ),
                "2_malay_perception_liability": (
                    "DAP remains toxic for many Malay voters; Akmal Saleh's 'fight DAP to the end' line "
                    "(East Asia Forum 2026) is a free-floating PN attack vector. Malay-facing surrogates "
                    "in Johor: limited — Liew Chin Tong (Perling MLA) speaks Mandarin, English; Loke "
                    "(federal sec-gen) carries the brand. Mixed-seat Malay outreach mostly via PKR/AMANAH "
                    "(N51 Bukit Batu, N13 Simpang Jeram, N49 Kota Iskandar)."
                )
            },
            "key_seats": [
                "All 10 DAP urban Chinese seats (defend)",
                "N51 Bukit Batu (PKR hold)",
                "N13 Simpang Jeram (AMANAH hold; held by-election 2023)",
                "N41 Puteri Wangsa (MUDA — now in opposition since Sept 2023)",
                "N10 Tangkak / N19 Yong Peng (DAP-vs-MCA flashpoints if seat-swap requested)",
            ],
            "cell_focus": ["Chinese_majority_urban_bin1", "Mixed_bin2_JB_metro"],
            "internal_cohesion_notes": (
                "Special congress 12 July 2026 on whether DAP ministers resign Cabinet positions. "
                "Wong Chen 'new composition' floated. Johor DAP under Liew Chin Tong is "
                "pro-BN-cooperation; some grassroots oppose."
            ),
            "coalition_tensions": (
                "PKR-DAP tension is structural in Johor — PKR has 'never had strong roots' (F4 · PH § "
                "PKR weakness). Most non-DAP PH seats came via incumbency or AMANAH. "
                "BN-PH cooperation creates new tension: MCA seats (N06, N19, N30, N55, N02) sit on "
                "demographic ground where DAP arguably has the stronger case."
            ),
            "confidence": 0.70,
            "sources": [
                "FMT 2026-04-23: 'Keep all GE16 options open, even quitting PH, DAP advised'",
                "Malay Mail 2024-09-09: 'Johor DAP sees Mahkota by-election as crucial for shaping GE16'",
                "Mutiara Sentinel 2024-11: BN-PH partnership analysis",
                "East Asia Forum 2026-02-08: Chinese voter dissatisfaction with DAP"
            ]
        }
    },
    "unresolved_questions": [
        "Election date: standalone before June 2027 mandatory deadline, vs concurrent with GE16 (RM200m savings cited per East Asia Forum 2026-02-08).",
        "DAP Cabinet status post-12 July 2026 special congress.",
        "Whether MCA/MIC retain BN membership through 2027 (PAS/Tuan Ibrahim pulling them toward PN).",
        "PN's actual ground machinery in Johor — public reporting too thin to estimate ceramah cadence at DUN level (deferred to Agent 2)."
    ]
}

OUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False))
print(f"wrote {OUT}")
