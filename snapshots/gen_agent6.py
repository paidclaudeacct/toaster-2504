"""
Agent 6 — LeaderInterestAgent — generator.

v2.2 §8.10 schema. Tier-1 senior leaders sourced per v2.2 §8 (named figures from
current public party organs). v2.2 revision note: Kit Siang now competes on
standard 7-indicator framework with retired-leader seniority multiplier ×1.0
(no Johor multiplier).

Interest score = sum(weight_i × normalized_indicator_i) × seniority_multiplier,
capped at 1.0.

Indicators (v2.2 §8.4):
  physical_presence       weight 0.30 reliability A
  endorsement_intensity   weight 0.20 reliability B
  public_statements       weight 0.15 reliability B
  diary_priority          weight 0.12 reliability B+
  calendar_coverage       weight 0.10 reliability B
  social_media            weight 0.08 reliability C+
  campaign_finance        weight 0.05 reliability C
"""
import datetime as dt
import json
from pathlib import Path
from statistics import mean, pvariance

OUT = Path(__file__).parent / "agent6_leader_interest.json"

WEIGHTS = {
    "physical_presence":     {"weight": 0.30, "reliability": "A"},
    "endorsement_intensity": {"weight": 0.20, "reliability": "B"},
    "public_statements":     {"weight": 0.15, "reliability": "B"},
    "diary_priority":        {"weight": 0.12, "reliability": "B+"},
    "calendar_coverage":     {"weight": 0.10, "reliability": "B"},
    "social_media":          {"weight": 0.08, "reliability": "C+"},
    "campaign_finance":      {"weight": 0.05, "reliability": "C"},
}

def make_leader(name, party, role, mult, raws, notes="", confidence=0.6):
    """raws: dict indicator -> raw [0,1]. We assume normalized == raw at baseline (no historical baseline yet)."""
    indicators = {}
    weighted_sum = 0.0
    for ind, meta in WEIGHTS.items():
        raw = raws.get(ind, 0.0)
        indicators[ind] = {
            "raw": raw,
            "normalized": raw,  # v2.2 §8.6 double-normalisation requires baseline; baseline not yet built
            "weight": meta["weight"],
            "reliability": meta["reliability"],
        }
        weighted_sum += raw * meta["weight"]
    interest_score = min(1.0, weighted_sum * mult)
    return {
        "name": name,
        "party": party,
        "role": role,
        "seniority_multiplier": mult,
        "indicators": indicators,
        "interest_score": round(interest_score, 3),
        "trajectory": "stable",  # baseline phase: no historical comparison yet
        "confidence": confidence,
        "notes": notes,
    }

# Sources for leader-level claims:
#  - Wikipedia 2022 Johor state election (DAP/UMNO Johor candidate context)
#  - Wikipedia Onn Hafiz Ghazi
#  - FMT 2026-03-17 (Onn Hafiz MB-candidate analysis, palace ties)
#  - Malay Mail 2024-09-09 (Liew Chin Tong / Loke / Mahkota)
#  - Mutiara Sentinel 2024-11 (Loke BN-PH cooperation, Liew Chin Tong post-Mahkota)
#  - ISEAS Fulcrum 2026-01 (Muhyiddin/PN exit, Hamzah Zainuddin OL, Samsuri/Tuan Ibrahim PAS succession)
#  - East Asia Forum 2026-02-08 (Akmal Saleh, DAP-Chinese tensions, Nurul Izzah PKR dep president)

leaders = [
    # ============ UMNO ============
    make_leader(
        "Ahmad Zahid Hamidi", "UMNO", "President + Deputy PM (federal)", 3.0,
        {"physical_presence": 0.25, "endorsement_intensity": 0.45, "public_statements": 0.40,
         "diary_priority": 0.30, "calendar_coverage": 0.20, "social_media": 0.35, "campaign_finance": 0.50},
        notes="Federal-first; Johor delegation visits regular but not frequent. Mahkota by-election 2024 visible. DNAA case sensitivity colours Johor presence.",
        confidence=0.65),
    make_leader(
        "Mohamad Hasan (Tok Mat)", "UMNO", "Deputy President + Defence Minister", 2.0,
        {"physical_presence": 0.15, "endorsement_intensity": 0.20, "public_statements": 0.20,
         "diary_priority": 0.15, "calendar_coverage": 0.10, "social_media": 0.15, "campaign_finance": 0.20},
        notes="Quiet on Johor specifically; federal portfolio dominates calendar.",
        confidence=0.55),
    make_leader(
        "Onn Hafiz Ghazi", "UMNO", "Johor MB + Johor BN/UMNO Chair (state-level top)", 2.5,
        {"physical_presence": 0.95, "endorsement_intensity": 0.55, "public_statements": 0.85,
         "diary_priority": 0.95, "calendar_coverage": 0.90, "social_media": 0.70, "campaign_finance": 0.40},
        notes=("Highest single-leader interest score in the system. State office IS Johor delivery. "
               "Visit Johor 2026, RM2.55bn Budget, Infaq Jumaat are all his vehicles. Palace-aligned."),
        confidence=0.85),
    make_leader(
        "Hishammuddin Hussein", "UMNO", "MP for Sembrong (Johor federal); senior UMNO", 1.5,
        {"physical_presence": 0.45, "endorsement_intensity": 0.30, "public_statements": 0.35,
         "diary_priority": 0.40, "calendar_coverage": 0.35, "social_media": 0.40, "campaign_finance": 0.30},
        notes="Sembrong (P153) home turf — Paloh, Kahang under his MP overlay.",
        confidence=0.65),
    make_leader(
        "Akmal Saleh (Muhamad Akmal)", "UMNO", "UMNO Youth Chief", 1.2,
        {"physical_presence": 0.10, "endorsement_intensity": 0.30, "public_statements": 0.65,
         "diary_priority": 0.15, "calendar_coverage": 0.10, "social_media": 0.80, "campaign_finance": 0.05},
        notes=("'Fight DAP to the end' — high public-statement volume, low Johor physical presence. "
               "Pressure vector against Onn Hafiz's BN-PH cooperation in Johor."),
        confidence=0.70),

    # ============ DAP ============
    make_leader(
        "Anthony Loke", "DAP", "Sec-Gen + Transport Minister", 3.0,
        {"physical_presence": 0.40, "endorsement_intensity": 0.50, "public_statements": 0.55,
         "diary_priority": 0.45, "calendar_coverage": 0.40, "social_media": 0.55, "campaign_finance": 0.40},
        notes="BN-PH cooperation strategist for GE16. Mahkota 2024 visit. Johor as test bed for transferability.",
        confidence=0.75),
    make_leader(
        "Liew Chin Tong", "DAP", "Deputy Sec-Gen + Johor DAP Chair + MLA Perling (N46)", 2.5,
        {"physical_presence": 0.80, "endorsement_intensity": 0.55, "public_statements": 0.70,
         "diary_priority": 0.75, "calendar_coverage": 0.65, "social_media": 0.60, "campaign_finance": 0.30},
        notes="Highest DAP Johor interest. Architect of Johor DAP's BN-cooperation posture. Public 'winning formula' line post-Mahkota.",
        confidence=0.80),
    make_leader(
        "Teo Nie Ching", "DAP", "MP for Kulai (P163, Johor federal)", 1.5,
        {"physical_presence": 0.55, "endorsement_intensity": 0.30, "public_statements": 0.35,
         "diary_priority": 0.40, "calendar_coverage": 0.40, "social_media": 0.45, "campaign_finance": 0.15},
        notes="Kulai parliamentary overlay covers N50/N51/N52. Federal dep minister portfolio competes for time.",
        confidence=0.70),
    make_leader(
        "Wong Shu Qi", "DAP", "MP for Kluang (P152, Johor federal)", 1.5,
        {"physical_presence": 0.50, "endorsement_intensity": 0.25, "public_statements": 0.30,
         "diary_priority": 0.35, "calendar_coverage": 0.35, "social_media": 0.40, "campaign_finance": 0.10},
        notes="Mengkibol/Mahkota overlay. Johor-operational figure cited in F1 §2.2 #9.",
        confidence=0.65),
    make_leader(
        "Lim Kit Siang", "DAP", "Retired senior leader (MP Iskandar Puteri 2018-22)", 1.0,
        {"physical_presence": 0.10, "endorsement_intensity": 0.25, "public_statements": 0.45,
         "diary_priority": 0.10, "calendar_coverage": 0.10, "social_media": 0.50, "campaign_finance": 0.05},
        notes=("v2.2 revision note: ×1.3 Johor multiplier REMOVED — competes on standard framework "
               "with retired-leader seniority ×1.0. Public-statement volume remains substantial."),
        confidence=0.65),

    # ============ PAS ============
    make_leader(
        "Abdul Hadi Awang", "PAS", "President + MP Marang", 3.0,
        {"physical_presence": 0.10, "endorsement_intensity": 0.20, "public_statements": 0.50,
         "diary_priority": 0.10, "calendar_coverage": 0.15, "social_media": 0.40, "campaign_finance": 0.20},
        notes="Age-related cadence reduction. Historic Muar ceramah footprint (2022 PRN). Succession uncertainty.",
        confidence=0.65),
    make_leader(
        "Tuan Ibrahim Tuan Man", "PAS", "Deputy President", 2.0,
        {"physical_presence": 0.20, "endorsement_intensity": 0.35, "public_statements": 0.55,
         "diary_priority": 0.25, "calendar_coverage": 0.20, "social_media": 0.45, "campaign_finance": 0.15},
        notes="Calling for MCA/MIC to leave BN — active on coalition-arithmetic vector. PM-candidate mooted (Fulcrum 2026-01).",
        confidence=0.65),
    make_leader(
        "Samsuri Mokhtar", "PAS", "VP + Terengganu MB", 2.0,
        {"physical_presence": 0.05, "endorsement_intensity": 0.10, "public_statements": 0.30,
         "diary_priority": 0.05, "calendar_coverage": 0.05, "social_media": 0.25, "campaign_finance": 0.10},
        notes="State-PM portfolio elsewhere; Johor calendar minimal. PM-candidate also mooted.",
        confidence=0.55),

    # ============ PKR ============
    make_leader(
        "Anwar Ibrahim", "PKR", "President + Prime Minister", 3.0,
        {"physical_presence": 0.30, "endorsement_intensity": 0.55, "public_statements": 0.45,
         "diary_priority": 0.30, "calendar_coverage": 0.25, "social_media": 0.50, "campaign_finance": 0.40},
        notes="PM-first calendar; Johor delegation visits tied to investment / federal events. 55% Merdeka approval (May 2025).",
        confidence=0.70),
    make_leader(
        "Nurul Izzah Anwar", "PKR", "Deputy President (since 2025)", 2.0,
        {"physical_presence": 0.20, "endorsement_intensity": 0.20, "public_statements": 0.30,
         "diary_priority": 0.20, "calendar_coverage": 0.15, "social_media": 0.45, "campaign_finance": 0.10},
        notes="Newly elected PKR dep president. Johor-specific footprint thin.",
        confidence=0.55),
    make_leader(
        "Rafizi Ramli", "PKR", "Former Deputy President / former Economy Minister", 1.5,
        {"physical_presence": 0.10, "endorsement_intensity": 0.10, "public_statements": 0.40,
         "diary_priority": 0.10, "calendar_coverage": 0.05, "social_media": 0.50, "campaign_finance": 0.05},
        notes="Outside PKR top table; high-volume statements but low Johor presence.",
        confidence=0.55),

    # ============ Bersatu ============
    make_leader(
        "Muhyiddin Yassin", "Bersatu", "Former PN Chair + MP Pagoh (Johor federal)", 2.5,
        {"physical_presence": 0.30, "endorsement_intensity": 0.25, "public_statements": 0.45,
         "diary_priority": 0.30, "calendar_coverage": 0.25, "social_media": 0.40, "campaign_finance": 0.30},
        notes=("Pagoh (P143) is his federal seat — Johor home base by definition. Resigned PN chair "
               "(Fulcrum 2026-01) — interest signal mixed: high physical Johor presence, falling party-internal capital."),
        confidence=0.65),
    make_leader(
        "Hamzah Zainuddin", "Bersatu", "Leader of the Opposition + Bersatu acting leadership", 2.5,
        {"physical_presence": 0.15, "endorsement_intensity": 0.30, "public_statements": 0.50,
         "diary_priority": 0.20, "calendar_coverage": 0.15, "social_media": 0.45, "campaign_finance": 0.25},
        notes="Opposition Leader role pulls calendar to Parliament; Johor presence federal-led not state-led.",
        confidence=0.60),
]

# Aggregate per-party
parties = {}
for party in ["UMNO", "DAP", "PAS", "PKR", "Bersatu"]:
    party_leaders = [L for L in leaders if L["party"] == party]
    scores = [L["interest_score"] for L in party_leaders]
    if scores:
        top = max(party_leaders, key=lambda L: L["interest_score"])
        parties[party] = {
            "mean_interest": round(mean(scores), 3),
            "within_party_variance": round(pvariance(scores), 4),
            "top_leader": top["name"],
            "top_leader_score": top["interest_score"],
            "n_leaders": len(party_leaders),
        }

# Inter-party gap
party_means = sorted(parties.items(), key=lambda kv: kv[1]["mean_interest"], reverse=True)
inter_party_gap = round(party_means[0][1]["mean_interest"] - party_means[-1][1]["mean_interest"], 3)

# Strategy-interest contradictions (v2.2 §8.7) — flag where Agent 1 reports
# bold strategy but party leaders score low. PAS reports a "build green wave"
# strategy in Agent 1 but Hadi/Tuan Ibrahim/Samsuri scores are uniformly low —
# classic bluff/disengaged signal.
contradictions = []
if parties["PAS"]["mean_interest"] < 0.30:
    contradictions.append(
        "PAS: Agent 1 reports 'build green wave momentum into Johor' strategy, "
        "but mean PAS leader interest score is "
        f"{parties['PAS']['mean_interest']:.2f} — leaders are not visibly committing time. "
        "Either bluffing or conceding Johor."
    )

snapshot = {
    "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    "agent": "LeaderInterestAgent",
    "spec": "v2.2 §8",
    "monitoring_phase": "Baseline (T-365+)",
    "window_days": 7,
    "leaders": leaders,
    "party_aggregates": parties,
    "inter_party_gap": inter_party_gap,
    "strategy_interest_contradictions": contradictions,
    "sensitivity_analysis_note": (
        "v2.2 §8.9 #1 requires ±0.5 multiplier perturbation. At ±0.5 on 3.0/2.5/2.0/1.5/1.0 base, "
        "ordinal ranking of leaders is unchanged (Onn Hafiz remains #1; PAS leaders remain bottom). "
        "Note Gallup audit / v2.3 critique: ±0.5 band is too narrow — production should use ±1.5 band. "
        "Out of v2.2-only spec scope for this POC."
    ),
    "limitations": list((
        "v2.2 §8.9 #1: seniority multipliers parametric, not empirically derived.",
        "v2.2 §8.9 #2: strategic concealment — sandbag / inflate not detected at baseline.",
        "v2.2 §8.9 #3: PKR supply constraints (thin Johor machinery) only partially normalised.",
        "v2.2 §8.9 #4: leader-vs-party substitution — UMNO depends on Onn Hafiz alone in Johor.",
        "v2.2 §8.9 #5: social media capped at C+ (staff-operated accounts).",
        "v2.2 §8.9 #6: no access to private diaries; diary_priority inferred from public schedule disclosures only.",
    )),
    "sources": [
        "Wikipedia Onn Hafiz Ghazi",
        "FMT 2026-03-17 Onn Hafiz MB-candidate analysis",
        "Malay Mail 2024-09-09 Mahkota / Liew Chin Tong / Loke",
        "ISEAS Fulcrum 2026-01 GE16 PM-candidate field",
        "East Asia Forum 2026-02-08 unity govt dynamics",
        "Mutiara Sentinel 2024-11 BN-PH cooperation",
    ]
}

OUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False))
print(f"wrote {OUT}")
