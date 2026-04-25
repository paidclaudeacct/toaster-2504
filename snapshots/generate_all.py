"""
Master snapshot generator. Runs all seven agent generators in order.

Production equivalent: cron-driven hourly orchestrator calling Claude API
per-agent, persisting to Supabase. POC equivalent: this script runs once
and writes JSON to ./snapshots/.

Usage:
    cd snapshots && python generate_all.py
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
GENS = [
    "gen_agent1.py",
    "gen_agent2.py",
    "gen_agent3.py",
    "gen_agent4.py",
    "gen_agent5.py",
    "gen_agent6.py",
    "gen_agent7.py",
]

print("=" * 60)
print("Johor Election POC — snapshot generator")
print("=" * 60)
for g in GENS:
    print(f"\n>>> {g}")
    r = subprocess.run([sys.executable, str(HERE / g)], capture_output=True, text=True)
    if r.stdout:
        print(r.stdout.strip())
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        sys.exit(r.returncode)
print("\nAll snapshots regenerated.")
