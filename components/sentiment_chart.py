"""Sentiment time-series tab.

v2.2 §6.4: sentiment per coalition × language. v2.2 §6.5 #1-#3 limitations
surfaced explicitly: TikTok/Meta unfiltered (capped at reliability D);
Chinese-press capped at C+ (turnout signal, not preference signal).
"""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from snapshot_loader import agent4
from components._styles import COALITION_COLORS, COALITION_FULL_NAMES

LANGUAGE_LABELS = {"BM": "Bahasa Melayu", "EN": "English", "ZH": "Mandarin"}


def _line_chart_for_language(snapshot: dict, language: str) -> go.Figure:
    dates = snapshot["dates"]
    series = snapshot["sentiment_time_series"]

    fig = go.Figure()
    for coal in ["BN", "PH", "PN", "MUDA"]:
        if coal not in series or language not in series[coal]:
            continue
        fig.add_trace(go.Scatter(
            x=dates,
            y=series[coal][language],
            mode="lines",
            name=f"{coal} — {COALITION_FULL_NAMES[coal]}",
            line=dict(color=COALITION_COLORS[coal], width=2),
            hovertemplate="<b>%{fullData.name}</b><br>%{x}<br>Sentiment: %{y:.3f}<extra></extra>",
        ))
    fig.add_hline(y=0, line_dash="dot", line_color="#9ca3af",
                  annotation_text="Neutral", annotation_position="left")

    title = f"60-day sentiment — {LANGUAGE_LABELS[language]} sources"
    if language == "ZH":
        title += " (TURNOUT signal — not preference; capped at C+)"
    fig.update_layout(
        title=dict(text=title, font=dict(size=13)),
        yaxis=dict(title="Sentiment polarity (−1 to +1)", range=[-0.7, 0.7], gridcolor="#e5e7eb"),
        xaxis=dict(title=None, tickformat="%b %d", gridcolor="#f3f4f6"),
        height=350,
        margin=dict(t=50, b=40, l=40, r=20),
        legend=dict(orientation="h", y=-0.2),
        plot_bgcolor="white",
    )
    return fig


def _platform_reliability_table(snapshot: dict) -> pd.DataFrame:
    rows = []
    for platform, info in snapshot["bot_filter_fnr_by_platform"].items():
        rows.append({
            "Platform": platform,
            "Bot-filter active": "✅" if info.get("filter_active") else "❌",
            "False-negative rate": f"{info['fnr']:.1%}" if isinstance(info.get("fnr"), float) else "n/a",
            "Reliability tier": info["reliability"],
            "Note": info.get("note", ""),
        })
    return pd.DataFrame(rows)


def _outlet_table(snapshot: dict) -> pd.DataFrame:
    rows = []
    for outlet, info in snapshot["news_outlet_breakdown_30d"].items():
        rows.append({
            "Outlet": outlet,
            "Language": info["language"],
            "30-day sentiment toward govt": info["30d_avg_sentiment_govt"],
            "Volume (30d)": info["volume_30d"],
            "Note": info.get("note", ""),
        })
    return pd.DataFrame(rows)


def render() -> None:
    snapshot = agent4()

    st.subheader("Voter response — public sentiment streams")
    st.caption(
        f"Window: last {snapshot['window_days']} days. Time series are POC-synthetic, "
        "anchored to the public-reporting trajectory; production runs XLM-RoBERTa "
        "on GDELT / X / TikTok / Meta in real time."
    )

    # Language tabs — BM, EN, ZH
    bm_tab, en_tab, zh_tab = st.tabs(["Bahasa Melayu", "English", "Mandarin (turnout signal)"])
    with bm_tab:
        st.plotly_chart(_line_chart_for_language(snapshot, "BM"), use_container_width=True)
    with en_tab:
        st.plotly_chart(_line_chart_for_language(snapshot, "EN"), use_container_width=True)
    with zh_tab:
        st.warning(
            "**v2.2 §5.4 / §6.5 #3:** Mandarin-language sentiment treated as a "
            "**turnout / mobilisation** signal, not a preference signal. Capped at "
            "reliability tier C+. Override condition: 2+ Tier-1 pollsters report "
            "Chinese PH preference < 75% in final 60 days. Currently not triggered."
        )
        st.plotly_chart(_line_chart_for_language(snapshot, "ZH"), use_container_width=True)

    # Platform reliability
    st.markdown("##### Platform-level reliability")
    st.caption(
        "v2.2 §6.5 #1: bot-filter FNR measured against a hand-labelled 200-account "
        "Johor-context benchmark. TikTok and Meta are unfiltered; readings shown "
        "for transparency but capped at reliability D (effective forecast weight zero)."
    )
    st.dataframe(_platform_reliability_table(snapshot), use_container_width=True, hide_index=True)

    # Outlet breakdown
    st.markdown("##### News outlet 30-day breakdown")
    st.dataframe(_outlet_table(snapshot), use_container_width=True, hide_index=True)

    with st.expander("Limitations of this signal"):
        for lim in snapshot["limitations"]:
            st.markdown(f"- {lim}")
