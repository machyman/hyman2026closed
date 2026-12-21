#!/bin/sh
# regen_all.sh -- regenerate every deposited output of hyman2026closed and log the run.
#
# Usage (from the repository root):
#   sh regen_all.sh [OUTDIR]          # default OUTDIR = regen_out
#   FULL=1 sh regen_all.sh [OUTDIR]   # also recompute the exact prime counts to 10^18
#                                     # (primecount; hours) and the sympy cross-check to 10^12
#
# Inputs are read from data/. Outputs (JSON and figure PDFs) are written to OUTDIR,
# never over data/ or paper/. Afterwards run
#   python3 compare_outputs.py data OUTDIR            (add --mode full after a FULL=1 run)
# to compare each regenerated JSON with the deposited one.
#
# Order matters: make_figs_s12.py also writes an older fig_ll_constants.pdf, which
# make_fig_ll_s34.py then replaces with the figure printed in the paper.
set -e
S=scripts
D=data
O="${1:-regen_out}"
mkdir -p "$O"
LOG="$O/regen_all.log"
: > "$LOG"
run() {
  name="$1"; shift
  echo "== $name" | tee -a "$LOG"
  t0=$(date +%s)
  "$@" >> "$LOG" 2>&1
  echo "   ok ($(( $(date +%s) - t0 )) s)" | tee -a "$LOG"
}
PY="python3 -I"
echo "== start $(date -u +%Y-%m-%dT%H:%M:%SZ)" | tee -a "$LOG"
$PY -c 'import mpmath, sympy, numpy, matplotlib, primecountpy, flint' || { echo "missing dependency: see requirements.txt" | tee -a "$LOG"; exit 1; }
$PY -c 'import sys, mpmath, sympy, numpy, matplotlib; print("python", sys.version.split()[0], "mpmath", mpmath.__version__, "sympy", sympy.__version__, "numpy", numpy.__version__, "matplotlib", matplotlib.__version__)' | tee -a "$LOG"

# 1. Exact counts (optional: slow) and tables built from them
if [ "${FULL:-0}" = "1" ]; then
  run exact_counts        $PY $S/exact_counts.py 18 "$O/exact_counts.json"
fi
run tables_v1_1_0         $PY $S/tables_v1_1_0.py $D/exact_counts.json "$O/tables_v1_1_0.json"
run two_scale_check       $PY $S/two_scale_check.py "$O/two_scale_check.json"
run check_compare_pi      $PY tools/check_compare_pi.py $D/compare_endpoints.json $D/exact_counts.json
run esm_closed_form       $PY $S/esm_closed_form_tables.py "$O/esm_closed_form_tables.json"

# 2. Closed forms, expansion coefficients and their checks
run asymptotics_model     $PY $S/asymptotics.py model 3 40 "$O/model_endpoints.json"
run e1_offendpoint        $PY $S/e1_offendpoint.py "$O/e1_offendpoint.json"
run coeff_asymptotics     $PY $S/coeff_asymptotics.py 80 "$O/coeff_asymptotics.json"
run ex02_general_weight   $PY $S/ex02_general_weight.py "$O/ex02_general_weight.json"
run j2_example            $PY $S/j2_example.py $S "$O/j2_example.json"
run n1_phase_divergence   $PY $S/n1_phase_divergence.py "$O/n1_phase.json"
run n2_optimal_truncation $PY $S/n2_optimal_truncation.py "$O/n2_trunc.json"
run offphase_1overK       $PY $S/offphase_1overK.py "$O/offphase_1overK.json"
run d_constant            $PY $S/d_constant.py "$O/d_constant.json"
run next_terms            $PY $S/next_terms.py "$O/next_terms.json"
run rinf_check            $PY $S/rinf_check.py "$O/rinf_check.json"
run borel_numerator       $PY $S/borel_numerator.py "$O/borel_numerator.json"
run borel_quotient        $PY $S/borel_quotient.py "$O/borel_quotient.json"
run lateral_sums          $PY $S/lateral_sums.py "$O/lateral_sums.json"
run zero_phases           $PY $S/zero_phases.py "$O/zero_phases.json"
run signed_errors         $PY $S/signed_errors.py "$O/signed_errors.json"
run useful_length         $PY $S/useful_length.py $D/exact_counts.json "$O/useful_length.json"
run berger_g2_check       $PY $S/berger_g2_check.py "$O/berger_g2_check.json"
run c2_closed_form        $PY $S/c2_closed_form.py
run n4_algebra            $PY $S/n4_algebra.py
run n5_control_closedform $PY $S/n5_control_closedform.py

# 3. Riemann hypothesis constants and the effective bound (Corollary 3.2)
run rh_constants          $PY $S/rh_constants.py $D/exact_counts.json 1000 "$O/rh_constants.json"
run cor32_certificate     $PY $S/cor32_certificate.py 1000 64 "$O/cor32_certificate.json"
run cor32_dusart          $PY $S/cor32_dusart_certificate.py $D/exact_counts.json 10000 "$O/cor32_dusart_certificate.json"
run models_gap            $PY $S/models_gap.py $D/exact_counts.json 1000 "$O/models_gap.json"
run rmodel_shift          $PY $S/rmodel_shift.py "$O/rmodel_shift.json"

# 4. Luque-Lacasa constants and fits
run ll_moments            $PY $S/ll_moments.py $D/compare_endpoints.json "$O/ll_moments.json"
run ll_constants_s12      $PY $S/ll_constants_s12.py $D/ll_moments.json "$O/ll_constants_s12.json"
run ll_identity_symbolic  $PY $S/ll_identity_symbolic.py
run ll_fits_s34           $PY $S/ll_fits_s34.py $D/ll_constants_s12.json "$O/ll_fits_s34.json" 7
run check_singular        $PY $S/check_singular.py
run check_singular2       $PY $S/check_singular2.py

# 5. Other sequences (ESM)
run esm_rratio_tables     $PY $S/esm_rratio_tables.py "$O/esm_rratio_tables.json"
run rratio_endpoints      $PY $S/rratio_endpoints.py "$O/rratio_endpoints.json"
run rratio_recompute      $PY $S/rratio_recompute.py $D/compare_endpoints.json "$O/rratio_recompute.json"
run tv_base100            $PY $S/tv_base100.py

# 6. Second program and further checks
if [ "${FULL:-0}" = "1" ]; then
  run s13_crosschecks     $PY $S/s13_crosschecks.py $D/exact_counts.json $D/rh_constants.json 1000000000000 "$O/s13_crosschecks.json"
fi
run s14_checks            $PY $S/s14_checks.py "$O/s14_checks.json"
run s17_checks            $PY $S/s17_checks.py "$O/s17_checks.json"

# 7. Figures (written to OUTDIR)
run hero_coords           $PY $S/hero_coords.py $D/exact_counts.json "$O/hero_coords.json"
# offgrid_counts.json (pi at half-integer cutoffs, about 20 minutes with offgrid_counts.py) is read as deposited data
run fig_hero_collapse     $PY $S/fig_hero_collapse.py $D/exact_counts.json $D/offgrid_counts.json "$O/fig_hero_collapse.pdf" "$O/hero_collapse.json"
run fig_headline          $PY $S/fig_headline.py "$O/coeff_asymptotics.json" "$O/fig_headline.pdf"
run fig_divergence        $PY $S/fig_divergence.py $D/exact_counts.json "$O/fig_divergence.pdf" "$O/fig_divergence.json"
run fig_Pd_sawtooth       $PY $S/fig_Pd_sawtooth.py "$O/Pd_sawtooth.pdf"
run fig_sawtooth_exact    $PY $S/fig_sawtooth_exact.py $D/exact_counts.json "$O/fig_sawtooth_exact.pdf" "$O/sawtooth_exact.json"
run crosscheck_s25        $PY $S/crosscheck_s25.py "$O/sawtooth_exact.json"
run make_figs_s12         $PY $S/make_figs_s12.py $D/rh_constants.json $D/exact_counts.json $D/ll_constants_s12.json "$O"
run make_fig_ll_s34       $PY $S/make_fig_ll_s34.py $D/ll_constants_s12.json $D/ll_fits_s34.json "$O"

# 4b. Certified two-scale band (Corollary 3.4 [cor:band]; about 3 minutes). The certificates read and write one
# folder, so they are copied there; scripts/build_band.sh also runs their planted faults.
mkdir -p "$O/band"
cp $S/band_model_certificate.py $S/band_arith_certificate.py $S/band_check.py "$O/band/"
run band_model            $PY "$O/band/band_model_certificate.py" "$O/band/band_model_cert.json"
run band_arith            $PY "$O/band/band_arith_certificate.py" $D/exact_counts.json "$O/band/band_arith_cert.json" --kmax 10000
run band_check            $PY "$O/band/band_check.py" "$O/band"
cp "$O/band/band_model_cert.json" "$O/band/band_arith_cert.json" "$O/band/band_check.json" "$O/"
run sharp_c2              $PY $S/sharp_c2_certificate.py "$O/band/band_model_certificate.py" "$O/sharp_c2_cert.json"

# 8. Printed numbers of the main paper against the regenerated outputs (NUMBER_LEDGER.csv; RCS1 W6, 2026-12-14)
run check_ledger          $PY tools/check_ledger.py "$O"

echo "== done $(date -u +%Y-%m-%dT%H:%M:%SZ)" | tee -a "$LOG"
