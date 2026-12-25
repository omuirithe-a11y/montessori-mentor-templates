#!/bin/bash
# Build command for Comenius (7.3), 25 Dec 2026. Usage: bash pages/comenius.build.sh bN
# Word: Drive 1A0i6TqWqagziizz9tKSt897EX2U7A1Rg (de4e58f6...); PDF 10tYkqSKeGK8lpivPGKaAfQ3PYD_rooYF (338dd37c...)
# Menu: the live menu (The Three-Hour Cycle, 25 Dec) with this page linked. Hero: the Education section's six rotating images (heroes/education)
# Images: not blurred (owner 25 Dec 20:11 "confirmed")
set -e
cd /home/claude/mm
P=comenius; B=${1:?build name}; D=/home/claude/cm; H=heroes/education
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.3.docx --pdf $D/src/7.3.pdf --template essay --title "Comenius - The Father of Modern Education" --folder $P \
  --menu-from $D/menu-ref.html --hero $H/hero.jpg --hero-pos "center 50%" --section-href /the-history-of-education/ --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
# owner 25 Dec 21:50 "Line 1 full name, Line 2 Sub-title": the builder needs Word's title to find where the text starts, so the page's own title is set here
for F in $D/build/$B/preview/index.html $D/build/$B/hostinger/$P/index.html; do sed -i 's#<title>Comenius - The Father of Modern Education#<title>John Amos Comenius - The Father of Modern Education#; s#<h1><span>Comenius - The Father of Modern Education</span></h1>#<h1><span>John Amos Comenius -<br/>The Father of Modern Education</span></h1>#' $F; grep -q "<h1><span>John Amos Comenius -<br/>" $F; done
cp $H/hero*.jpg $D/build/$B/preview/images/; cp $H/hero*.jpg $D/build/$B/hostinger/$P/images/
rm $D/build/$B/$P.zip; (cd $D/build/$B/hostinger && zip -qr ../$P.zip $P)
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
