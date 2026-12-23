#!/bin/bash
# Source provenance and version comparisons.  Reads the downloaded files as data only.
# Usage: bash source_checks.sh   (paths are absolute)
R=/tmp/claude-0/s/175749385865/scratchpad/round2/two/src
echo "=== SHA-256 of downloaded files ==="
( cd $R && sha256sum grqc0211082/v?.pdf grqc0211082/v?.src grqc0211082/v4_x/* a2405/v?.pdf a2405/v?.src a2405/v2_x/* a2405/v1_x/* aux/*.pdf meta/*.html )
echo
echo "=== arXiv stamps inside the PDFs ==="
for f in $R/grqc0211082/v?.pdf $R/a2405/v?.pdf; do printf "%s: " "$f"; pdftotext "$f" - | grep -m1 -o 'arXiv:[^ ]*v[0-9][^\n]*' ; done
echo
echo "=== gr-qc/0211082: Eq.(12) and the energy-condition sentence in each TeX version ==="
for f in $R/grqc0211082/v1_x/etinf7.tex $R/grqc0211082/v2_x/Emergegq.tex $R/grqc0211082/v3_x/emerg_gq3.tex $R/grqc0211082/v4_x/EMERGfin.tex; do
  echo "-- $f"; grep -n 'e^{-N\|weak energy\|sqrt{2}' "$f" || echo "   (no match)"; done
echo
echo "=== gr-qc/0211082v4: Eq.(12) as rendered in the PDF text ==="
pdftotext $R/grqc0211082/v4.pdf - | grep -n -A2 '≈ 2e'
echo
echo "=== gr-qc/0211082: number of numbered display equations per TeX version ==="
for f in $R/grqc0211082/v1_x/etinf7.tex $R/grqc0211082/v2_x/Emergegq.tex $R/grqc0211082/v3_x/emerg_gq3.tex $R/grqc0211082/v4_x/EMERGfin.tex; do
  python3 -I - "$f" <<'PY'
import re,sys
s=open(sys.argv[1],encoding='latin-1').read()
n=len(re.findall(r'\\begin\{equation\}',s)); m=0
for blk in re.findall(r'\\begin\{eqnarray\}(.*?)\\end\{eqnarray\}',s,re.S):
    m+=blk.count('\\\\')+1
print(f"   {sys.argv[1].split('/')[-1]}: equation environments = {n}, eqnarray lines = {m}, total numbered = {n+m}")
PY
done
echo
echo "=== gr-qc/0211082: v3 -> v4, changed display equations (diff of equation environments) ==="
python3 -I - $R/grqc0211082/v3_x/emerg_gq3.tex $R/grqc0211082/v4_x/EMERGfin.tex <<'PY'
import re,sys
def eqs(p):
    s=open(p,encoding='latin-1').read()
    out=re.findall(r'\\begin\{(equation|eqnarray)\}(.*?)\\end\{\1\}',s,re.S)
    return [re.sub(r'\s+','',b) for a,b in out]
a,b=eqs(sys.argv[1]),eqs(sys.argv[2])
print("   v3 display blocks:",len(a),"  v4 display blocks:",len(b),"  identical after whitespace removal:",a==b)
PY
python3 -I - $R/grqc0211082/v2_x/Emergegq.tex $R/grqc0211082/v4_x/EMERGfin.tex <<'PY'
import re,sys
def eqs(p):
    s=open(p,encoding='latin-1').read()
    out=re.findall(r'\\begin\{(equation|eqnarray)\}(.*?)\\end\{\1\}',s,re.S)
    return [b for a,b in out]
def norm(b):
    b=re.sub(r'\\label\{[^}]*\}','',b); b=re.sub(r'\\mathrm|\\rm','',b); b=re.sub(r'[{}\s]','',b)
    b=b.replace('\\frac','').replace('\\over','').replace('_*','_i').replace('a_*','a_i')
    return b
a,b=eqs(sys.argv[1]),eqs(sys.argv[2])
print("   v2 display blocks:",len(a),"  v4 display blocks:",len(b))
for k,(x,y) in enumerate(zip(a,b),1):
    if norm(x)!=norm(y):
        print(f"   block {k} differs after normalising notation (a_* -> a_i, frac/over, rm/mathrm):")
        print("      v2:",re.sub(r'\s+',' ',x).strip()); print("      v4:",re.sub(r'\s+',' ',y).strip())
PY
echo
echo "=== 2405.04062: Theorem 3 statement and proof, v1 TeX vs v2 TeX ==="
python3 -I - $R/a2405/v1_x/AmendedBGV.tex $R/a2405/v2_x/AmendedBGV_arxiv2.tex <<'PY'
import re,sys
def thm(p):
    s=open(p,encoding='utf-8').read()
    i=s.index(r'\textbf{Theorem 3 (amended BGV).}'); j=s.index(r'Consider again the EL model')
    return s[i:j]
a,b=thm(sys.argv[1]),thm(sys.argv[2])
b2=re.sub(r'\\footnote\{.*?\}\n',r'\n',b,flags=re.S)
print("   identical verbatim:",a==b)
print("   identical after removing the v2 footnote:",re.sub(r'\s+',' ',a)==re.sub(r'\s+',' ',b2))
m=re.search(r'\\footnote\{(.*?)\}\n',b,re.S)
print("   v2 footnote text:",m.group(1) if m else None)
def defs(p):
    s=open(p,encoding='utf-8').read()
    i=s.index(r'We begin by recollecting'); j=s.index(r'EL have proposed')
    return re.sub(r'\s+',' ',s[i:j])
da,db=defs(sys.argv[1]),defs(sys.argv[2])
print("   definitions + Theorem 1 block identical:",da==db)
if da!=db:
    import difflib
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,da,db).get_opcodes():
        if op!='equal': print("     ",op,repr(da[i1:i2]),"->",repr(db[j1:j2]))
PY
echo
echo "=== 2405.04062v2: line numbers of key passages in the TeX ==="
grep -n 'Theorem 3 (amended BGV)\|Theorem 1 (original BGV)\|is taken as the infimum\|eq:H0 ineq\|Thus our theorem leads to the conclusion\|typically translates\|applicable to any spacetime\|closes all such loopholes\|As a verification of the amended\|not parallel' $R/a2405/v2_x/AmendedBGV_arxiv2.tex | cut -c1-160
echo
echo "=== 2405.04062v1: corresponding lines ==="
grep -n 'As an alternative proof\|translates into a violation\|counter-example to the BGV theorem\|does not make sense' $R/a2405/v1_x/AmendedBGV.tex | cut -c1-200
