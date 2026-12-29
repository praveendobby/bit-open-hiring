# bit-open-hiring

Weekly tasks, baseline exercises, and project documentation for the BIT Open Hiring Challenges 2025–29 program.

## Student Details

| Field | Detail |
|---|---|
| **Student Name** | PRAVEEN M |
| **Student ID** | 2025UAD1169 |
| **Register Number** | 7376252AD280 |
| **Email ID** | `praveenm.ad25@bitsathy.ac.in` |
| **Department** | Artificial Intelligence and Data Science (II Year) |
| **Learning Mode** | Project-Based Learning (PBL) |
| **College** | Bannari Amman Institute of Technology, Sathyamangalam |
| **Programme** | Open Hiring Challenges 2025–29 |

## Registered Challenges — Week 1 Overview

**Reporting Period:** Week 1 (21.12.2026 – 26.12.2026) | **Final Extended Deadline:** 29.12.2026, 12:00 PM IST

| Domain | Organization & Challenge | Mandatory Week 1 Task | Folder | Report (PDF) |
|---|---|---|---|---|
| **Domain 1 — AI & Data Intelligence** | Fractal Analytics — *Fractal Data Science / Analytics Challenges* (Event #10 / Task #29) | Create a GitHub repository and record baseline results | [`fractal/`](fractal/) | [`Fractal_Analytics_Week1.pdf`](reports/Fractal_Analytics_Week1.pdf) |
| **Domain 2 — Software Development & Cloud Technologies** | Capgemini — *Sparkathon India* (Event #64 / Task #84) | Create GitHub repository and record baseline results | [`capgemini/`](capgemini/) | [`Capgemini_Week1.pdf`](reports/Capgemini_Week1.pdf) |
| **Domain 3 — Emerging Technologies** | Qualcomm — *Snapdragon AI Lab Build & Present Challenge 2026* (Event #92 / Task #81) | Create project log and record baseline results | [`qualcomm/`](qualcomm/) | [`Qualcomm_Week1.pdf`](reports/Qualcomm_Week1.pdf) |

A consolidated report matching the official BIT template verbatim (all 3 domains in one file) is also available at [`reports/BIT_Open_Hiring_Week1_Consolidated_Report.pdf`](reports/BIT_Open_Hiring_Week1_Consolidated_Report.pdf).

## Repository Structure

```text
bit-open-hiring/
├── README.md
├── .gitignore
├── fractal/
│   ├── README.md
│   ├── baseline.ipynb
│   ├── baseline_script.py
│   ├── results/
│   │   ├── baseline_metrics.png
│   │   ├── baseline_output.txt
│   │   ├── baseline_results.md
│   │   └── environment_check.txt
│   └── screenshots/
├── capgemini/
│   ├── README.md
│   ├── baseline.py
│   ├── test_baseline.py
│   ├── results/
│   │   ├── baseline_results.md
│   │   ├── environment_check.txt
│   │   └── test_output.txt
│   └── screenshots/
├── qualcomm/
│   ├── README.md
│   ├── project-log.md
│   ├── cli_practice.sh
│   ├── system_audit.py
│   ├── results/
│   │   ├── baseline_results.md
│   │   ├── cli_practice_output.txt
│   │   └── system_info.txt
│   └── screenshots/
├── reports/
│   ├── Fractal_Analytics_Week1.pdf
│   ├── Capgemini_Week1.pdf
│   ├── Qualcomm_Week1.pdf
│   └── BIT_Open_Hiring_Week1_Consolidated_Report.pdf
└── screenshots/
    └── README.md
```

## Verification Summary (Week 1)

- **Fractal Analytics (`fractal/`):** `baseline.ipynb` executed end-to-end via `jupyter nbconvert --execute` (0 errors, 7/7 assertions passed, `baseline_metrics.png` generated); `baseline_script.py` executed cleanly.
- **Capgemini Sparkathon India (`capgemini/`):** `baseline.py` executed cleanly (prime benchmark up to 10,000 found 1,229 primes in 3.441 ms); `test_baseline.py` passed **7/7 unit tests**.
- **Qualcomm Snapdragon AI Lab (`qualcomm/`):** Structured `project-log.md` completed for Days 1–5; read-only `system_audit.py` and sandboxed `cli_practice.sh` executed cleanly with verified SHA-256 copy check (`YES`).
- **Security hygiene:** No API keys, passwords, tokens, or private files are committed.
