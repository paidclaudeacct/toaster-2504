"""Live feed tab. Chronological view of agent outputs, latest first.

This is the "what does each agent currently report" stream — useful for
debugging cross-agent reasoning and audit trail review.
"""
from __future__ import annotations

import streamlit as st

from snapshot_loader import (
    agent1, agent2, agent3, agent4, agent5, agent6,
    agent7_standalone, agent7_concurrent,
)


def _summary_for(agent_data: dict) -> str:
    """Generate a short headline summary from each agent's top-level output."""
    name = agent_data["agent"]
    if name == "PartyStrategyAgent":
        parties = list(agent_data["parties"].keys())
        confidences = [agent_data["parties"][p]["confidence"] for p in parties]
        return (
            f"Strategies recorded for **{', '.join(parties)}** "
            f"(confidence range {min(confidences):.2f}–{max(confidences):.2f}). "
            f"Open questions: {len(agent_data['unresolved_questions'])}."
        )
    if name == "CampaignImplementationAgent":
        totals = agent_data["totals_by_event_type"]
        flagged = len(agent_data["reverse_causal_flagged_seats"])
        return (
            f"Last 30 days — walkabouts {totals['walkabout']}, ceramah {totals['ceramah']}, "
            f"launches {totals['launch']}, door-to-door {totals['door_to_door']}. "
            f"Reverse-causal flagged: {flagged}."
        )
    if name == "VoterPreferenceAgent":
        anchor = agent_data["merdeka_center_anchor"]
        return (
            f"Anchored to Merdeka Center {anchor['field_dates']} (n={anchor['n']}). "
            f"Anwar approval **{anchor['anwar_approval']:.0%}**, fed-govt approval "
            f"**{anchor['fed_govt_approval']:.0%}**. Top concern: {anchor['top_concern']}."
        )
    if name == "VoterResponseAgent":
        return (
            f"Sentiment streams active for {len(agent_data['sentiment_time_series'])} coalitions × "
            f"3 languages over {agent_data['window_days']}d. "
            f"Bot-filter active on X, GDELT, Bernama; **TikTok/Meta unfiltered (D)**."
        )
    if name == "RoyalSignalsAgent":
        events = [e for e in agent_data["events"] if e.get("political_salience", 0) > 0]
        max_sal = max((e["political_salience"] for e in events), default=0.0)
        return (
            f"{len(events)} active royal/regent event(s) on file; "
            f"max political salience {max_sal:.2f}. "
            f"High-salience alert: {'YES' if agent_data['active_high_salience_alert'] else 'no'}."
        )
    if name == "LeaderInterestAgent":
        gap = agent_data["inter_party_gap"]
        contras = len(agent_data["strategy_interest_contradictions"])
        return (
            f"{len(agent_data['leaders'])} senior leaders tracked. "
            f"Inter-party interest gap: **{gap:.2f}**. "
            f"Strategy-interest contradictions flagged: {contras}."
        )
    if name == "SynthesisAgent":
        sc = agent_data["seat_count_point"]
        return (
            f"Scenario `{agent_data['scenario']}`. "
            f"BN={sc['BN']}, PH={sc['PH']}, PN={sc['PN']}, MUDA={sc['MUDA']}."
        )
    return "(no summary)"


def render() -> None:
    st.subheader("Live agent feed")
    st.caption(
        "Chronological view of each agent's most recent snapshot. In production "
        "this is a streaming view of hourly-cron Claude API runs persisted to "
        "Supabase; here it is the current single snapshot."
    )

    # All seven agents (Synthesis appears twice — both scenarios)
    feed_items = [
        ("Agent 7 — Synthesis (concurrent)", agent7_concurrent()),
        ("Agent 7 — Synthesis (standalone)", agent7_standalone()),
        ("Agent 6 — LeaderInterest",         agent6()),
        ("Agent 5 — RoyalSignals",            agent5()),
        ("Agent 4 — VoterResponse",           agent4()),
        ("Agent 3 — VoterPreference",         agent3()),
        ("Agent 2 — CampaignImplementation",  agent2()),
        ("Agent 1 — PartyStrategy",           agent1()),
    ]

    for label, data in feed_items:
        with st.container(border=True):
            colA, colB = st.columns([3, 1])
            with colA:
                st.markdown(f"**{label}**")
                st.caption(f"Spec: {data.get('spec', 'n/a')}  ·  Phase: {data.get('monitoring_phase', 'n/a')}")
            with colB:
                st.caption(data["as_of"])
            st.markdown(_summary_for(data))
            with st.expander("Raw JSON"):
                st.json(data)
