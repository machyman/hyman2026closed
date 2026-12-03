#!/bin/sh
# S27 logged regeneration of the deposited outputs that MACR round 2 found stale (A2), plus the new S27 assets.
# Usage: sh regen_s27.sh SCRIPTS_DIR DATA_DIR OUT_DIR
set -e
S="$1"; D="$2"; O="$3"
mkdir -p "$O"
echo "== $(date -u +%Y-%m-%dT%H:%M:%SZ) python $(python3 -I -c 'import sys;print(sys.version.split()[0])')"
python3 -I -c 'import mpmath, sympy, numpy, matplotlib, primecountpy; print("mpmath", mpmath.__version__, "sympy", sympy.__version__, "numpy", numpy.__version__, "matplotlib", matplotlib.__version__)'
echo "== e1_offendpoint.py";       python3 -I "$S/e1_offendpoint.py" "$O/e1_offendpoint.json" | tail -3
echo "== ll_constants_s12.py";     python3 -I "$S/ll_constants_s12.py" "$D/ll_moments.json" "$O/ll_constants_s12.json" | tail -3
echo "== luque_lacasa.py";         python3 -I "$S/luque_lacasa.py" "$D/compare_endpoints.json" "$O/luque_lacasa.json" | tail -3
echo "== berger_g2_check.py";      python3 -I "$S/berger_g2_check.py" "$O/berger_g2_check.json"
echo "== cor32_dusart_certificate.py"; python3 -I "$S/cor32_dusart_certificate.py" "$D/exact_counts.json" 10000 "$O/cor32_dusart_certificate.json"
echo "== coeff_asymptotics.py";    python3 -I "$S/coeff_asymptotics.py" 80 "$O/coeff_asymptotics.json" | tail -4
echo "== hero_coords.py";          python3 -I "$S/hero_coords.py" "$D/exact_counts.json" "$O/hero_coords.json" > /dev/null
echo "== done $(date -u +%Y-%m-%dT%H:%M:%SZ)"
