"""
Download Voice Files from Google Sheet CSV
--------------------------------------------
This script reads a CSV export of your Google Form responses
and downloads each "Thanks" and "There" recording link into
separate folders, numbered by row.

SETUP (run once in terminal/command prompt):
    pip install gdown pandas

HOW TO GET YOUR CSV:
    1. Open your Google Sheet
    2. File -> Download -> Comma Separated Values (.csv)
    3. Note the exact name of the columns containing the links
       (e.g. 'Pronounce "Thanks"' and 'Pronounce "There"')

USAGE:
    python download_voices.py
"""

import os
import re
import sys
import subprocess


def ensure_packages():
    for pkg in ("gdown", "pandas"):
        try:
            __import__(pkg)
        except ImportError:
            print(f"Installing {pkg}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])


ensure_packages()

import pandas as pd
import gdown


def extract_file_id(url):
    """Extract the Google Drive file ID from various link formats."""
    if not isinstance(url, str):
        return None

    patterns = [
        r"/file/d/([a-zA-Z0-9_-]+)",
        r"id=([a-zA-Z0-9_-]+)",
        r"/d/([a-zA-Z0-9_-]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def download_file(file_id, output_path):
    url = f"https://drive.google.com/uc?id={file_id}"
    try:
        gdown.download(url=url, output=output_path, quiet=False)
        return True
    except Exception as e:
        print(f"  ERROR downloading {file_id}: {e}")
        return False


def main():
    csv_path = input("Enter path to your CSV file (e.g. responses.csv): ").strip()
    df = pd.read_csv(csv_path)

    print("\nColumns found in your CSV:")
    for i, col in enumerate(df.columns):
        print(f"  [{i}] {col}")

    thanks_col_idx = int(input("\nEnter the column number for 'Pronounce Thanks': ").strip())
    there_col_idx = int(input("Enter the column number for 'Pronounce There': ").strip())

    thanks_col = df.columns[thanks_col_idx]
    there_col = df.columns[there_col_idx]

    os.makedirs("thanks_recordings", exist_ok=True)
    os.makedirs("there_recordings", exist_ok=True)

    log_rows = []

    for idx, row in df.iterrows():
        student_num = idx + 1
        print(f"\n--- Student {student_num} ---")

        # THANKS file
        thanks_url = row[thanks_col]
        thanks_id = extract_file_id(thanks_url)
        thanks_status = "skipped (no valid link)"
        if thanks_id:
            out_path = os.path.join("thanks_recordings", f"S{student_num:03d}_thanks")
            print(f"Downloading 'thanks' for student {student_num}...")
            success = download_file(thanks_id, out_path)
            thanks_status = "downloaded" if success else "failed"
        else:
            print(f"No valid 'thanks' link for student {student_num}, skipping.")

        # THERE file
        there_url = row[there_col]
        there_id = extract_file_id(there_url)
        there_status = "skipped (no valid link)"
        if there_id:
            out_path = os.path.join("there_recordings", f"S{student_num:03d}_there")
            print(f"Downloading 'there' for student {student_num}...")
            success = download_file(there_id, out_path)
            there_status = "downloaded" if success else "failed"
        else:
            print(f"No valid 'there' link for student {student_num}, skipping.")

        log_rows.append({
            "student_num": student_num,
            "thanks_status": thanks_status,
            "there_status": there_status,
        })

    # Save a log so you know which ones failed/skipped
    log_df = pd.DataFrame(log_rows)
    log_df.to_csv("download_log.csv", index=False)
    print("\n\nAll done! Check 'download_log.csv' for a summary of any failed/skipped files.")
    print("Recordings saved in 'thanks_recordings/' and 'there_recordings/' folders.")


if __name__ == "__main__":
    main()
