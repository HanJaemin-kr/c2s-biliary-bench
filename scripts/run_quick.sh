#!/usr/bin/env bash
# Download the data, run the model and score it, keeping every file inside
# this project folder (the model goes to data/hf, not the shared ~/.cache).
# Extra arguments are passed to 02_predict.py, for example:
#   bash scripts/run_quick.sh --max-cells-per-type 0 --cancer-type all
set -euo pipefail
cd "$(dirname "$0")/.."
export HF_HOME="$PWD/data/hf"
PY=.venv/bin/python

[ -f data/gse125449.h5ad ] || "$PY" scripts/01_download.py
echo "STEP predict $(date +%T)"
"$PY" scripts/02_predict.py "$@"
echo "STEP evaluate $(date +%T)"
"$PY" scripts/03_evaluate.py
echo "ALL_DONE $(date +%T)"
