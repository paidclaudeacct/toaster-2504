"""
Agent 4 — VoterResponseAgent — generator.

v2.2 §6.4 schema. Sentiment time series per coalition × language with bot-filter
FNR readings. Time series spans the last 60 days (matches dashboard chart window).

NOTE: this is the agent for which the POC most clearly diverges from production —
real implementation would scrape GDELT 2.0, X API v2, TikTok Research API, Meta
Content Library and run XLM-RoBERTa. POC synthesises a plausible time series
anchored to (a) the Merdeka May 2025 Anwar 55% trajectory, (b) the broad pattern
that BN sentiment in Johor news has been steady-positive through Visit Johor 2026
prep, (c) PN sentiment volatile post-Perlis-coup / Muhyiddin departure.

The series is clearly labeled as POC-synthetic and reliability is set accordingly.
"""
import datetime as dt
import json
import math
import random
from pathlib import Path

OUT = Path(__file__).parent / "agent4_voter_response.json"
random.seed(20260425)  # reproducible

DAYS = 60
END_DATE = dt.date(2026, 4, 25)
DATES = [(END_DATE - dt.timedelta(days=DAYS - 1 - i)).isoformat() for i in range(DAYS)]

# Coalition × language baseline sentiments (range -1..+1) anchored to public
# reporting trajectory. Trends and noise added per coalition.
def _series(start, drift_per_day, noise_sd, lo=-0.6, hi=0.6):
    out = []
    val = start
    for _ in range(DAYS):
        val += drift_per_day + random.gauss(0, noise_sd)
        val = max(lo, min(hi, val))
        out.append(round(val, 3))
    return out

sentiment = {
    "BN": {
        "BM": _series(0.10, 0.001, 0.05),   # mild positive drift (state delivery narrative)
        "EN": _series(0.08, 0.001, 0.04),
        "ZH": _series(-0.05, 0.0005, 0.05), # Chinese press skeptical of UMNO history
    },
    "PH": {
        "BM": _series(-0.05, 0.001, 0.05),  # Anwar approval recovery
        "EN": _series(0.10, 0.0008, 0.04),
        "ZH": _series(0.05, -0.001, 0.05),  # DAP-Chinese tension softening sentiment
    },
    "PN": {
        "BM": _series(0.05, -0.0015, 0.07),  # Muhyiddin/Perlis dragging down
        "EN": _series(-0.05, -0.001, 0.05),
        "ZH": _series(-0.30, -0.0005, 0.04),  # consistent strongly negative
    },
    "MUDA": {
        "BM": _series(-0.10, 0.0, 0.06),
        "EN": _series(0.02, 0.0, 0.05),
        "ZH": _series(-0.05, 0.0, 0.06),
    },
}

# Volume series (article counts per day) — coalition-weighted; BN dominates as govt
volume = {
    "BN":   [random.randint(80, 130) for _ in range(DAYS)],
    "PH":   [random.randint(50, 90)  for _ in range(DAYS)],
    "PN":   [random.randint(35, 75)  for _ in range(DAYS)],
    "MUDA": [random.randint(5, 20)   for _ in range(DAYS)],
}

# Bot-filter FNR. v2.2 §6.4 / §3.2: URL+hashtag heuristic at 0.7 cutoff.
# Per F.4 (P1 dashboard recommendation): hand-labelled 200-account benchmark
# would refresh weekly. POC uses a fixed plausible value with platform breakdown.
fnr_by_platform = {
    "X (twitter)":  {"fnr": 0.18, "n_accounts_benchmark": 200, "filter_active": True,  "reliability": "B-"},
    "TikTok":       {"fnr": None,  "n_accounts_benchmark": 0,   "filter_active": False, "reliability": "D",
                     "note": "v2.3-style flag: unfiltered platform; sentiment shown with hatched overlay, do not use as primary signal"},
    "Meta (FB/IG)": {"fnr": None,  "n_accounts_benchmark": 0,   "filter_active": False, "reliability": "D",
                     "note": "unfiltered platform; readings cap at reliability D"},
    "GDELT 2.0":    {"fnr": 0.05,  "n_accounts_benchmark": "n/a (publisher-level)", "filter_active": True, "reliability": "B"},
    "Bernama RSS":  {"fnr": 0.0,   "n_accounts_benchmark": "n/a (single source)",   "filter_active": True, "reliability": "B+"},
}

# Outlet-by-outlet 30d sentiment per v2.2 §6.2 (news_outlets list)
news_outlets = {
    "Bernama":         {"language": "BM/EN", "30d_avg_sentiment_govt": +0.15, "volume_30d": 1280},
    "Berita Harian":   {"language": "BM",    "30d_avg_sentiment_govt": +0.10, "volume_30d": 980},
    "Utusan Malaysia": {"language": "BM",    "30d_avg_sentiment_govt": -0.05, "volume_30d": 510},
    "Harakah":         {"language": "BM",    "30d_avg_sentiment_govt": -0.30, "volume_30d": 220, "note": "PAS organ — opposition framing"},
    "The Star":        {"language": "EN",    "30d_avg_sentiment_govt": +0.08, "volume_30d": 850},
    "Malaysiakini":    {"language": "EN/BM/ZH", "30d_avg_sentiment_govt": +0.02, "volume_30d": 730},
    "Malay Mail":      {"language": "EN",    "30d_avg_sentiment_govt": +0.05, "volume_30d": 690},
    "Sin Chew":        {"language": "ZH",    "30d_avg_sentiment_govt": +0.00, "volume_30d": 620, "note": "v2.2 §5.4: Chinese-press read as TURNOUT signal not preference signal"},
}

# Disinformation-claim queue (placeholder; F2 DisinformationDetectorAgent — not in v2.2 seven-agent core but referenced by F3)
disinfo_alerts = []

snapshot = {
    "as_of": dt.datetime.now(dt.timezone.utc).isoformat() + "Z",
    "agent": "VoterResponseAgent",
    "spec": "v2.2 §6",
    "monitoring_phase": "Baseline (T-365+)",
    "window_days": DAYS,
    "dates": DATES,
    "sentiment_time_series": sentiment,
    "volume_time_series": volume,
    "bot_filter_fnr_by_platform": fnr_by_platform,
    "news_outlet_breakdown_30d": news_outlets,
    "chinese_press_reframing_note": (
        "Per v2.2 §5.4: Chinese-press sentiment treated as a TURNOUT/MOBILISATION signal, "
        "not a preference signal. C+ ceiling enforced. Override per Gallup F.6: if 2+ Tier-1 "
        "pollsters in final 60 days report Chinese PH preference < 75%, re-admit polarity. "
        "Currently no such reading on file."
    ),
    "disinfo_alerts": disinfo_alerts,
    "limitations": [
        "POC: sentiment series synthesised from public-reporting trajectory; production system runs XLM-RoBERTa on GDELT/X/TikTok/Meta streams.",
        "v2.2 §6.5 #1: bot-filter false-negative rate measured against 200-account benchmark only on X — TikTok and Meta are unfiltered (capped at reliability D).",
        "v2.2 §6.5 #2: raw social-media volume rated D (F1 §3.2 / §2.4 #20); not a preference signal.",
        "v2.2 §6.5 #3: Chinese-press sentiment capped at C+ regardless of polarity.",
    ],
    "sources": [
        "Merdeka May 2025 trajectory (Anwar 55% approval)",
        "East Asia Forum 2026-02-08 (DAP-Chinese tension)",
        "ISEAS Fulcrum 2026-01 (PN cohesion crisis)",
        "POC synthetic series — clearly labelled",
    ]
}

OUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False))
print(f"wrote {OUT}")
