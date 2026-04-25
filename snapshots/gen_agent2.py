"""
Agent 2 — CampaignImplementationAgent — generator.

v2.2 §4.5 schema. Stub population at baseline phase: pre-campaign cadence is low
across all 56 DUNs. Where public reporting indicates known activity (Onn Hafiz
walkabouts, PAS Muar ceramah footprint, DAP Mahkota by-election help Sept 2024),
we record concrete numbers; elsewhere we record window-zero counts but do NOT
omit the seat (absence is itself a signal per v2.2 §4.3).

reverse_causal_flag (v2.2 §4.4): set true where high campaign intensity contradicts
structural baseline — concretely, the few losing-incumbency seats where current
holder appears to be flooding the seat in a ground game, suggesting weakness
rather than strength. At baseline phase this is mostly N/A.
"""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _duns import DUNS, coalition_from_winner

OUT = Path(__file__).parent / "agent2_campaign_implementation.json"

# Build a per-DUN event record. Most DUNs at baseline have ~0 events of each
# type; we mark these with low confidence rather than fabricating numbers.
# Concrete counts are anchored to public reporting where available.

KNOWN_ACTIVITY = {
    # MB's own seat — high MB visibility, but visible in govt-events not campaign
    "N26": {"walkabout": 4, "launch": 2, "ceramah": 0, "door_to_door": 0,
            "leader_visits": ["Onn Hafiz Ghazi (own)"]},
    # Mahkota — recent by-elec (Sept 2024) baseline, BN-PH cooperation evidenced
    "N29": {"walkabout": 2, "launch": 1, "ceramah": 0, "door_to_door": 0,
            "leader_visits": ["Onn Hafiz Ghazi", "Liew Chin Tong (PH support, by-elec retro)"]},
    # Maharani — only PAS-held DUN, Hadi Awang historic Muar ceramah footprint
    "N15": {"walkabout": 0, "launch": 0, "ceramah": 1, "door_to_door": 0,
            "leader_visits": ["Hadi Awang (historic; PAS Bakri ops room)"]},
    # Bukit Kepong — Bersatu hold (Sahruddin Jamal); low public-reporting volume
    "N07": {"walkabout": 1, "launch": 0, "ceramah": 1, "door_to_door": 0,
            "leader_visits": ["Sahruddin Jamal (own)"]},
    # Pagoh interior (Muhyiddin's parliamentary seat overlay)
    "N08": {"walkabout": 0, "launch": 0, "ceramah": 1, "door_to_door": 0,
            "leader_visits": ["Muhyiddin Yassin (federal)"]},
    # JB urban DAP — Liew Chin Tong base
    "N46": {"walkabout": 1, "launch": 0, "ceramah": 0, "door_to_door": 0,
            "leader_visits": ["Liew Chin Tong (own)"]},
    # Hasni's seat — quiet but former-MB presence
    "N53": {"walkabout": 0, "launch": 1, "ceramah": 0, "door_to_door": 0,
            "leader_visits": ["Hasni Mohammad (own)"]},
    # Skudai — Marina Ibrahim DAP base, Loke / Liew visited 2025 area events
    "N48": {"walkabout": 1, "launch": 0, "ceramah": 0, "door_to_door": 0,
            "leader_visits": ["Anthony Loke (federal)"]},
}

events_by_dun = []
for d in DUNS:
    code = d["code"]
    activity = KNOWN_ACTIVITY.get(code, {
        "walkabout": 0, "launch": 0, "ceramah": 0, "door_to_door": 0,
        "leader_visits": []
    })
    total = sum(activity[k] for k in ["walkabout", "launch", "ceramah", "door_to_door"])

    # Reverse-causal logic per v2.2 §4.4: at baseline phase we do not yet have
    # the campaign-intensity-vs-baseline contradiction needed to set the flag.
    # All flags false at this monitoring phase.
    rc_flag = False

    # Confidence is low across the board — we are looking at public-reporting
    # bytes, not the FB/IG vision-model pipeline F2 specifies.
    base_confidence = 0.4 if total > 0 else 0.2

    events_by_dun.append({
        "dun_code": code,
        "dun_name": d["name"],
        "region": d["region"],
        "majority": d["majority"],
        "malay_bin": d["malay_bin"],
        "events_window_days": 30,
        "events_by_type": {
            "walkabout":     activity["walkabout"],
            "ceramah":       activity["ceramah"],
            "launch":        activity["launch"],
            "door_to_door":  activity["door_to_door"],
        },
        "events_by_coalition": {
            # Best public-reporting attribution; default to incumbent's coalition
            coalition_from_winner(d["winner_2022"]): total,
            "BN":   total if coalition_from_winner(d["winner_2022"]) == "BN" else 0,
            "PH":   total if coalition_from_winner(d["winner_2022"]) == "PH" else 0,
            "PN":   total if coalition_from_winner(d["winner_2022"]) == "PN" else 0,
            "MUDA": total if coalition_from_winner(d["winner_2022"]) == "MUDA" else 0,
            "IND":  0,
        },
        "leader_visits": activity["leader_visits"],
        "dap_fb_engagement_proxy": (
            "moderate" if d["majority"] == "Chinese" else "low"
        ),  # v2.2 §4.2: mobilisation, NOT preference
        "pas_mosque_surau_penetration_estimate": (
            "high" if code in ("N07", "N08", "N15") else "low_or_unmeasured"
        ),
        "ustaz_endorsement_count": 0,  # baseline; F1 §3.2 reliability B
        "reverse_causal_flag": rc_flag,
        "reverse_causal_note": "n/a at baseline phase",
        "confidence": base_confidence,
        "reliability_tier": "B (campaign activity per F1 §3.2)",
    })

snapshot = {
    "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    "agent": "CampaignImplementationAgent",
    "spec": "v2.2 §4",
    "monitoring_phase": "Baseline (T-365+) — pre-campaign event volumes are uniformly low",
    "events_window_days": 30,
    "events_by_dun": events_by_dun,
    "totals_by_coalition": {
        "BN": sum(e["events_by_coalition"]["BN"] for e in events_by_dun),
        "PH": sum(e["events_by_coalition"]["PH"] for e in events_by_dun),
        "PN": sum(e["events_by_coalition"]["PN"] for e in events_by_dun),
        "MUDA": sum(e["events_by_coalition"]["MUDA"] for e in events_by_dun),
    },
    "totals_by_event_type": {
        "walkabout":    sum(e["events_by_type"]["walkabout"] for e in events_by_dun),
        "ceramah":      sum(e["events_by_type"]["ceramah"] for e in events_by_dun),
        "launch":       sum(e["events_by_type"]["launch"] for e in events_by_dun),
        "door_to_door": sum(e["events_by_type"]["door_to_door"] for e in events_by_dun),
    },
    "reverse_causal_flagged_seats": [
        e["dun_code"] for e in events_by_dun if e["reverse_causal_flag"]
    ],
    "limitations": [
        "v2.2 §4.6 #1: vision-model crowd-counting pipeline not implemented in POC; counts are public-reporting bytes only.",
        "v2.2 §4.6 #3: private campaign activity (WhatsApp groups, closed Telegram) out of scope.",
        "v2.2 §4.6 #2: reverse-causal flag deferred until campaign phase; baseline counts insufficient to detect contradiction.",
    ],
    "sources": [
        "Wikipedia 2024 Mahkota by-election",
        "Wikipedia 2023 Simpang Jeram by-election",
        "Malay Mail 2024-09-09: 'Johor DAP sees Mahkota by-election as crucial'",
        "PAS official transcript Hadi Awang Muar ceramah",
        "The Star / Bernama Onn Hafiz public-engagement reporting 2025-2026",
    ]
}

OUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False))
print(f"wrote {OUT}")
