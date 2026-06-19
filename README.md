# 🎙️ Acoustic Analysis of /θ/ and /ð/ Sounds in Indian English

> A pre and post intervention study analyzing dental fricative sounds in Indian English  
> using Praat acoustic analysis and Python-based statistical pipeline.

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Praat](https://img.shields.io/badge/Praat-6.4.67-green)](https://www.praat.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.0-150458?logo=pandas)](https://pandas.pydata.org)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Research%20Paper%20In%20Progress-orange)]()

---

## 📌 Overview

This repository contains the complete data pipeline for an acoustic phonetics research paper
analyzing how Indian English speakers produce the dental fricative sounds **/θ/** (as in "thanks")
and **/ð/** (as in "there") — before and after a pronunciation intervention.

The study involves **124 students** from three school board backgrounds:
- **ISC** (n=26)
- **CBSE** (n=84)
- **State Board** (n=14)

---

## 🔬 Research Question

Do Indian English speakers produce /θ/ and /ð/ as dental fricatives (like RP English)
or as dental plosives (influenced by their mother tongue)?  
Does a pronunciation intervention improve their production — and does school board background matter?

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core scripting and automation |
| Pandas | Data cleaning, merging, delta computation |
| Matplotlib | Boxplot visualizations |
| Scipy | Paired t-test, Shapiro-Wilk, Kruskal-Wallis |
| Statsmodels | One-way ANOVA, Tukey HSD, effect sizes |
| Pydub + FFmpeg | Bulk audio format conversion |
| Praat | Acoustic feature extraction (COG, Duration) |
| Gdown | Automated Google Drive downloading |
| ReportLab | PDF report generation |

---

## 📁 Repository Structure

```
indian-english-acoustic-analysis/
│
├── scripts/
│   ├── download_voices.py          # Download audio from Google Drive CSV links
│   ├── prepare.py                  # Convert & rename all audio files to wav
│   ├── merge_results.py            # Merge Praat CSVs + board info into one dataset
│   └── analyze_praat_by_board.py   # Full statistical analysis (professor's script)
│
├── praat/
│   └── batch_cog_duration.praat    # Praat script for batch COG + Duration extraction
│
├── data/
│   └── sample/
│       └── sample_data.csv         # Sample dataset (anonymized) for reference
│
├── results/
│   ├── praat_data_template.csv         # Clean merged dataset (124 students)
│   ├── praat_data_with_deltas.csv      # Dataset with delta scores
│   └── praat_board_analysis_results.txt # Full statistical output
│
├── charts/
│   ├── thanks_cog_by_board.png         # COG change for /θ/ by board
│   ├── there_cog_by_board.png          # COG change for /ð/ by board
│   ├── thanks_duration_by_board.png    # Duration change for /θ/ by board
│   └── there_duration_by_board.png     # Duration change for /ð/ by board
│
├── MTI_Voice_Analysis_Report.pdf   # Full research report
├── requirements.txt                # Python dependencies
└── README.md
```

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/indian-english-acoustic-analysis.git
cd indian-english-acoustic-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

Also install FFmpeg:
- **Windows**: Download from https://ffmpeg.org and add to PATH
- **Mac**: `brew install ffmpeg`

### 3. Prepare audio files
```bash
python scripts/prepare.py
```
Converts all mixed audio formats (.m4a, .mp3, .ogg) to .wav and renames them systematically.

### 4. Extract acoustic features in Praat
Open Praat → New Praat Script → paste `praat/batch_cog_duration.praat` → Run  
Do this 4 times (thanks_pre, thanks_post, there_pre, there_post folders)

### 5. Merge results
```bash
python scripts/merge_results.py
```

### 6. Run statistical analysis
```bash
python scripts/analyze_praat_by_board.py results/praat_data_template.csv
```

---

## 📊 Key Results

| Word | Measure | Pre (Hz) | Post (Hz) | Change |
|------|---------|----------|-----------|--------|
| Thanks (/θ/) | COG | 1143.2 | 1437.4 | **+294.2 Hz ↑** |
| There (/ð/) | COG | 1186.4 | 1285.6 | **+99.2 Hz ↑** |

**Board-wise COG improvement for /θ/ in "thanks":**

| Board | Pre COG | Post COG | Change |
|-------|---------|----------|--------|
| CBSE | 1080.2 Hz | 1211.4 Hz | +131.2 Hz |
| ISC | 1727.9 Hz | 2251.4 Hz | +523.5 Hz |
| State | 804.3 Hz | 1464.1 Hz | +659.8 Hz |

> Higher COG = more fricative-like (closer to standard RP pronunciation)

---

## 📈 Charts

| /θ/ COG Change | /ð/ COG Change |
|---|---|
| ![thanks cog](charts/thanks_cog_by_board.png) | ![there cog](charts/there_cog_by_board.png) |

---

## 🔍 Findings

- ✅ All board groups showed **improved COG** post-intervention for /θ/
- ✅ **State board students** showed the highest gains (+659 Hz for /θ/, +1094 Hz for /ð/)
- ✅ **ISC students** had the strongest baseline pronunciation
- ✅ **Duration** showed no change — temporal features are more resistant to intervention
- ✅ **/ð/ is harder to modify** than /θ/ — voiced fricatives pose greater challenge

---

## 📄 Research Paper

This repository supports an ongoing research paper (in progress).  
Full report available: [`MTI_Voice_Analysis_Report.pdf`](MTI_Voice_Analysis_Report.pdf)

---

## 🤝 Acknowledgements

This research was conducted in collaboration with my professor at [Your University Name].  
Methodology inspired by: Mahmood et al. (2011) — *Acoustic Analysis of /θ/ and /ð/ Sounds in Pakistani English*

---

## 📬 Contact

**Rounak**  
B.Tech CSE (AI/ML & Data Science)  
[Your University]  
[Your LinkedIn] | [Your Email]

---

## 📜 License

MIT License — feel free to use the pipeline for your own acoustic research!
