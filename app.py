"""Johor Election Seven-Agent Dashboard — POC.

v2.2 spec implementation. Each tab maps to a v2.2 §-numbered component.

Run:
    streamlit run app.py

Dependencies:
    pip install -r requirements.txt
"""
from __future__ import annotations

import streamlit as st

# --- Imports of components ---
# Streamlit's normal CWD on `streamlit run app.py` is the directory of app.py,
# so plain package imports work without sys.path mangling.
from components import (
    prediction_snapshot,
    seat_map,
    sentiment_chart,
    alert_queue,
    live_feed,
)
from components._styles import STANDING_FOOTNOTES
from snapshot_loader import all_agents_run_at, agent7_standalone, alerts as load_alerts


# --- Page config ---
st.set_page_config(
    page_title="Johor PRN — Seven-Agent Monitor",
    page_icon="🗳️",
    layout="wide",
)

# --- Header ---
st.title("Johor State Election — Seven-Agent Monitor")
st.markdown(
    "*POC implementation of v2.2 spec — all 56 DUNs, both `standalone` "
    "and `concurrent_ge16` scenarios.*"
)

# --- Sidebar metadata ---
with st.sidebar:
    st.header("Run metadata")
    st.markdown(f"**Snapshot generated:**  \n`{all_agents_run_at()}`")
    st.markdown("**Spec version:**  v2.2")
    st.markdown("**Election window:**  mandatory by 20 June 2027 (F1 §0)")

    n_alerts = len(load_alerts()["alerts"])
    st.metric("Active alerts", n_alerts)

    sc = agent7_standalone()["seat_count_point"]
    st.markdown("**Standalone forecast (median):**")
    st.markdown(
        f"BN **{sc['BN']}** · PH **{sc['PH']}** · PN **{sc['PN']}** · MUDA **{sc['MUDA']}**"
    )

    st.divider()
    st.markdown("##### v2.2 §13 standing footnotes")
    st.caption("These limitations apply to **every** report from this system:")
    for f in STANDING_FOOTNOTES:
        st.caption(f"• {f}")

    st.divider()
    st.caption(
        "Production architecture: Claude API hourly cron → Supabase Postgres → "
        "Vercel Python functions → Svelte frontend. POC swaps Streamlit for the "
        "frontend and JSON files for storage; the agent JSON schemas are the "
        "stable contract."
    )

# --- Tabs ---
tab_pred, tab_map, tab_sent, tab_alert, tab_feed = st.tabs([
    "📊 Prediction snapshot",
    "🗺️ Seat-by-seat map",
    "💬 Sentiment time series",
    "🚨 Alerts",
    "📡 Live feed",
])

with tab_pred:
    prediction_snapshot.render()

with tab_map:
    seat_map.render()

with tab_sent:
    sentiment_chart.render()

with tab_alert:
    alert_queue.render()

with tab_feed:
    live_feed.render()
