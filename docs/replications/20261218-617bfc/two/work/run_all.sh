#!/bin/bash
# Re-run every check.  Outputs: <name>.out (stdout) and <name>.err (stderr: numerical-library warnings only).
W=/tmp/claude-0/s/175749385865/scratchpad/round2/two/work
S=/tmp/claude-0/s/175749385865/scratchpad/round2/two/src
cd "$W" || exit 1
for f in partA_symbolic partA_numeric partB_identity partB_models partB_counterexamples partC_discriminator; do
  python3 -I "$W/$f.py" > "$W/$f.out" 2> "$W/$f.err"; echo "$f exit=$?"
done
python3 -I "$W/partA_fig1_check.py" "$S/grqc0211082/v4_x/emerge2.ps" > "$W/partA_fig1_check.out" 2> "$W/partA_fig1_check.err"; echo "partA_fig1_check exit=$?"
bash "$W/source_checks.sh" > "$W/source_checks.out" 2> "$W/source_checks.err"; echo "source_checks exit=$?"
{
P="python3 -I $W/page_locator.py"
$P $S/grqc0211082/v4.pdf 'no “beginning of time”' 'bounded away from zero in the past' 'Since they start as Einstein static' 'weak energy condition' 'only achieved asymptotically' 'only possible if K = +1' 'cannot be falsified'
$P $S/a2405/v2.pdf 'closes all such loopholes' 'is taken as the infimum' 'not parallel' 'Theorem 3 (amended BGV)' 'Lemma.' 'Theorem 4.' 'must, within general relativity, be either singular' 'is applicable to any spacetime'
$P $S/a2405/v1.pdf 'Theorem 3 (amended BGV)' 'translates into a violation'
$P $S/aux/gr-qc_0110012.pdf 'it is sufficient to adopt a much weaker assumption' 'is necessarily past-incomplete' 'What can lie beyond this boundary' 'some new physics is necessary' 'We do not require that this congruence be defined throughout'
$P $S/aux/2402.13031.pdf 'there is no conflict' 'A precise, nonambiguous hypothesis' 'closed (k = 1) universe' 'geodesically complete, flat'
$P $S/aux/2402.13031v1.pdf 'one may then argue that' 'such limits were not explicitly discussed'
$P $S/aux/2305.06719.pdf 'the geodesics are past-incomplete'
$P $S/aux/gr-qc_0307112.pdf 'By definition, the emergent universe'
$P $S/aux/1204.4658.pdf 'the incompleteness theorem [3] does not apply' 'cannot have an eternal past' 'as being synonimous'
} > "$W/page_locator.out" 2> "$W/page_locator.err"; echo "page_locator exit=$?"
{
python3 -I "$W/pdf_vs_tex.py" $S/grqc0211082/v4.pdf $S/grqc0211082/v4_x/EMERGfin.tex
python3 -I "$W/pdf_vs_tex.py" $S/a2405/v2.pdf $S/a2405/v2_x/AmendedBGV_arxiv2.tex
python3 -I "$W/pdf_vs_tex.py" $S/a2405/v1.pdf $S/a2405/v1_x/AmendedBGV.tex
} > "$W/pdf_vs_tex.out" 2> "$W/pdf_vs_tex.err"; echo "pdf_vs_tex exit=$?"
python3 -I "$W/tex_diff.py" $S/a2405/v1_x/AmendedBGV.tex $S/a2405/v2_x/AmendedBGV_arxiv2.tex > "$W/tex_diff_2405_v1_v2.out"; echo "tex_diff 2405 v1->v2 exit=$?"
python3 -I "$W/tex_diff.py" $S/grqc0211082/v3_x/emerg_gq3.tex $S/grqc0211082/v4_x/EMERGfin.tex > "$W/tex_diff_grqc_v3_v4.out"; echo "tex_diff grqc v3->v4 exit=$?"
python3 -I "$W/tex_diff.py" $S/grqc0211082/v2_x/Emergegq.tex $S/grqc0211082/v3_x/emerg_gq3.tex > "$W/tex_diff_grqc_v2_v3.out"; echo "tex_diff grqc v2->v3 exit=$?"
