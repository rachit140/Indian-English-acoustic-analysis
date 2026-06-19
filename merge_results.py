"""
Merge Praat Results into Analysis-Ready CSV
--------------------------------------------
Combines your 4 Praat output CSVs + board info from the mapping file
into a single praat_data_template.csv for the professor's analysis script.

USAGE:
    python merge_results.py

Put this script in the same folder as:
  - voice_recordings/student_id_mapping.csv
  - thanks_pre_results.csv
  - thanks_post_results.csv
  - there_pre_results.csv
  - there_post_results.csv
"""

import pandas as pd
import os

# Load student mapping (has board info)
mapping = pd.read_csv("voice_recordings/student_id_mapping.csv")
mapping = mapping[["student_id", "name", "roll", "board"]].copy()

# Load 4 Praat result CSVs
files = {
    "thanks_pre":  "thanks_pre_results.csv",
    "thanks_post": "thanks_post_results.csv",
    "there_pre":   "there_pre_results.csv",
    "there_post":  "there_post_results.csv",
}

merged = mapping.copy()

for key, fname in files.items():
    if not os.path.exists(fname):
        print(f"WARNING: {fname} not found - skipping")
        continue

    df = pd.read_csv(fname)
    # Extract student ID from filename column (e.g. S001_thanks_pre)
    df["student_id"] = df["filename"].str.extract(r"(S\d+)")
    df = df.rename(columns={
        "duration_ms": f"{key}_duration",
        "cog_hz":      f"{key}_cog"
    })[["student_id", f"{key}_duration", f"{key}_cog"]]

    merged = merged.merge(df, on="student_id", how="left")
    print(f"Loaded {fname}: {len(df)} rows")

# Rename to exact column names the professor's script expects
merged = merged.rename(columns={
    "thanks_pre_duration":  "thanks_pre_duration",
    "thanks_post_duration": "thanks_post_duration",
    "thanks_pre_cog":       "thanks_pre_cog",
    "thanks_post_cog":      "thanks_post_cog",
    "there_pre_duration":   "there_pre_duration",
    "there_post_duration":  "there_post_duration",
    "there_pre_cog":        "there_pre_cog",
    "there_post_cog":       "there_post_cog",
})

merged.to_csv("praat_data_template.csv", index=False)
print(f"\nSaved: praat_data_template.csv ({len(merged)} students)")
print(f"Columns: {list(merged.columns)}")
print("\nBoard distribution:")
print(merged["board"].value_counts().to_string())
print("\nNext step: python3 analyze_praat_by_board.py praat_data_template.csv")
