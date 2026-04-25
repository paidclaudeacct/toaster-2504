"""Seat-map tab. All 56 DUNs as a colored grid + per-DUN forecast detail.

No GeoJSON — production would render the actual SPR boundary file. The grid
view is fit-for-purpose at POC scale and makes marginal flags scannable.
"""
from __future__ import annotations

import pandas as pd
import streamlit as st

from snapshot_loader import agent7_standalone, agent7_concurrent
from components._styles import COALITION_COLORS, COALITION_FULL_NAMES


def _scenario_picker(key: str) -> dict:
    scenario = st.radio(
        "Scenario",
        ["Standalone", "Concurrent with GE16"],
        horizontal=True,
        key=key,
    )
    return agent7_standalone() if scenario == "Standalone" else agent7_concurrent()


def _seat_card_html(d: dict) -> str:
    """Render a single DUN as a colored card with code, name, marginal indicator."""
    coal = d["most_likely_coalition"]
    color = COALITION_COLORS.get(coal, "#6b7280")
    marginal = d.get("marginal_flag", False)
    rc = d.get("reverse_causal_flag", False)

    border = "3px dashed #f59e0b" if marginal else f"1px solid {color}"
    rc_badge = "🔁" if rc else ""
    margin_badge = "⚠️" if marginal else ""

    return f"""
    <div style="
        background-color: {color};
        color: white;
        padding: 6px 4px;
        margin: 2px;
        border-radius: 6px;
        border: {border};
        text-align: center;
        font-size: 11px;
        line-height: 1.25;
        height: 64px;
        overflow: hidden;
    ">
        <div style="font-weight:700; font-size:12px;">{d['dun_code']} {margin_badge}{rc_badge}</div>
        <div style="font-size:10px; opacity:0.95;">{d['dun_name']}</div>
        <div style="font-size:9px; opacity:0.8;">conf {d['confidence']:.2f}</div>
    </div>
    """


def render() -> None:
    st.subheader("Seat-by-seat forecast — all 56 DUNs")
    st.caption(
        "Each tile is colored by the most-likely-winning coalition. "
        "⚠️ marks marginal seats (confidence < 0.65). 🔁 marks reverse-causal flags "
        "(v2.2 §4.4 — none active at baseline phase)."
    )

    forecast = _scenario_picker(key="seat_map_scenario")

    # Group seats by region for readable layout
    forecasts = forecast["per_dun_forecasts"]
    regions_order = ["Northern Felda", "Muar-Batu Pahat", "Mersing-Kluang", "JB metro"]

    # Legend
    legend_cols = st.columns(len(COALITION_COLORS))
    for col, (k, v) in zip(legend_cols, COALITION_COLORS.items()):
        col.markdown(
            f'<div style="background:{v};color:white;padding:6px;border-radius:4px;'
            f'text-align:center;font-size:12px;font-weight:600;">{k} — {COALITION_FULL_NAMES[k]}</div>',
            unsafe_allow_html=True,
        )

    st.write("")  # spacer

    for region in regions_order:
        region_seats = [f for f in forecasts if f["region"] == region]
        if not region_seats:
            continue
        st.markdown(f"##### {region}  &middot;  *{len(region_seats)} seats*")
        # 8 columns per row
        cols_per_row = 8
        for i in range(0, len(region_seats), cols_per_row):
            row = region_seats[i:i + cols_per_row]
            row_html = "<div style='display:flex;flex-wrap:wrap;'>" + "".join(
                f"<div style='flex:1 1 100px;min-width:90px;'>{_seat_card_html(s)}</div>"
                for s in row
            ) + "</div>"
            st.markdown(row_html, unsafe_allow_html=True)
        st.write("")

    # Detail table
    st.markdown("##### All seats — sortable detail")
    df_rows = []
    for f in forecasts:
        df_rows.append({
            "Code": f["dun_code"],
            "Name": f["dun_name"],
            "Region": f["region"],
            "Majority": f["majority"],
            "Bin": f["malay_bin"],
            "2022 winner": f["incumbent_2022"],
            "Forecast": f["most_likely_coalition"],
            "Confidence": round(f["confidence"], 2),
            "P(BN)": f["p_BN"],
            "P(PH)": f["p_PH"],
            "P(PN)": f["p_PN"],
            "P(MUDA)": f["p_MUDA"],
            "Marginal": "⚠️" if f["marginal_flag"] else "",
        })
    df = pd.DataFrame(df_rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    # Marginals callout
    marginals = [f for f in forecasts if f["marginal_flag"]]
    if marginals:
        st.warning(
            f"**{len(marginals)} marginal seat(s)** — confidence < 0.65. These are the seats "
            "where election-watchers should focus campaign-tracking attention."
        )
        for m in marginals:
            st.markdown(
                f"- **{m['dun_code']} {m['dun_name']}** ({m['region']}) — "
                f"forecast {m['most_likely_coalition']} at {m['confidence']:.2f} confidence; "
                f"2022 winner: {m['incumbent_2022']}"
            )
