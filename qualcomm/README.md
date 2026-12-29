# Domain 3 — Qualcomm Snapdragon AI Lab Build & Present (Week 1)

**Challenge:** Snapdragon AI Lab Build & Present Challenge 2026 (Event #92 / Task Doc Challenge #81)  
**Domain:** Domain 3 — Emerging Technologies  
**Student:** PRAVEEN M | **Student ID:** 2025UAD1169 | **Register No:** 7376252AD280  
**Mandatory Week 1 Task:** *Create project log and record baseline results*

## Files in This Folder

| File | Description |
|---|---|
| [`project-log.md`](project-log.md) | Structured Week 1 project log (Days 1–5) covering computing & digital safety baseline, lab safety rules, hardware/OS/file basics, CLI practice, and observations. |
| [`system_audit.py`](system_audit.py) | Safe, read-only Python script that logs OS, CPU, memory, disk, approved tools, and repo layout. |
| [`cli_practice.sh`](cli_practice.sh) | Reproducible POSIX CLI exercise (`pwd`, `mkdir -p`, `cat`, `cp`, `mv`, `ls -lh`, `wc -l`, `grep -n`, `find`, `stat`, `sha256sum`, `cmp`). |
| [`results/system_info.txt`](results/system_info.txt) | Real captured output from running `system_audit.py`. |
| [`results/cli_practice_output.txt`](results/cli_practice_output.txt) | Real captured output from running `cli_practice.sh`. |
| [`results/baseline_results.md`](results/baseline_results.md) | Concise summary of baseline observations and safety notes. |
| [`screenshots/`](screenshots/) | Genuine screenshots of the project log, CLI/system output, and GitHub repository. |

## Important Environment Note

All system metrics and CLI outputs in Week 1 were genuinely captured inside the **Linux `x86_64` development environment** (`Linux-6.18.65-x86_64-with-glibc2.39`) used for computing/OS fundamentals — **not** on a physical Qualcomm Snapdragon NPU hardware kit.

## How to Run Locally

```bash
cd qualcomm
python3 system_audit.py
bash cli_practice.sh
```

## Week 2 Plan

- Study IP addresses, DNS, ports, and HTTP/HTTPS client-server communication.
- Draw a device/network communication diagram and submit the Week 2 network fundamentals worksheet using an approved simulator or sample environment.
