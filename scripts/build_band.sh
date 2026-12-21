#!/bin/sh
# S68 (R-66.2; from S66 P4): certified two-scale band. Runs the two certificates, the independent checks and the three
# planted faults, in order. About 6 minutes. Needs python-flint and mpmath.
# Usage: sh build_band.sh DIR EXACT_COUNTS_JSON   (DIR = a folder holding the four band scripts)
set -e
D="$1"
X="$2"
python3 -I "$D/band_model_certificate.py" "$D/band_model_cert.json"
python3 -I "$D/band_arith_certificate.py" "$X" "$D/band_arith_cert.json" --kmax 10000
python3 -I "$D/band_check.py" "$D"
# planted faults: each command exits 0 only if its fault was caught
python3 -I "$D/band_model_certificate.py" "$D/band_model_cert_planted.json" --plant shift_phi
python3 -I "$D/band_check.py" "$D" --plant drop_cubic
python3 -I "$D/band_check.py" "$D" --plant shrink_eps
python3 -I "$D/sharp_c2_certificate.py" "$D/band_model_certificate.py" "$D/sharp_c2_cert.json"
python3 -I "$D/sharp_c2_certificate.py" "$D/band_model_certificate.py" "$D/sharp_c2_cert_planted.json" --plant inflate
echo "S68 build: all certificates passed and all planted faults were caught"
