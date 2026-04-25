"""
Agent 5 — RoyalSignalsAgent — generator.

v2.2 §7.4 schema. Royal signals at C+ (F1 §3.2: historically powerful but
unpredictable and sparse; treat as event-flag modifier).

Critical context: Sultan Ibrahim is the 17th Yang di-Pertuan Agong (Jan 31, 2024
to Jan 30, 2029). Tunku Ismail (TMJ) is current Regent of Johor in his absence.
Public-reporting volume on Johor-specific royal political signals is therefore
relatively low at this baseline phase — the Sultan operates from Istana Negara
KL primarily, not Istana Bukit Serene.
"""
import datetime as dt
import json
from pathlib import Path

OUT = Path(__file__).parent / "agent5_royal_signals.json"

# Recent royal signals with political_salience scored [0,1]. We only include
# events with public-reporting evidence; no fabrication.

events = [
    {
        "event_id": "RS-2025-09-01",
        "date": "2025-09-11",
        "actor": "Tunku Ismail (TMJ, Regent)",
        "event_type": "policy_endorsement",
        "summary": (
            "Infaq Jumaat programme launched by state govt described as 'inspired by Johor Regent "
            "Tunku Ismail Sultan Ibrahim' — RM1.72m to 132 mosques statewide for Friday food assistance, "
            "open to non-Muslims."
        ),
        "channel": "State assembly speech (MB Onn Hafiz) reported in The Star",
        "political_salience": 0.45,
        "polarity": "pro_BN_state_govt",
        "salience_drivers": [
            "Direct attribution to TMJ, not generic palace endorsement",
            "Programme operationalised through state govt channels (BN-controlled)",
            "Cross-religious framing — counters PN identity-politics framing",
        ],
        "reliability": "B (publicly reported policy attribution)",
        "source": "The Star 2025-09-11 'RM209mil to benefit 1.9 million Johoreans'",
    },
    {
        "event_id": "RS-2024-01-31",
        "date": "2024-01-31",
        "actor": "Sultan Ibrahim",
        "event_type": "ascension_to_Agong",
        "summary": (
            "Sworn in as 17th Yang di-Pertuan Agong, term to 30 Jan 2029. Sultan retains Sultanate "
            "of Johor concurrently. Has criticised parliamentary instability, supported Anwar's "
            "anti-corruption reforms, opposed political polarisation."
        ),
        "channel": "Conference of Rulers / Istana Negara",
        "political_salience": 0.30,
        "polarity": "pro_stability_anti_PN_implicit",
        "salience_drivers": [
            "Sultan's position vs Mahathir (PN-aligned) is well-documented and ongoing",
            "Has called PN-style polarising rhetoric 'enough is enough' (CNA 2023-05-04)",
            "Now operates from KL not JB — direct Johor influence partly mediated through TMJ",
        ],
        "reliability": "A (head-of-state public record)",
        "source": "Wikipedia Ibrahim Iskandar of Johor; SCMP 2023-10-27; Al Jazeera 2023-10-27; Control Risks 2024-02",
    },
    {
        "event_id": "RS-2026-04-15",
        "date": None,  # placeholder — no specific recent Johor-political TMJ statement on file in monitoring window
        "actor": "Tunku Ismail (TMJ)",
        "event_type": "low_signal_window",
        "summary": (
            "No politically-salient TMJ statements specific to PRN Johor surfaced in the 30-day "
            "monitoring window. Royal cadence is sparse by nature (F1 §7.3); this is consistent "
            "with baseline phase. NOTE: classifier set to political_salience=0; do not treat absence "
            "as endorsement."
        ),
        "channel": "n/a",
        "political_salience": 0.0,
        "polarity": "n/a",
        "salience_drivers": [],
        "reliability": "n/a",
        "source": "Negative-evidence finding from Bernama wire scan 2026-03-26 to 2026-04-25",
    },
]

# Bin-weighted cell impact (v2.2 §7 / Methodology §Royal): royal interventions
# move 3-5% of Malay vote historically (F1 §7.3). At this phase, no high-salience
# event in the cap-window — bin impact is null.

bin_impacts = {
    "bin1": {"applicable": False, "estimated_pp_shift": 0.0, "note": "Royal effect minimal in Chinese-majority seats"},
    "bin2": {"applicable": False, "estimated_pp_shift": 0.0, "note": "Effect concentrated in higher Malay-density bins"},
    "bin3": {"applicable": True,  "estimated_pp_shift": 0.0, "note": "Effect would apply if high-salience event lands; none in window"},
    "bin4": {"applicable": True,  "estimated_pp_shift": 0.0, "note": "Effect would apply; none in window"},
    "bin5": {"applicable": True,  "estimated_pp_shift": 0.0, "note": "Effect would apply; none in window. F1 §7.3: 3-5pp historical band, sparse trigger."},
}

snapshot = {
    "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    "agent": "RoyalSignalsAgent",
    "spec": "v2.2 §7",
    "monitoring_phase": "Baseline (T-365+) — sparse royal signal volume is normal",
    "events_window_days": 30,
    "events": events,
    "bin_weighted_cell_impact": bin_impacts,
    "active_high_salience_alert": False,
    "context_notes": [
        "Sultan Ibrahim's elevation to Agong (Jan 2024-Jan 2029) shifts the royal-political axis: federal-level interventions become more salient than state-level for the duration.",
        "TMJ as Regent in Johor is the operational palace voice for state matters.",
        "Both consistently anti-PN posture per Control Risks 2024 analysis ('Sultan Ibrahim and his family are also longstanding and fierce critics of former prime minister Mahathir Mohamad ... who has been working with PN').",
        "Onn Hafiz family lineage (Onn Jaafar / Hussein Onn) gives BN-Johor uniquely strong palace alignment vs PN.",
    ],
    "limitations": [
        "F1 §7.3: 3-5% Malay-vote shift band is historical; cannot predict T-7 to T-14 royal intervention in advance.",
        "v2.2 §7 / Methodology: keyword-heuristic fallback weaker than LLM classifier; LLM classifier itself has no validation set per Gallup audit Finding 1.",
        "No access to palace internal decision-making — all signal detection is post-hoc.",
    ],
    "sources": [
        "The Star 2025-09-11",
        "Wikipedia Ibrahim Iskandar of Johor (fetched 2026-04-25)",
        "SCMP 2023-10-27",
        "Al Jazeera 2023-10-27",
        "Control Risks 'Malaysia's new king: all business' 2024-02-29",
        "ISEAS Perspective 2025-10 (Sultan's role in political stability)",
    ]
}

OUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False))
print(f"wrote {OUT}")
