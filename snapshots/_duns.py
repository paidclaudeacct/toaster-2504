"""
56 Johor DUNs with metadata.

Sources:
  - 2022 Johor state election (Wikipedia, fetched 2026-04-25):
    full candidate roster, parliamentary mapping, 2022 winner per seat.
  - Tindak Malaysia DUN map: urban/rural classification.
  - 2023 Simpang Jeram by-election: PH retained N13.
  - 2024 Mahkota by-election: BN retained N29 (PH-BN cooperation).

Malay-density bins (5):
  bin1 = <50%, bin2 = 50-59%, bin3 = 60-69%, bin4 = 70-79%, bin5 = 80%+
Estimated from 2022 ethnicity weighting and Tindak Malaysia urbanisation tags;
flagged "estimated" — production system would pull from DOSM data.gov.my per F1 §2.1.

Region partition (4) per v2.2 §9.2 hierarchical model:
  Northern Felda    — Segamat, Muar, Batu Pahat northern interior
  Muar-Batu Pahat   — Muar/BP coastal/town belt
  Mersing-Kluang    — eastern interior + Kluang
  JB metro          — JB / Iskandar / Pasir Gudang / Kulai / Pontian
"""

DUNS = [
    # N01-N11: Segamat / Labis / Pagoh / Ledang / Muar (north & interior)
    {"code": "N01", "name": "Buloh Kasap", "parl": "P140", "parl_name": "Segamat", "region": "Northern Felda", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Felda/Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Zahari Sarip"},
    {"code": "N02", "name": "Jementah", "parl": "P140", "parl_name": "Segamat", "region": "Northern Felda", "majority": "Mixed", "malay_bin": "bin1", "urbanisation": "Mixed", "winner_2022": "BN-MCA", "incumbent_2022": "See Ann Giap"},
    {"code": "N03", "name": "Pemanis", "parl": "P141", "parl_name": "Sekijang", "region": "Northern Felda", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Felda/Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Anuar Abdul Manap"},
    {"code": "N04", "name": "Kemelah", "parl": "P141", "parl_name": "Sekijang", "region": "Northern Felda", "majority": "Mixed", "malay_bin": "bin2", "urbanisation": "Felda/Rural", "winner_2022": "BN-MIC", "incumbent_2022": "Saraswathy Nallathanby"},
    {"code": "N05", "name": "Tenang", "parl": "P142", "parl_name": "Labis", "region": "Northern Felda", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Felda/Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Haslinda Salleh"},
    {"code": "N06", "name": "Bekok", "parl": "P142", "parl_name": "Labis", "region": "Northern Felda", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Semi-urban", "winner_2022": "BN-MCA", "incumbent_2022": "Tan Chong"},
    {"code": "N07", "name": "Bukit Kepong", "parl": "P143", "parl_name": "Pagoh", "region": "Northern Felda", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "PN-BERSATU", "incumbent_2022": "Sahruddin Jamal"},
    {"code": "N08", "name": "Bukit Pasir", "parl": "P143", "parl_name": "Pagoh", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Mohamad Fazli"},
    {"code": "N09", "name": "Gambir", "parl": "P144", "parl_name": "Ledang", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Sahrihan Jani"},
    {"code": "N10", "name": "Tangkak", "parl": "P144", "parl_name": "Ledang", "region": "Muar-Batu Pahat", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Town", "winner_2022": "PH-DAP", "incumbent_2022": "Ee Chin Li"},
    {"code": "N11", "name": "Serom", "parl": "P144", "parl_name": "Ledang", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Khairin Nisa"},

    # N12-N25: Bakri / Muar / Parit Sulong / Ayer Hitam / Sri Gading / Batu Pahat
    {"code": "N12", "name": "Bentayan", "parl": "P145", "parl_name": "Bakri", "region": "Muar-Batu Pahat", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Urban", "winner_2022": "PH-DAP", "incumbent_2022": "Ng Yak Howe"},
    {"code": "N13", "name": "Simpang Jeram", "parl": "P145", "parl_name": "Bakri", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Town", "winner_2022": "PH-AMANAH", "incumbent_2022": "Salahuddin Ayub (d. 2023; PH retained by-elec)"},
    {"code": "N14", "name": "Bukit Naning", "parl": "P145", "parl_name": "Bakri", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Fuad Tukirin"},
    {"code": "N15", "name": "Maharani", "parl": "P146", "parl_name": "Muar", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Town", "winner_2022": "PN-PAS", "incumbent_2022": "Abdul Aziz Talib"},
    {"code": "N16", "name": "Sungai Balang", "parl": "P146", "parl_name": "Muar", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Selamat Takim"},
    {"code": "N17", "name": "Semerah", "parl": "P147", "parl_name": "Parit Sulong", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Mohd Fared Mohd Khalid"},
    {"code": "N18", "name": "Sri Medan", "parl": "P147", "parl_name": "Parit Sulong", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Zulkurnain Kamisan"},
    {"code": "N19", "name": "Yong Peng", "parl": "P148", "parl_name": "Ayer Hitam", "region": "Muar-Batu Pahat", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Town", "winner_2022": "BN-MCA", "incumbent_2022": "Ling Tian Soon"},
    {"code": "N20", "name": "Semarang", "parl": "P148", "parl_name": "Ayer Hitam", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Samsol Bari Jamali"},
    {"code": "N21", "name": "Parit Yaani", "parl": "P149", "parl_name": "Sri Gading", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Mohd Najib Samuri"},
    {"code": "N22", "name": "Parit Raja", "parl": "P149", "parl_name": "Sri Gading", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Nor Rashidah Ramli"},
    {"code": "N23", "name": "Penggaram", "parl": "P150", "parl_name": "Batu Pahat", "region": "Muar-Batu Pahat", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Urban", "winner_2022": "PH-DAP", "incumbent_2022": "Gan Peck Cheng"},
    {"code": "N24", "name": "Senggarang", "parl": "P150", "parl_name": "Batu Pahat", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Mohd Yusla Ismail"},
    {"code": "N25", "name": "Rengit", "parl": "P150", "parl_name": "Batu Pahat", "region": "Muar-Batu Pahat", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Mohd Puad Zarkashi"},

    # N26-N37: Simpang Renggam / Kluang / Sembrong / Mersing / Tenggara / Kota Tinggi
    {"code": "N26", "name": "Machap", "parl": "P151", "parl_name": "Simpang Renggam", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Semi-urban", "winner_2022": "BN-UMNO", "incumbent_2022": "Onn Hafiz Ghazi (now MB)"},
    {"code": "N27", "name": "Layang-Layang", "parl": "P151", "parl_name": "Simpang Renggam", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Abd Mutalip"},
    {"code": "N28", "name": "Mengkibol", "parl": "P152", "parl_name": "Kluang", "region": "Mersing-Kluang", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Urban", "winner_2022": "PH-DAP", "incumbent_2022": "Chew Chong Sin"},
    {"code": "N29", "name": "Mahkota", "parl": "P152", "parl_name": "Kluang", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Semi-urban", "winner_2022": "BN-UMNO", "incumbent_2022": "Sharifah Azizah (orig.); BN retained by-elec 2024"},
    {"code": "N30", "name": "Paloh", "parl": "P153", "parl_name": "Sembrong", "region": "Mersing-Kluang", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Town", "winner_2022": "BN-MCA", "incumbent_2022": "Lee Ting Han"},
    {"code": "N31", "name": "Kahang", "parl": "P153", "parl_name": "Sembrong", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Rural", "winner_2022": "BN-MIC", "incumbent_2022": "Vidyananthan Ramanadhan"},
    {"code": "N32", "name": "Endau", "parl": "P154", "parl_name": "Mersing", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "PN-BERSATU", "incumbent_2022": "Alwiyah Talib"},
    {"code": "N33", "name": "Tenggaroh", "parl": "P154", "parl_name": "Mersing", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin4", "urbanisation": "Rural", "winner_2022": "BN-MIC", "incumbent_2022": "Raven Kumar Krishnasamy"},
    {"code": "N34", "name": "Panti", "parl": "P155", "parl_name": "Tenggara", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Hahasrin Hashim"},
    {"code": "N35", "name": "Pasir Raja", "parl": "P155", "parl_name": "Tenggara", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Rashidah Ismail"},
    {"code": "N36", "name": "Sedili", "parl": "P156", "parl_name": "Kota Tinggi", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Muszaidi Makmor"},
    {"code": "N37", "name": "Johor Lama", "parl": "P156", "parl_name": "Kota Tinggi", "region": "Mersing-Kluang", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Norlizah Noh"},

    # N38-N56: Pengerang / Tebrau / Pasir Gudang / JB / Pulai / Iskandar Puteri / Kulai / Pontian / Tanjung Piai
    {"code": "N38", "name": "Penawar", "parl": "P157", "parl_name": "Pengerang", "region": "JB metro", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Industrial-rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Fauziah Misri"},
    {"code": "N39", "name": "Tanjung Surat", "parl": "P157", "parl_name": "Pengerang", "region": "JB metro", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Aznan Tamin"},
    {"code": "N40", "name": "Tiram", "parl": "P158", "parl_name": "Tebrau", "region": "JB metro", "majority": "Malay", "malay_bin": "bin3", "urbanisation": "Suburban", "winner_2022": "BN-UMNO", "incumbent_2022": "Azizul Bachok"},
    {"code": "N41", "name": "Puteri Wangsa", "parl": "P158", "parl_name": "Tebrau", "region": "JB metro", "majority": "Mixed", "malay_bin": "bin2", "urbanisation": "Urban", "winner_2022": "MUDA", "incumbent_2022": "Amira Aisya"},
    {"code": "N42", "name": "Johor Jaya", "parl": "P159", "parl_name": "Pasir Gudang", "region": "JB metro", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Urban", "winner_2022": "PH-DAP", "incumbent_2022": "Liow Cai Tung"},
    {"code": "N43", "name": "Permas", "parl": "P159", "parl_name": "Pasir Gudang", "region": "JB metro", "majority": "Mixed", "malay_bin": "bin2", "urbanisation": "Urban", "winner_2022": "BN-UMNO", "incumbent_2022": "Baharudin Mohd Taib"},
    {"code": "N44", "name": "Larkin", "parl": "P160", "parl_name": "Johor Bahru", "region": "JB metro", "majority": "Mixed", "malay_bin": "bin2", "urbanisation": "Urban", "winner_2022": "BN-UMNO", "incumbent_2022": "Mohd Hairi Mad Shah"},
    {"code": "N45", "name": "Stulang", "parl": "P160", "parl_name": "Johor Bahru", "region": "JB metro", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Urban", "winner_2022": "PH-DAP", "incumbent_2022": "Andrew Chen Kah Eng"},
    {"code": "N46", "name": "Perling", "parl": "P161", "parl_name": "Pulai", "region": "JB metro", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Urban", "winner_2022": "PH-DAP", "incumbent_2022": "Liew Chin Tong"},
    {"code": "N47", "name": "Kempas", "parl": "P161", "parl_name": "Pulai", "region": "JB metro", "majority": "Mixed", "malay_bin": "bin2", "urbanisation": "Urban", "winner_2022": "BN-UMNO", "incumbent_2022": "Ramlee Bohani"},
    {"code": "N48", "name": "Skudai", "parl": "P162", "parl_name": "Iskandar Puteri", "region": "JB metro", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Urban", "winner_2022": "PH-DAP", "incumbent_2022": "Marina Ibrahim"},
    {"code": "N49", "name": "Kota Iskandar", "parl": "P162", "parl_name": "Iskandar Puteri", "region": "JB metro", "majority": "Malay", "malay_bin": "bin3", "urbanisation": "Suburban", "winner_2022": "BN-UMNO", "incumbent_2022": "Pandak Ahmad"},
    {"code": "N50", "name": "Bukit Permai", "parl": "P163", "parl_name": "Kulai", "region": "JB metro", "majority": "Mixed", "malay_bin": "bin2", "urbanisation": "Suburban", "winner_2022": "BN-UMNO", "incumbent_2022": "Mohd Jafni Md Shukor"},
    {"code": "N51", "name": "Bukit Batu", "parl": "P163", "parl_name": "Kulai", "region": "JB metro", "majority": "Mixed", "malay_bin": "bin2", "urbanisation": "Suburban", "winner_2022": "PH-PKR", "incumbent_2022": "Arthur Chong Sen Sern"},
    {"code": "N52", "name": "Senai", "parl": "P163", "parl_name": "Kulai", "region": "JB metro", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Town", "winner_2022": "PH-DAP", "incumbent_2022": "Wong Bor Yang"},
    {"code": "N53", "name": "Benut", "parl": "P164", "parl_name": "Pontian", "region": "JB metro", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Hasni Mohammad (former MB)"},
    {"code": "N54", "name": "Pulai Sebatang", "parl": "P164", "parl_name": "Pontian", "region": "JB metro", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Hasrunizah Hassan"},
    {"code": "N55", "name": "Pekan Nanas", "parl": "P165", "parl_name": "Tanjung Piai", "region": "JB metro", "majority": "Chinese", "malay_bin": "bin1", "urbanisation": "Town", "winner_2022": "BN-MCA", "incumbent_2022": "Tan Eng Meng"},
    {"code": "N56", "name": "Kukup", "parl": "P165", "parl_name": "Tanjung Piai", "region": "JB metro", "majority": "Malay", "malay_bin": "bin5", "urbanisation": "Rural", "winner_2022": "BN-UMNO", "incumbent_2022": "Jefridin Atan"},
]

assert len(DUNS) == 56, f"Expected 56 DUNs, got {len(DUNS)}"

# Lookup helpers
DUN_BY_CODE = {d["code"]: d for d in DUNS}

def coalition_from_winner(winner_2022: str) -> str:
    """Map the 2022-winner string to a v2.2 §1 coalition tag."""
    if winner_2022.startswith("BN"):
        return "BN"
    if winner_2022.startswith("PH"):
        return "PH"
    if winner_2022.startswith("PN"):
        return "PN"
    if winner_2022.startswith("MUDA"):
        return "MUDA"
    return "IND"
