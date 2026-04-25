"""Read the snapshot JSONs and expose them to Streamlit components.

In production this layer would be a Supabase client. The signature stays the
same so swapping the storage backend is a one-file change.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

SNAP_DIR = Path(__file__).parent / "snapshots"


def _read(name: str) -> dict[str, Any]:
    p = SNAP_DIR / name
    if not p.exists():
        raise FileNotFoundError(f"Snapshot file missing: {p}. Run snapshots/generate_all.py.")
    return json.loads(p.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def agent1() -> dict[str, Any]:
    return _read("agent1_party_strategy.json")


@lru_cache(maxsize=1)
def agent2() -> dict[str, Any]:
    return _read("agent2_campaign_implementation.json")


@lru_cache(maxsize=1)
def agent3() -> dict[str, Any]:
    return _read("agent3_voter_preference.json")


@lru_cache(maxsize=1)
def agent4() -> dict[str, Any]:
    return _read("agent4_voter_response.json")


@lru_cache(maxsize=1)
def agent5() -> dict[str, Any]:
    return _read("agent5_royal_signals.json")


@lru_cache(maxsize=1)
def agent6() -> dict[str, Any]:
    return _read("agent6_leader_interest.json")


@lru_cache(maxsize=1)
def agent7_standalone() -> dict[str, Any]:
    return _read("agent7_synthesis_standalone.json")


@lru_cache(maxsize=1)
def agent7_concurrent() -> dict[str, Any]:
    return _read("agent7_synthesis_concurrent.json")


@lru_cache(maxsize=1)
def alerts() -> dict[str, Any]:
    return _read("alerts.json")


def all_agents_run_at() -> str:
    """Most-recent as_of across all agents."""
    timestamps = [
        agent1()["as_of"], agent2()["as_of"], agent3()["as_of"],
        agent4()["as_of"], agent5()["as_of"], agent6()["as_of"],
        agent7_standalone()["as_of"],
    ]
    return max(timestamps)
