#!/usr/bin/env bash
# Qualcomm Snapdragon AI Lab Build & Present Challenge 2026 — Week 1 Day 4
# Safe Command-Line & File-Navigation Practical Exercise
# Creates a temporary sandbox directory, practises core POSIX CLI commands,
# verifies file permissions and checksums, and cleans up the sandbox.

set -euo pipefail

SANDBOX="$(mktemp -d /tmp/qualcomm_cli_week1_XXXXXX)"
trap 'rm -rf "$SANDBOX"' EXIT

echo "========================================================================"
echo "QUALCOMM WEEK 1 — DAY 4: COMMAND LINE & FILE NAVIGATION PRACTICE"
echo "Student: PRAVEEN M | Reg No: 7376252AD280 | Dept: AI & DS (II Year)"
echo "========================================================================"

echo ""
echo "[1] Print current sandbox path (pwd) and create nested directories (mkdir -p)"
cd "$SANDBOX"
pwd
mkdir -p lab_notes/week1 experiments/baseline logs
ls -la

echo ""
echo "[2] Create sample lab note and baseline log files (cat / echo redirection)"
cat << 'NOTE' > lab_notes/week1/safety_checklist.txt
Lab Safety Checklist — Week 1
1. Use only approved software tools and lab hardware.
2. Never commit API keys, passwords, or private tokens to Git.
3. Inspect scripts before running them with elevated permissions.
4. Keep workspace directories structured and backed up via Git.
NOTE
echo "timestamp=2026-12-28 status=OK mode=baseline_check" > logs/session.log

echo ""
echo "[3] Copy, move, and inspect files (cp, mv, ls -lh, wc -l)"
cp lab_notes/week1/safety_checklist.txt experiments/baseline/safety_copy.txt
mv logs/session.log logs/week1_session.log
ls -lh lab_notes/week1/ experiments/baseline/ logs/
wc -l lab_notes/week1/safety_checklist.txt

echo ""
echo "[4] Search text inside files (grep -n) and locate files (find)"
grep -n "approved\|API keys" lab_notes/week1/safety_checklist.txt
find . -type f | sort

echo ""
echo "[5] Check file permissions and integrity (stat / sha256sum)"
stat -c "%a %n" lab_notes/week1/safety_checklist.txt
sha256sum lab_notes/week1/safety_checklist.txt experiments/baseline/safety_copy.txt

echo ""
echo "[6] Read-only permission check & cleanup note"
echo "Copy matches original byte-for-byte: $(cmp -s lab_notes/week1/safety_checklist.txt experiments/baseline/safety_copy.txt && echo YES || echo NO)"
echo "Temporary sandbox will be removed cleanly on script exit."
echo "========================================================================"
