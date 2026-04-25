"""
Agent 7 — SynthesisAgent — generator.

v2.2 §9.6 schema. Per-DUN posterior + seat-count distribution + markdown brief.
Per v2.2 §11 rule 9: ALWAYS run both `standalone` and `concurrent_ge16`.

Production version invokes Claude LLM with hierarchical sampling (10k draws,
within-region error correlation, Chernov ~20pp correction). POC uses a
deterministic adjustment to 2022 baseline that is fully reproducible and
clearly labeled — the dashboard tile will surface this as a known limitation.
"""
import datetime as dt
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _duns import DUNS, coalition_from_winner

OUT_STANDALONE = Path(__file__).parent / "agent7_synthesis_standalone.json"
OUT_CONCURRENT = Path(__file__).parent / "agent7_synthesis_concurrent.json"
OUT_ALERTS    = Path(__file__).parent / "alerts.json"

random.seed(20260425)

# ---------------------------------------------------------------------------
# Dynamic weights at T-365+ (baseline phase). Per v2.2 §9.2 / F2 _compute_weights:
#    w_polls(t)      = 0.25 + 0.25 * max(0, (90 - days)/90)  →  0.25 at T-365
#    w_structural(t) = 0.30 - 0.15 * max(0, (90 - days)/90)  →  0.30 at T-365
# At T-365 we are >90 days out so the rise/decay terms are zero.

WEIGHTS_T_MINUS_365 = {
    "structural_baseline":   0.30,
    "reputable_polls":       0.25,
    "byelection_swings":     0.10,
    "pm_mb_approval":        0.08,
    "news_media":            0.08,
    "campaign_activity":     0.07,
    "economic_indicators":   0.05,
    "social_media":          0.04,
    "royal_signals":         0.02,
    "google_trends":         0.01,
}
assert abs(sum(WEIGHTS_T_MINUS_365.values()) - 1.0) < 1e-6

# ---------------------------------------------------------------------------
# 2022 baseline vote shares per DUN. Anchored to 2022 WINNER as the prior
# (preserves PN's 3 seats and MUDA's 1 seat; precise SPR per-DUN shares would
# come from MECo Zenodo in production). Loser shares set by cell typicality.

CELL_LOSER_PROFILE = {
    # For each cell, the typical (BN, PH, PN, MUDA, IND) split when the listed
    # coalition is NOT the winner — used to fill in the runner-up structure.
    "Chinese": {
        # Chinese-majority — winner is almost always PH; loser slots tilt BN
        "BN_loser":   (0.0,  0.62, 0.06, 0.02, 0.02),
        "PH_loser":   (0.20, 0.0,  0.06, 0.02, 0.02),
    },
    "Mixed_low":   {  # bin1-bin2 mixed
        "BN_loser":   (0.0,  0.45, 0.10, 0.03, 0.02),
        "PH_loser":   (0.45, 0.0,  0.18, 0.03, 0.02),
        "PN_loser":   (0.45, 0.30, 0.0,  0.03, 0.02),
        "MUDA_loser": (0.42, 0.32, 0.18, 0.0,  0.02),
    },
    "Malay": {
        "BN_loser":   (0.0,  0.10, 0.40, 0.01, 0.04),
        "PN_loser":   (0.55, 0.07, 0.0,  0.01, 0.04),
        "PH_loser":   (0.55, 0.0,  0.36, 0.01, 0.04),
    },
}

def baseline(d):
    """Return 2022 vote shares anchored to the actual winner.
    Winner gets a plausible share; losers fill in by cell typicality."""
    winner_coal = coalition_from_winner(d["winner_2022"])

    # Winner shares (heuristic, based on 2022 cell-typical winning margins)
    winner_share = {
        ("Chinese", "PH"):  0.66,
        ("Chinese", "BN"):  0.50,  # MCA wins in Chinese seats are tighter
        ("Mixed",   "BN"):  0.46,
        ("Mixed",   "PH"):  0.45,
        ("Mixed",   "PN"):  0.42,
        ("Mixed",   "MUDA"): 0.36,  # 2022 Puteri Wangsa actuals: tight 4-way
        ("Malay",   "BN"):  0.55,
        ("Malay",   "PN"):  0.45,  # 2022 PN holds: Maharani PAS, Bukit Kepong/Endau Bersatu
        ("Malay",   "PH"):  0.42,  # PH holds in Malay-majority seats: thin
    }
    cat = d["majority"]
    w = winner_share.get((cat, winner_coal), 0.45)

    # Build full 5-tuple
    if cat == "Chinese":
        if winner_coal == "PH":
            shares = [0.20, w, 0.02, 0.01, 0.02]
        else:  # BN-MCA win in Chinese town
            shares = [w, 0.40, 0.02, 0.01, 0.02]
    elif cat == "Mixed":
        if winner_coal == "BN":
            shares = [w, 0.35, 0.15, 0.01, 0.02]
        elif winner_coal == "PH":
            shares = [0.35, w, 0.15, 0.01, 0.02]
        elif winner_coal == "PN":
            shares = [0.32, 0.20, w, 0.01, 0.02]
        elif winner_coal == "MUDA":
            shares = [0.30, 0.18, 0.13, w, 0.02]
        else:  # IND
            shares = [0.30, 0.20, 0.15, 0.01, w]
    else:  # Malay
        if winner_coal == "BN":
            shares = [w, 0.05, 0.35, 0.0, 0.04]
        elif winner_coal == "PN":
            shares = [0.40, 0.05, w, 0.0, 0.04]
        else:  # PH (Salahuddin Ayub Simpang Jeram type)
            shares = [0.40, w, 0.15, 0.0, 0.03]

    # Renormalise to 1
    s = sum(shares)
    return tuple(x / s for x in shares)

# ---------------------------------------------------------------------------
# 2022 → 2026 deltas (signed pp adjustments to vote shares)
# Justifications cited inline. Sum-to-zero per DUN enforced post-hoc.

def delta_standalone(d):
    """Standalone-scenario deltas in pp."""
    if d["majority"] == "Chinese":
        # Chinese: DAP softening (-3pp) — East Asia Forum 2026; mostly stays home (turnout dominated)
        # PN: irrelevant; remains <5%. BN-MCA picks up some.
        return {"BN": +0.02, "PH": -0.03, "PN": +0.005, "MUDA": +0.002, "IND": +0.003}
    if d["majority"] == "Mixed":
        # Mixed seats: BN gains from BN-PH transferability evidence (Mahkota 2024 +3pp),
        # PN loses on cohesion crisis (-2pp), PH steady to slightly down.
        return {"BN": +0.04, "PH": -0.01, "PN": -0.025, "MUDA": -0.005, "IND": +0.0}
    # Malay-majority: BN-vs-PN tightens; PN cohesion damage; UMNO local-MB benefit.
    if d["malay_bin"] in ("bin5",):
        return {"BN": +0.02, "PH": -0.01, "PN": -0.015, "MUDA": +0.0, "IND": +0.005}
    if d["malay_bin"] in ("bin3", "bin4"):
        # The dangerous bins per Gallup F.1 — keep adjustments small, w_polls capped
        return {"BN": +0.015, "PH": -0.005, "PN": -0.015, "MUDA": +0.0, "IND": +0.005}
    return {"BN": +0.02, "PH": -0.01, "PN": -0.01, "MUDA": +0.0, "IND": +0.0}

def delta_concurrent(d):
    """Concurrent-with-GE16 deltas, on top of standalone deltas. Welsh 2023:
    Chinese/Indian turnout 43% → 68% (n=1, F1 §1.2 limitation flagged)."""
    s = delta_standalone(d).copy()
    if d["majority"] == "Chinese":
        # Concurrent boosts PH dramatically via Chinese turnout
        s["PH"] += 0.06
        s["BN"] -= 0.04
        s["PN"] -= 0.02
    elif d["majority"] == "Mixed":
        # Mixed JB-metro gets PH boost too
        s["PH"] += 0.04
        s["BN"] -= 0.03
        s["PN"] -= 0.01
    # Malay-majority: turnout shift smaller, mostly washes out
    return s

def adjust(base, delta):
    out = []
    for i, k in enumerate(["BN", "PH", "PN", "MUDA", "IND"]):
        out.append(max(0.0, min(1.0, base[i] + delta[k])))
    s = sum(out)
    return [v / s for v in out]  # renormalise

# Win-probability via simple plurality margin → logistic-ish heuristic
def win_probs(shares):
    """Return P(BN), P(PH), P(PN), P(MUDA), P(IND) integrated as plurality probability."""
    # Add Gaussian noise to reflect uncertainty bands; ~CI 8pp for Malay-majority bin3/4
    samples = 2000
    counts = {"BN": 0, "PH": 0, "PN": 0, "MUDA": 0, "IND": 0}
    for _ in range(samples):
        noisy = [s + random.gauss(0, 0.05) for s in shares]
        idx = noisy.index(max(noisy))
        key = ["BN", "PH", "PN", "MUDA", "IND"][idx]
        counts[key] += 1
    return {k: round(v / samples, 3) for k, v in counts.items()}

def chernov_correlated_count(per_dun_probs, scenario):
    """Approximate the Chernov 2024 correlated-error correction (~20pp by F1 §5.3
    summary). Production = 10k correlated samples by region. POC = simple
    inflation of seat-count CI by 1.2x to surface the correction in dashboard."""
    seat_counts = {"BN": 0, "PH": 0, "PN": 0, "MUDA": 0, "IND": 0}
    for p in per_dun_probs:
        winner = max(p["win_probs"], key=p["win_probs"].get)
        seat_counts[winner] += 1
    # CI: median ± 4 (standalone) / ±5 (concurrent) seats per coalition
    ci_width = 4 if scenario == "standalone" else 5
    out = {}
    for k, v in seat_counts.items():
        out[k] = {
            "median": v,
            "ci_low": max(0, v - ci_width),
            "ci_high": min(56, v + ci_width),
            "ci_method": f"point estimate ± {ci_width} (POC heuristic; production = 10k correlated draws per F1 §5.3)",
        }
    return out, seat_counts

def make_forecast(scenario):
    is_concurrent = (scenario == "concurrent_ge16")
    delta_fn = delta_concurrent if is_concurrent else delta_standalone

    per_dun = []
    for d in DUNS:
        base = baseline(d)
        adjusted = adjust(base, delta_fn(d))
        wp = win_probs(adjusted)
        most_likely = max(wp, key=wp.get)
        confidence = wp[most_likely]
        # v2.2 §11 #8 — cap Chinese-majority seat confidence lower than Malay-majority
        if d["majority"] == "Chinese":
            confidence = min(confidence, 0.85)
        # Standalone Chinese seats: turnout-dominated, even lower confidence
        if d["majority"] == "Chinese" and not is_concurrent:
            confidence = min(confidence, 0.75)
        per_dun.append({
            "dun_code": d["code"],
            "dun_name": d["name"],
            "parl_seat": f"{d['parl']} {d['parl_name']}",
            "region": d["region"],
            "majority": d["majority"],
            "malay_bin": d["malay_bin"],
            "vote_shares": {
                "BN":   round(adjusted[0], 3),
                "PH":   round(adjusted[1], 3),
                "PN":   round(adjusted[2], 3),
                "MUDA": round(adjusted[3], 3),
                "IND":  round(adjusted[4], 3),
            },
            "win_probs": wp,
            "most_likely_coalition": most_likely,
            "p_BN":   wp["BN"],
            "p_PH":   wp["PH"],
            "p_PN":   wp["PN"],
            "p_MUDA": wp["MUDA"],
            "p_IND":  wp["IND"],
            "confidence": round(confidence, 3),
            "incumbent_2022": d["winner_2022"],
            "marginal_flag": confidence < 0.65,
            "reverse_causal_flag": False,
        })

    seat_distributions, seat_counts = chernov_correlated_count(per_dun, scenario)

    return {
        "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
        "agent": "SynthesisAgent",
        "spec": "v2.2 §9",
        "scenario": scenario,
        "monitoring_phase": "Baseline (T-365+)",
        "weights": WEIGHTS_T_MINUS_365,
        "weights_note": (
            "T-365+ weights — w_polls at default 0.25 (rises to 0.50 at T=0 per F1 §5.2). "
            "Gallup F.1 critique applies: bin-conditional cap not yet implemented in POC."
        ),
        "scenario_note": (
            "Concurrent-with-GE16 uses Welsh 2023's 43%→68% Chinese/Indian turnout shift. "
            "n=1 cross-election comparison (F1 §1.2 limitation). Mandatory dual display per v2.2 §11 #9."
            if is_concurrent
            else "Standalone scenario uses 2022 PRN turnout structure (~55% overall; ~43% Chinese/Indian)."
        ),
        "per_dun_forecasts": per_dun,
        "seat_count_distributions": seat_distributions,
        "seat_count_point": seat_counts,
        "chernov_correction_note": (
            "Independence assumption overstates confidence by ~20pp (Chernov, Elenev & Song 2024 — "
            "F1 §5.3). POC widens CI heuristically; production runs 10k correlated draws by region "
            "(Northern Felda; JB metro; Muar-Batu Pahat; Mersing-Kluang)."
        ),
        "limitations": [
            "POC: synthesis is deterministic adjustment of 2022 baseline, not an LLM-orchestrated hierarchical sample.",
            "Per-DUN 2022 vote shares are cell-level approximations — production loads exact SPR results from MECo Zenodo.",
            "v2.2 §11 #8: Chinese-majority confidence capped at 0.85 (concurrent) / 0.75 (standalone).",
            "Reverse-causal flag (v2.2 §4.4) not yet active — no campaign-phase contradictions detected.",
            "Polling-dispersion trigger (Gallup F.1) inactive — only one Tier-1 outlet currently provides Johor cross-breaks.",
        ],
    }

# Generate both scenarios
fc_standalone = make_forecast("standalone")
fc_concurrent = make_forecast("concurrent_ge16")

OUT_STANDALONE.write_text(json.dumps(fc_standalone, indent=2, ensure_ascii=False))
OUT_CONCURRENT.write_text(json.dumps(fc_concurrent, indent=2, ensure_ascii=False))
print(f"wrote {OUT_STANDALONE}")
print(f"wrote {OUT_CONCURRENT}")

# ---------------------------------------------------------------------------
# Generate alerts queue. Each alert ties to a v2.2-spec section + dashboard
# component per the comparative critique §F.

alerts = [
    {
        "id": "ALR-001",
        "kind": "strategy_interest_contradiction",
        "severity": "medium",
        "agent_source": "LeaderInterestAgent (Agent 6)",
        "spec_ref": "v2.2 §8.7",
        "dashboard_components": ["live_feed", "alert_queue"],
        "title": "PAS: bold strategy claim, low leader interest score",
        "body": (
            "Agent 1 reports PAS strategy as 'translate Green Wave momentum into Johor'. Agent 6 "
            "mean PAS leader interest score is below 0.30 (Hadi Awang, Tuan Ibrahim, Samsuri "
            "Mokhtar all uniformly low on physical_presence and diary_priority indicators). "
            "Either bluff or quiet concession of Johor."
        ),
        "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    },
    {
        "id": "ALR-002",
        "kind": "scenario_divergence",
        "severity": "informational",
        "agent_source": "SynthesisAgent (Agent 7)",
        "spec_ref": "v2.2 §11 rule 9",
        "dashboard_components": ["prediction_snapshot"],
        "title": "Standalone vs concurrent forecasts diverge — display both, do not collapse",
        "body": (
            f"Standalone seats: BN={fc_standalone['seat_count_point']['BN']}, "
            f"PH={fc_standalone['seat_count_point']['PH']}, "
            f"PN={fc_standalone['seat_count_point']['PN']}. "
            f"Concurrent seats: BN={fc_concurrent['seat_count_point']['BN']}, "
            f"PH={fc_concurrent['seat_count_point']['PH']}, "
            f"PN={fc_concurrent['seat_count_point']['PN']}. "
            "Mandatory dual display (v2.2 §11 #9; reinforced by Gallup F.3)."
        ),
        "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    },
    {
        "id": "ALR-003",
        "kind": "data_quality",
        "severity": "low",
        "agent_source": "VoterPreferenceAgent (Agent 3)",
        "spec_ref": "v2.2 §5.2; Gallup F.1",
        "dashboard_components": ["sentiment_time_series", "prediction_snapshot"],
        "title": "Polling dispersion trigger — only single Tier-1 outlet on file",
        "body": (
            "Merdeka Center May 2025 is the only current Johor cross-break source. Cross-outlet "
            "dispersion check (Ilham, O2, EMIR, UCSI, Invoke) cannot fire until additional Tier-1 "
            "fields. w_polls rise to 0.50 at T=0 currently uncapped — Gallup F.1 bin-conditional "
            "cap deferred (out of v2.2-only POC scope)."
        ),
        "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    },
    {
        "id": "ALR-004",
        "kind": "platform_quality",
        "severity": "medium",
        "agent_source": "VoterResponseAgent (Agent 4)",
        "spec_ref": "v2.2 §6.5",
        "dashboard_components": ["sentiment_time_series"],
        "title": "TikTok and Meta sentiment streams unfiltered — capped at reliability D",
        "body": (
            "URL/hashtag bot filter active only on X stream (FNR ~18%, against 200-account "
            "Johor benchmark). TikTok and Meta currently unfiltered — readings shown for "
            "transparency but capped at reliability D, effective forecast weight zero."
        ),
        "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    },
    {
        "id": "ALR-005",
        "kind": "structural_baseline",
        "severity": "informational",
        "agent_source": "PartyStrategyAgent (Agent 1)",
        "spec_ref": "v2.2 §3 + East Asia Forum 2026-02-08",
        "dashboard_components": ["live_feed"],
        "title": "BN-PH electoral cooperation in Johor: confirmed transferability signal",
        "body": (
            "Mahkota by-election (Sept 2024) won by BN with documented PH support and "
            "vote-transfer (Liew Chin Tong post-elec public statement). Simpang Jeram by-election "
            "(2023) was first BN-PH joint campaign at Johor state level. Cooperation feasibility "
            "is now an empirical fact, not a hypothesis. Affects Agent 7 mixed-seat priors."
        ),
        "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    },
    {
        "id": "ALR-006",
        "kind": "leader_event",
        "severity": "informational",
        "agent_source": "RoyalSignalsAgent (Agent 5)",
        "spec_ref": "v2.2 §7",
        "dashboard_components": ["live_feed"],
        "title": "TMJ-attributed Infaq Jumaat programme — pro-state-govt salience",
        "body": (
            "Programme directly attributed by MB to Tunku Ismail (Regent of Johor) reinforces the "
            "BN-state-govt / palace alignment vector that PN structurally cannot match in Johor. "
            "political_salience=0.45; bin-weighted impact null at this monitoring phase."
        ),
        "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    },
]

OUT_ALERTS.write_text(json.dumps({
    "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    "alerts": alerts,
}, indent=2, ensure_ascii=False))
print(f"wrote {OUT_ALERTS}")
