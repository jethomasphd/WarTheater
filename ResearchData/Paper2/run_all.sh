#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Paper 2 — Killed early, left damaged, counted short.
# One command rebuilds everything from the frozen v1.2 dataset:
#
#   bash run_all.sh
#
#   data/       daily.csv, institutional_figures.csv
#   output/     tables (4), figures (3, PNG + PDF), numbers (every quoted value)
#   manuscript/ paper2_manuscript.md (+ .docx if pandoc is installed)
#
# Deterministic: no random elements, no network access. About 30 seconds.
# ---------------------------------------------------------------------------
set -euo pipefail
cd "$(dirname "$0")"
export MPLBACKEND=Agg PYTHONHASHSEED=0 SOURCE_DATE_EPOCH=1786838400

echo "==> Paper 2: reproducible pipeline (dataset: ../releases/v1.2, frozen)"
for step in 00_build_data 01_finding1_timing 02_finding2_health_system \
            03_finding3_counted_short 04_build_manuscript; do
  echo "--> src/${step}.py"
  ( cd src && python3 "${step}.py" )
done
echo "==> Done. Read manuscript/paper2_manuscript.md (or .docx)."
