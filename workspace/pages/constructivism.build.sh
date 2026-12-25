#!/bin/bash
# Build command for Constructivism (7.2). Usage: bash pages/constructivism.build.sh bN
# 25 Dec 2026 22:45: built from the Education template (his words 22:42: the four pages together, "quick formatting changes")
# Word: Drive 1iVWCgxiwuONoFDsMHnejh4AxNmBXH3l8 (a925ff18..., his update of 25 Dec 12:03); PDF 1qg_NMfFgMk7q_A0Cvdm-6hrxEaRO0yEd (553cae32...)
# Menu: menu-ref.html is this page's own live index.html
# Images: not blurred (owner 25 Dec 12:04 "no faces need to be blurred in 7.2 Constructivism")
set -e
cd /home/claude/mm
P=constructivism; B=${1:?build name}; D=/home/claude/co
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.2.docx --pdf $D/src/7.2.pdf --template education --title "Constructivism: Reimagining Education through Child-Centred Instruction" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
