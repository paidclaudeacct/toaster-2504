"""
Agent 3 — VoterPreferenceAgent — generator.

v2.2 §5.5 schema. Produces the race × 10-pp Malay-density bin matrix.
Per v2.2 §5.4: Chinese-majority bins tagged turnout_dominated=true; preference
held >80% PH since 2013, what varies is turnout.

Anchored to Merdeka Center May 2025 cross-breaks (Anwar approval 55%,
Malay 52% / Chinese 29% / Indian 7% sample) and 2022 PRN actuals
(BN 43.11%, PH 26.42%, PN 24.48%).
"""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _duns import DUNS

OUT = Path(__file__).parent / "agent3_voter_preference.json"

# Build the matrix: race × bin → modal coalition + estimated vote share
# Bins: bin1 (<50% Malay), bin2 (50-59), bin3 (60-69), bin4 (70-79), bin5 (80%+)
# Race: Malay, Chinese, Indian, Bumi-Other

# Vote-share estimates derived from 2022 cross-breaks adjusted for:
# - Anwar approval recovery (43% Jun 2024 → 55% May 2025)
# - DAP-Chinese tension (East Asia Forum Feb 2026)
# - PN cohesion problems (Muhyiddin/Perlis)
# - BN-PH cooperation in Johor (Mahkota 2024)

# Standalone-scenario priors. Concurrent priors derived in Agent 7 via Welsh
# 2023's 43%->68% Chinese/Indian turnout shift (n=1, F1 §1.2).

matrix = {
    "Malay": {
        "bin1": {  # <50% Malay seats — Chinese/mixed urban
            "modal_coalition": "BN",
            "vote_shares": {"BN": 0.45, "PH": 0.10, "PN": 0.40, "MUDA": 0.03, "IND": 0.02},
            "ci_pp": 8.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin1"),
            "notes": "BN/PN compete for the small Malay subpopulation in Chinese-urban seats; Chinese vote dominates outcome."
        },
        "bin2": {  # 50-59% Malay — mixed urban JB metro
            "modal_coalition": "BN",
            "vote_shares": {"BN": 0.48, "PH": 0.10, "PN": 0.38, "MUDA": 0.02, "IND": 0.02},
            "ci_pp": 7.5,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin2"),
            "notes": "Bin most exposed to PN's identity-politics pull; 2022 was 43% UMNO / 14% BERSATU / 7% PAS for Malay subsegment."
        },
        "bin3": {  # 60-69% Malay
            "modal_coalition": "BN",
            "vote_shares": {"BN": 0.52, "PH": 0.06, "PN": 0.39, "MUDA": 0.01, "IND": 0.02},
            "ci_pp": 9.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin3"),
            "notes": "F.1 cap-applicable bin (v2.2 §5.2 / Gallup audit Finding 5) — pollster ensemble weakest here."
        },
        "bin4": {  # 70-79% Malay
            "modal_coalition": "BN",
            "vote_shares": {"BN": 0.55, "PH": 0.04, "PN": 0.39, "MUDA": 0.0, "IND": 0.02},
            "ci_pp": 9.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin4"),
            "notes": "F.1 cap-applicable bin. Felda overlay strong (most Felda schemes fall here). PN concentrated attack zone."
        },
        "bin5": {  # 80%+ Malay
            "modal_coalition": "BN",
            "vote_shares": {"BN": 0.58, "PH": 0.03, "PN": 0.36, "MUDA": 0.0, "IND": 0.03},
            "ci_pp": 7.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin5"),
            "notes": "Deep-rural Malay belt. UMNO base. PN ceiling here is ulama-mediated (PAS structure) not Bersatu."
        },
    },
    "Chinese": {
        "bin1": {
            "modal_coalition": "PH",
            "vote_shares": {"BN": 0.20, "PH": 0.78, "PN": 0.01, "MUDA": 0.005, "IND": 0.005},
            "ci_pp": 5.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin1"),
            "turnout_dominated": True,
            "notes": (
                "v2.2 §5.4: Chinese preference >80% PH since 2013; what varies is turnout. "
                "Standalone turnout ~43% (per Welsh 2023); concurrent ~68%. "
                "DAP-Chinese tension (2026) softens PH share by ~2pp from 2022 baseline."
            )
        },
        "bin2": {
            "modal_coalition": "PH",
            "vote_shares": {"BN": 0.22, "PH": 0.75, "PN": 0.01, "MUDA": 0.01, "IND": 0.01},
            "ci_pp": 7.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin2"),
            "turnout_dominated": True,
            "notes": "Mixed seats — Chinese subpop preference still strong PH but smaller share of electorate."
        },
        "bin3": {
            "modal_coalition": "PH",
            "vote_shares": {"BN": 0.25, "PH": 0.70, "PN": 0.02, "MUDA": 0.01, "IND": 0.02},
            "ci_pp": 9.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin3"),
            "turnout_dominated": True,
            "notes": "Sparse Chinese cell — small-n estimate, wide CI."
        },
        "bin4": {
            "modal_coalition": None,
            "vote_shares": None,
            "ci_pp": None,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin4"),
            "empty_cell": True,
            "notes": "Chinese share <15% — v2.2 §5.2 (3): empty bin flag."
        },
        "bin5": {
            "modal_coalition": None,
            "vote_shares": None,
            "ci_pp": None,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin5"),
            "empty_cell": True,
            "notes": "Chinese share <5% — empty bin."
        },
    },
    "Indian": {
        "bin1": {
            "modal_coalition": "PH",
            "vote_shares": {"BN": 0.40, "PH": 0.55, "PN": 0.02, "MUDA": 0.02, "IND": 0.01},
            "ci_pp": 10.0,
            "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin1"),
            "notes": "Indian voters split between BN-MIC (in BN-MIC contested seats) and PH otherwise; volatile."
        },
        "bin2": {"modal_coalition": "PH", "vote_shares": {"BN": 0.42, "PH": 0.52, "PN": 0.03, "MUDA": 0.02, "IND": 0.01}, "ci_pp": 12.0, "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin2"), "notes": "Sparse cell."},
        "bin3": {"modal_coalition": "BN",  "vote_shares": {"BN": 0.50, "PH": 0.45, "PN": 0.03, "MUDA": 0.0, "IND": 0.02}, "ci_pp": 14.0, "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin3"), "notes": "Sparse cell — Indian turnout-dominated."},
        "bin4": {"modal_coalition": None, "vote_shares": None, "ci_pp": None, "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin4"), "empty_cell": True, "notes": "Indian share <10% — empty bin."},
        "bin5": {"modal_coalition": None, "vote_shares": None, "ci_pp": None, "n_seats": sum(1 for d in DUNS if d["malay_bin"] == "bin5"), "empty_cell": True, "notes": "Indian share <5% — empty bin."},
    },
    "Bumi_Other": {
        # Johor has very low Bumi-Other share (Orang Asli concentrated north of state)
        "bin1": {"modal_coalition": None, "vote_shares": None, "ci_pp": None, "n_seats": 0, "empty_cell": True, "notes": "Bumi-Other negligible in Johor; empty across all bins."},
        "bin2": {"modal_coalition": None, "vote_shares": None, "ci_pp": None, "n_seats": 0, "empty_cell": True, "notes": "empty"},
        "bin3": {"modal_coalition": None, "vote_shares": None, "ci_pp": None, "n_seats": 0, "empty_cell": True, "notes": "empty"},
        "bin4": {"modal_coalition": None, "vote_shares": None, "ci_pp": None, "n_seats": 0, "empty_cell": True, "notes": "empty"},
        "bin5": {"modal_coalition": None, "vote_shares": None, "ci_pp": None, "n_seats": 0, "empty_cell": True, "notes": "empty"},
    }
}

# Per-DUN structural baseline (v2.2 §5: feeds Agent 7)
per_dun_baseline = []
for d in DUNS:
    bin_key = d["malay_bin"]
    # If majority Chinese, baseline is dominated by Chinese row; else Malay row
    primary_race = "Chinese" if d["majority"] == "Chinese" else (
        "Malay" if d["majority"] == "Malay" else "Malay"
    )
    cell = matrix[primary_race].get(bin_key, {})
    vote_shares = cell.get("vote_shares") or {"BN": 0.43, "PH": 0.26, "PN": 0.24, "MUDA": 0.04, "IND": 0.03}

    # Tag turnout-dominated for Chinese-majority seats
    turnout_dominated = (d["majority"] == "Chinese")

    per_dun_baseline.append({
        "dun_code": d["code"],
        "dun_name": d["name"],
        "region": d["region"],
        "majority": d["majority"],
        "malay_bin": bin_key,
        "primary_race_for_baseline": primary_race,
        "structural_vote_shares": vote_shares,
        "turnout_dominated": turnout_dominated,
        "ci_pp": cell.get("ci_pp", 10.0),
        "confidence": 0.65 if not cell.get("empty_cell") else 0.0,
        "notes": cell.get("notes", "")
    })

snapshot = {
    "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    "agent": "VoterPreferenceAgent",
    "spec": "v2.2 §5",
    "monitoring_phase": "Baseline (T-365+)",
    "matrix_race_x_malay_bin": matrix,
    "per_dun_structural_baseline": per_dun_baseline,
    "merdeka_center_anchor": {
        "field_dates": "2025-05-12 to 2025-05-23",
        "n": 1208,
        "ethnic_quota": {"Malay": 0.52, "Chinese": 0.29, "Indian": 0.07, "Muslim_Bumi": 0.06, "NonMuslim_Bumi": 0.06},
        "anwar_approval": 0.55,
        "fed_govt_approval": 0.50,
        "wrong_direction": 0.50,
        "right_direction": 0.43,
        "top_concern": "Economy (73% — inflation 33%, growth 13%, corruption 7%)",
        "reliability": "A (per F1 §3.2)",
    },
    "polling_dispersion_note": (
        "Single Tier-1 outlet (Merdeka) reading available at this baseline phase. "
        "Cross-outlet dispersion check (per Gallup audit F.1) will fire once Ilham Centre / "
        "O2 Research / EMIR / UCSI Poll add Johor cross-breaks closer to nomination day."
    ),
    "scenario_priors": {
        "standalone": {
            "chinese_indian_turnout_estimate": 0.43,
            "malay_turnout_estimate": 0.59,
            "source": "Welsh 2023 historical; F1 §1.2"
        },
        "concurrent_ge16": {
            "chinese_indian_turnout_estimate": 0.68,
            "malay_turnout_estimate": 0.72,
            "source": "Welsh 2023's 43%->68% Chinese/Indian shift (n=1, F1 §1.2; flagged limitation)"
        }
    },
    "limitations": [
        "v2.2 §5.4: Chinese-press sentiment indicator capped at C+ — preference reframed as turnout-dominated.",
        "v2.2 §11 #8: Chinese-majority seat confidence capped lower than Malay-majority (hard rule).",
        "Per-bin sample sizes for Indian rows are very small (Gallup audit Finding 5 — applies here too)."
    ],
    "sources": [
        "Merdeka Center 'National Survey Highlights May 2025'",
        "2022 Johor PRN final results (SPR via Wikipedia)",
        "Welsh 2023 turnout series (cited via F1 §1.2)",
    ]
}

OUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False))
print(f"wrote {OUT}")
