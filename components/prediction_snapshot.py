"""Prediction snapshot tab.

v2.2 §11 rule 9: ALWAYS run both standalone and concurrent_ge16 scenarios.
v2.2 §11 rule 9 + Gallup F.3: NEVER collapse the dual display into a single
headline number — show both side-by-side.
"""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from snapshot_loader import agent7_standalone, agent7_concurrent
from components._styles import COALITION_COLORS, COALITION_FULL_NAMES


def _seat_distribution_chart(forecast: dict, title: str) -> go.Figure:
    """Plotly bar chart with median + 80% CI for each coalition's seat count."""
    distributions = forecast["seat_count_distributions"]
    coalitions = ["BN", "PH", "PN", "MUDA"]

    medians = [distributions[c]["median"] for c in coalitions]
    ci_lows = [distributions[c]["ci_low"] for c in coalitions]
    ci_highs = [distributions[c]["ci_high"] for c in coalitions]
    colors = [COALITION_COLORS[c] for c in coalitions]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=coalitions,
        y=medians,
        marker_color=colors,
        text=[f"<b>{m}</b>" for m in medians],
        textposition="outside",
        textfont=dict(size=18),
        error_y=dict(
            type="data",
            symmetric=False,
            array=[h - m for m, h in zip(medians, ci_highs)],
            arrayminus=[m - l for m, l in zip(medians, ci_lows)],
            color="rgba(0,0,0,0.55)",
            thickness=2,
            width=10,
        ),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Median: %{y} seats<br>"
            "80%% CI: %{customdata[0]} – %{customdata[1]}<extra></extra>"
        ),
        customdata=list(zip(ci_lows, ci_highs)),
    ))
    fig.update_layout(
        title=dict(text=title, font=dict(size=14)),
        yaxis=dict(title="Seats (of 56)", range=[0, 56], gridcolor="#e5e7eb"),
        xaxis=dict(title=None),
        showlegend=False,
        height=380,
        margin=dict(t=50, b=40, l=40, r=20),
        plot_bgcolor="white",
    )
    fig.add_hline(y=29, line_dash="dot", line_color="#9ca3af",
                  annotation_text="Simple majority (29)", annotation_position="right")
    fig.add_hline(y=38, line_dash="dot", line_color="#9ca3af",
                  annotation_text="Two-thirds (38)", annotation_position="right")
    return fig


def render() -> None:
    st.subheader("Forecast — both scenarios shown side by side")
    st.caption(
        "v2.2 §11 rule 9 / Gallup audit F.3: standalone and concurrent-with-GE16 "
        "forecasts must always be displayed jointly. **Never** collapse to a single "
        "headline number."
    )

    fc_standalone = agent7_standalone()
    fc_concurrent = agent7_concurrent()

    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("##### Standalone")
        st.caption(fc_standalone["scenario_note"])
        st.plotly_chart(
            _seat_distribution_chart(fc_standalone, "Seat-count posterior — standalone"),
            use_container_width=True,
        )

    with col_right:
        st.markdown("##### Concurrent with GE16")
        st.caption(fc_concurrent["scenario_note"])
        st.plotly_chart(
            _seat_distribution_chart(fc_concurrent, "Seat-count posterior — concurrent"),
            use_container_width=True,
        )

    # Divergence table
    st.markdown("##### Scenario divergence by coalition")
    div_rows = []
    for c in ["BN", "PH", "PN", "MUDA"]:
        s_med = fc_standalone["seat_count_distributions"][c]["median"]
        c_med = fc_concurrent["seat_count_distributions"][c]["median"]
        div_rows.append({
            "Coalition": COALITION_FULL_NAMES[c],
            "Standalone (median)": s_med,
            "Concurrent (median)": c_med,
            "Δ (concurrent – standalone)": c_med - s_med,
        })
    st.dataframe(pd.DataFrame(div_rows), use_container_width=True, hide_index=True)

    st.info(
        "**Chernov correction (F1 §5.3):** independence assumption between DUN-level "
        "outcomes overstates confidence by ~20pp. CI bars above include a heuristic "
        "widening; production system runs 10k correlated draws by region."
    )

    with st.expander("v2.2 model weights at this monitoring phase"):
        weights = fc_standalone["weights"]
        wdf = pd.DataFrame(
            [{"signal": k, "weight": v} for k, v in weights.items()]
        ).sort_values("weight", ascending=False)
        st.dataframe(wdf, use_container_width=True, hide_index=True)
        st.caption(fc_standalone["weights_note"])

    with st.expander("Known limitations of this forecast"):
        for lim in fc_standalone["limitations"]:
            st.markdown(f"- {lim}")
