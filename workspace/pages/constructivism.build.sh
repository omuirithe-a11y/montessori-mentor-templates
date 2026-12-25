#!/bin/bash
# Build command for Constructivism (7.2), 25 Dec 2026. Usage: bash pages/constructivism.build.sh bN
# Word: Drive 1iVWCgxiwuONoFDsMHnejh4AxNmBXH3l8 (a925ff18..., his update of 25 Dec 12:03); PDF 1qg_NMfFgMk7q_A0Cvdm-6hrxEaRO0yEd (553cae32...)
# Menu: the live menu (The Intellectual Roots, 25 Dec) with this page linked. Hero: the Education section's six rotating images, from the live The History of Education (heroes/education)
# Images: not blurred (owner 25 Dec 12:04 "no faces need to be blurred in 7.2 Constructivism")
set -e
cd /home/claude/mm
P=constructivism; B=${1:?build name}; D=/home/claude/co; H=heroes/education
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.2.docx --pdf $D/src/7.2.pdf --template essay --title "Constructivism: Reimagining Education through Child-Centred Instruction" --folder $P \
  --menu-from $D/menu-ref.html --hero $H/hero.jpg --hero-pos "center 50%" --section-href /the-history-of-education/ --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
# owner 25 Dec 15:20 "change the Constructivism title to Constructivism": the builder needs Word's title to find where the text starts, so the page's own title is set here
for F in $D/build/$B/preview/index.html $D/build/$B/hostinger/$P/index.html; do sed -i 's#<title>Constructivism: Reimagining Education through Child-Centred Instruction |#<title>Constructivism |#; s#<h1><span>Constructivism: Reimagining Education through Child-Centred Instruction</span></h1>#<h1><span>Constructivism</span></h1>#' $F; done
cp $H/hero*.jpg $D/build/$B/preview/images/; cp $H/hero*.jpg $D/build/$B/hostinger/$P/images/
rm $D/build/$B/$P.zip; (cd $D/build/$B/hostinger && zip -qr ../$P.zip $P)
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
