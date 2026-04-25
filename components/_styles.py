"""Shared visual constants. Single source of truth for coalition colors etc."""

# Coalition palette — chosen to match the conventional Malaysian-media palette.
COALITION_COLORS = {
    "BN":   "#1e4ec7",   # blue (UMNO/BN scales)
    "PH":   "#d61f1f",   # red (PH/PKR)
    "PN":   "#1f8a3a",   # dark green (PAS green wave)
    "MUDA": "#7c3aed",   # purple (MUDA brand)
    "IND":  "#6b7280",   # neutral grey
}

COALITION_FULL_NAMES = {
    "BN":   "Barisan Nasional",
    "PH":   "Pakatan Harapan",
    "PN":   "Perikatan Nasional",
    "MUDA": "MUDA",
    "IND":  "Independent",
}

# Standing footnote items per v2.2 §13 — surfaced in the sidebar.
STANDING_FOOTNOTES = [
    "Cross-language sentiment classifier confidence ranges, especially Bahasa Melayu code-switching",
    "Pollster bias on Malay-majority bin3-bin4 (Gallup audit Finding 1; bin-conditional cap not in v2.2)",
    "Royal-signal LLM classifier has no validation set",
    "Synthesis hierarchical model uses ~20pp correlated-error correction (Chernov 2024)",
    "Reverse-causal flag (Agent 2) inactive at baseline phase",
    "TikTok/Meta sentiment streams unfiltered — capped at reliability D",
    "Concurrent-with-GE16 turnout shift uses Welsh 2023 (n=1; F1 §1.2)",
]
