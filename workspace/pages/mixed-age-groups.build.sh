#!/bin/bash
# Build command for Mixed-Age Groups (2.4.1), 30 Dec 2026, Essay template. Usage: bash pages/mixed-age-groups.build.sh bN
# Word: Drive 1DSugq3p15-wwPwSrp0zLHMwEQNKoR1sK (f4d4593c); PDF 1Y7jMdDapnG1W6EMK-STBaXxIUK1AUDZY (58527480), both saved 30 Dec 15:36, into /home/claude/ma/src as 2.4.1.docx, 2.4.1.pdf
# Hero (decided 18 Oct): Drive 1AoyqRMhP4tJH92I7RsdEjH2S0AnYDoe3, faces blurred by the method of 26 Oct (set maghero) -> src/hero/hero.jpg
# menu-ref.html: the live John Dewey page's menu with Mixed-Age Groups linked
# Preview from the round 1 blurred images until he answers the faces sheet: his "Yes", 30 Dec 17:28 (pages/mixed-age-groups-faces-preview.json)
set -e
cd /home/claude/mm
P=mixed-age-groups; B=${1:?build name}; D=/home/claude/ma
if [ -d $D/ff/faces/photos-final ]; then F="--photos $D/ff/faces/photos-final"; else F="--photos $D/photos-r1 --faces-preview pages/$P-faces-preview.json"; fi
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/2.4.1.docx --pdf $D/src/2.4.1.pdf --template essay --title "Mixed-Age Groups" --folder $P \
  --menu-from $D/menu-ref.html --hero $D/src/hero/hero.jpg --hero-pos "center 100%" --section-href /essential-elements/ $F \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
grep -v "Warning\|warn" $D/build/$B.log | cut -c1-260 | tail -150
# his picture of the contents, 30 Dec 19:58
python3 pages/mixed-age-groups-contents.py $D/build/$B/preview/index.html
