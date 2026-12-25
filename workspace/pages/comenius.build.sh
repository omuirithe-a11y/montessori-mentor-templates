#!/bin/bash
# Build command for Comenius (7.3). Usage: bash pages/comenius.build.sh bN
# 25 Dec 2026 22:30: built from the Education template (owner 22:18 "yes"); proved equal to the live page (build b17), every element, at 10 widths
# Word: Drive 1A0i6TqWqagziizz9tKSt897EX2U7A1Rg (de4e58f6...); PDF 10tYkqSKeGK8lpivPGKaAfQ3PYD_rooYF (338dd37c...)
# Menu: the live menu with this page linked. The hero, no contents box, lines under headings, spacing and two-line title come from the template.
# Images: not blurred (owner 25 Dec 20:11 "confirmed")
set -e
cd /home/claude/mm
P=comenius; B=${1:?build name}; D=/home/claude/cm
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.3.docx --pdf $D/src/7.3.pdf --template education --title "Comenius - The Father of Modern Education" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
