# Project Log — Qualcomm Snapdragon AI Lab Build & Present Challenge 2026

| Field | Detail |
|---|---|
| **Student Name** | PRAVEEN M |
| **Student ID** | 2025UAD1169 |
| **Register Number** | 7376252AD280 |
| **Department / Year** | Artificial Intelligence and Data Science / II Year (PBL) |
| **Challenge** | Snapdragon AI Lab Build & Present Challenge 2026 (Event #92 / Task #81) |
| **Domain** | Domain 3 — Emerging Technologies |
| **Reporting Week** | Week 1 (21.12.2026 – 26.12.2026) |
| **Mandatory Deliverable** | Create project log and record baseline results |
| **Repository** | `https://github.com/praveendobby/bit-open-hiring` |

> **Environment Transparency Note:** Week 1 hardware/OS/CLI exercises were executed inside a Linux `x86_64` cloud development environment (`Linux-6.18.65-x86_64`). No physical Snapdragon AI Lab dev kit or NPU benchmark is claimed for Week 1.

---

## Day 1 — Baseline Assessment in Computing & Digital Safety

**Focus:** Assess foundational computing knowledge and safe digital engineering habits.

*Note: Recorded as an honest self-assessment checklist (not an externally graded portal quiz score).*

| Topic Area | Baseline Check / Principle | Current Confidence | Notes |
|---|---|---|---|
| Computing Fundamentals | CPU vs. RAM vs. persistent storage roles | Solid | Verified in Day 3 system audit (`4` vCPUs, `15 GiB` RAM, `97.87 GiB` disk). |
| Operating System Concepts | Kernel, shell, user-space processes, POSIX file tree | Developing → Good | Practised file tree inspection and read-only OS queries. |
| Digital & Credential Safety | Never commit API keys, passwords, or `.env` secrets to Git | Solid | Added `.gitignore` protecting `.env`, `*.pem`, `*.key`. |
| Safe Scripting Habits | Avoid destructive commands (`rm -rf` on dynamic unvalidated paths) | Good | Used `mktemp -d` + `trap` cleanup inside `cli_practice.sh`. |
| AI / Edge Hardware Context | Conceptual difference between cloud CPU/GPU and on-device NPU inference | Beginner | To be deepened in upcoming Snapdragon AI Lab weeks. |

---

## Day 2 — Approved Tools Setup & Lab Safety Rules

**Tools Verified (read-only check via [`system_audit.py`](system_audit.py)):**

| Tool | Status | Exact Version Observed | Path |
|---|---|---|---|
| `python3` | INSTALLED | `Python 3.12.16` | `/opt/pyenv/versions/3.12.16/bin/python3` |
| `git` | INSTALLED | `git version 2.56.1` | `/usr/bin/git` |
| `bash` | INSTALLED | `GNU bash, version 5.2.21(1)-release` | `/usr/bin/bash` |
| `node` | INSTALLED | `v22.23.5` | `/opt/nvm/current/bin/node` |
| `jupyter` | INSTALLED | `jupyter_core : 5.9.1` | `/opt/pyenv/versions/3.12.16/bin/jupyter` |

**Lab & Workspace Safety Rules Reviewed:**

1. Install and execute only approved developer tools from official package managers.
2. Never hard-code or commit secrets, tokens, or personal credentials in scripts or Git history.
3. Inspect shell scripts before execution; use least-privilege execution (no unnecessary `sudo`).
4. Isolate temporary practice files inside a disposable directory (`mktemp -d`) and clean up on exit.
5. Verify file integrity (`sha256sum` / `cmp`) when copying lab logs or baseline artifacts.

---

## Day 3 — Computer Hardware, Operating System & File Basics

Captured verbatim by running `python3 system_audit.py > results/system_info.txt`:

- **OS Platform:** `Linux-6.18.65-x86_64-with-glibc2.39`
- **Architecture / Kernel:** `x86_64` / Kernel `6.18.65`
- **Logical CPUs:** `4` (`INTEL(R) XEON(R) PLATINUM 8581C CPU @ 2.10GHz`)
- **Memory (RAM):** `15 GiB` total, `791 MiB` used, `14 GiB` available at capture time (`2026-12-29 03:38:34 UTC`)
- **Disk Storage (`bit-open-hiring` mount):** `97.87 GiB` total, `8.43 GiB` used, `84.43 GiB` free

**Key Technical Takeaway:**

- **CPU** executes instructions (general-purpose compute); **RAM** holds volatile active program data (~ns latency); **Disk/SSD** persists source code, logs, and datasets across reboots. Understanding these layers matters directly for Edge AI deployment on Snapdragon devices, where memory footprint and power budgets are much tighter than cloud Xeon servers.

---

## Day 4 — Command Line & File Navigation Practice

Executed [`cli_practice.sh`](cli_practice.sh) and saved full output to [`results/cli_practice_output.txt`](results/cli_practice_output.txt).

| Step | Commands Practised | Genuine Verified Observation |
|---|---|---|
| 1 | `mktemp -d`, `pwd`, `mkdir -p`, `ls -la` | Created nested `lab_notes/week1`, `experiments/baseline`, `logs` inside `/tmp/qualcomm_cli_week1_APCDOa`. |
| 2 | `cat << 'NOTE' > ...`, `echo ... > ...` | Created `safety_checklist.txt` (279 bytes, 5 lines) and `session.log` (51 bytes). |
| 3 | `cp`, `mv`, `ls -lh`, `wc -l` | Copied checklist to `experiments/baseline/safety_copy.txt`; renamed `session.log` → `week1_session.log`. |
| 4 | `grep -n`, `find` | Matched lines 2 & 3 containing `approved` / `API keys`; listed all 3 files sorted cleanly. |
| 5 | `stat -c "%a %n"`, `sha256sum` | Mode `644` (`rw-r--r--`); both files shared identical SHA-256 `9b218bbff74b4d0234b308398e00b15b8b6c1210006c77c0ea6a5fcbc1f123f0`. |
| 6 | `cmp -s` + `trap` cleanup | Byte-for-byte match verified (`YES`); temporary sandbox removed automatically on script exit. |

---

## Day 5 — Baseline Results Summary & Next Steps

### Week 1 Completion Status
- [x] Day 1 computing & digital safety baseline recorded
- [x] Day 2 approved developer tools verified & lab safety checklist documented
- [x] Day 3 real hardware/OS/storage audit executed and saved (`results/system_info.txt`)
- [x] Day 4 CLI & file navigation script executed and verified with SHA-256 (`results/cli_practice_output.txt`)
- [x] Day 5 project log completed and pushed to `praveendobby/bit-open-hiring`

### Challenges Faced & Learning Gained
- Initial `jupyter --version` output printed a header line (`Selected Jupyter core packages...`) rather than the version number; updated `system_audit.py` to parse the `jupyter_core` line directly.
- Reinforced safe Bash practices: `set -euo pipefail` stops scripts on any error, and `trap 'rm -rf "$SANDBOX"' EXIT` prevents leftover temp files.

### Week 2 Planned Work (Official Task Document)
- **Mandatory Task:** *Submit network fundamentals worksheet*
- Topics: IP addresses, DNS, ports, HTTP/HTTPS client-server model, device communication diagram, and observing sample traffic in an approved simulator/environment.
