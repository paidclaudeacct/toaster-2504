"""Alert queue tab. Surfaces active alerts derived across the seven agents."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from snapshot_loader import alerts as load_alerts


SEVERITY_COLORS = {
    "high":          "#dc2626",
    "medium":        "#f59e0b",
    "low":           "#3b82f6",
    "informational": "#6b7280",
}


def render() -> None:
    payload = load_alerts()
    items = payload["alerts"]

    st.subheader(f"Alert queue — {len(items)} active item(s)")
    st.caption(
        "Alerts are derived from cross-agent inconsistencies, data-quality drops, "
        "and structural signals that election-watchers should attend to. Each "
        "alert names its source agent and v2.2-spec reference."
    )

    if not items:
        st.success("No active alerts at this monitoring phase.")
        return

    # Summary table
    df = pd.DataFrame([{
        "ID": a["id"],
        "Severity": a["severity"],
        "Kind": a["kind"],
        "Title": a["title"],
        "Source": a["agent_source"],
        "Spec ref": a["spec_ref"],
    } for a in items])
    st.dataframe(df, use_container_width=True, hide_index=True)

    # Detail per alert
    st.markdown("##### Details")
    for a in items:
        sev_color = SEVERITY_COLORS.get(a["severity"], "#6b7280")
        with st.expander(
            f"{a['id']}  ·  **{a['title']}**  ·  severity: {a['severity']}",
            expanded=(a["severity"] in ("high", "medium")),
        ):
            st.markdown(
                f'<span style="background:{sev_color};color:white;padding:2px 8px;'
                f'border-radius:4px;font-size:11px;">{a["severity"].upper()}</span> '
                f'&nbsp; <code>{a["kind"]}</code>',
                unsafe_allow_html=True,
            )
            st.markdown(a["body"])
            st.caption(
                f"Source: {a['agent_source']}  ·  Spec ref: {a['spec_ref']}  ·  "
                f"As of: {a['as_of']}"
            )
            if a.get("dashboard_components"):
                st.caption(
                    "Surfaced in dashboard tabs: "
                    + ", ".join(f"`{c}`" for c in a["dashboard_components"])
                )
