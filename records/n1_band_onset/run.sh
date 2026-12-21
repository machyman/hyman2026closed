#!/bin/sh
# Platform: ChatGPT
# Vendor: OpenAI
# Model: GPT-6 (exact deployment ID unavailable)
# Mode: Codex Work Mode
set -eu
cd "$(dirname "$0")"
s=MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL
work=$(mktemp -d ./rerun.XXXXXX)
echo "Output directory $work"
source_dir=${1:-source}
g++ -O3 -std=c++17 -Wall -Wextra -fopenmp -fsanitize=undefined -fno-sanitize-recover=undefined "${s}_code_2.cpp" -o "$work/recount"
OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} "$work/recount" > "$work/recount.txt"
cmp "$work/recount.txt" evidence/full-recount.txt
python3 -u "${s}_code_1.py" "$source_dir" "$work/recount.txt" "$work/grids" > "$work/primary.log"
diff -r "$work/grids" evidence/grids
python3 -u "${s}_code_3.py" "$source_dir" "$work/grids" > "$work/independent.log"
tail -n 1 "$work/primary.log"
tail -n 4 "$work/independent.log"
echo 'PASS both methods and recount'
