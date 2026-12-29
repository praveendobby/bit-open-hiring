"""
Qualcomm Snapdragon AI Lab Build & Present Challenge 2026 — Week 1 System Audit
BIT Open Hiring Challenges 2025–29 | Domain 3: Emerging Technologies

Student Details:
    Name            : PRAVEEN M
    Student ID      : 2025UAD1169
    Register Number : 7376252AD280
    Department      : Artificial Intelligence and Data Science (II Year, PBL)
    College         : Bannari Amman Institute of Technology

Safely inspects read-only OS, CPU, memory, disk, and developer-tool details
to support Week 1 Day 3 (Hardware, OS & File Basics) and Day 5 (Project Log).
Does NOT read secrets, environment tokens, or private user files.
"""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def safe_cmd(cmd: list[str]) -> str:
    """Run a read-only system info command and return trimmed output."""
    try:
        return subprocess.check_output(
            cmd, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        return "unavailable"


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    disk = shutil.disk_usage(repo_root)

    print("=" * 72)
    print("QUALCOMM SNAPDRAGON AI LAB — WEEK 1 COMPUTING ENVIRONMENT AUDIT")
    print("Student: PRAVEEN M | Reg No: 7376252AD280 | Dept: AI & DS (II Year)")
    print(f"Captured (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print("=" * 72)
    print(
        "Note: Captured on the Linux development environment used for Week 1\n"
        "      CLI and OS fundamentals (not a physical Snapdragon NPU board)."
    )

    print("\n[1] Operating System & Kernel")
    print(f"  OS Platform    : {platform.platform()}")
    print(f"  System / Arch  : {platform.system()} / {platform.machine()}")
    print(f"  Kernel Release : {platform.release()}")

    print("\n[2] CPU & Memory Snapshot")
    print(f"  Logical CPUs   : {os.cpu_count()}")
    lscpu_model = [
        line.split(":", 1)[1].strip()
        for line in safe_cmd(["lscpu"]).splitlines()
        if line.startswith("Model name:")
    ]
    if lscpu_model:
        print(f"  CPU Model      : {lscpu_model[0]}")
    mem_out = safe_cmd(["free", "-h"])
    for line in mem_out.splitlines()[:2]:
        print(f"  {line}")

    print("\n[3] Storage Snapshot (Repository Mount)")
    gb = 1024 ** 3
    print(f"  Total Disk     : {disk.total / gb:.2f} GiB")
    print(f"  Used Disk      : {disk.used / gb:.2f} GiB")
    print(f"  Free Disk      : {disk.free / gb:.2f} GiB")

    print("\n[4] Approved Developer Tools Verification")
    for tool, args in [
        ("python3", ["--version"]),
        ("git", ["--version"]),
        ("bash", ["--version"]),
        ("node", ["--version"]),
        ("jupyter", ["--version"]),
    ]:
        path = shutil.which(tool)
        if path:
            lines = safe_cmd([tool, *args]).splitlines()
            if tool == "jupyter":
                ver = next((ln.strip() for ln in lines if "jupyter_core" in ln), lines[0])
            else:
                ver = lines[0]
            print(f"  - {tool:<10}: INSTALLED | {ver} ({path})")
        else:
            print(f"  - {tool:<10}: NOT FOUND")

    print("\n[5] File System Basics — Repository Directory Check")
    print(f"  Working Repo   : {repo_root}")
    for entry in sorted(repo_root.iterdir()):
        if entry.name == ".git":
            continue
        kind = "DIR " if entry.is_dir() else "FILE"
        print(f"  - [{kind}] {entry.name}")

    print("=" * 72)


if __name__ == "__main__":
    main()
