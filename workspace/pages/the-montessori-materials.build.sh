#!/bin/bash
# Build command for The Montessori Materials (2.5.1), 25 Dec 2026. Usage: bash pages/the-montessori-materials.build.sh bN
# Menu: the live menu (25 Dec) with this page linked. Hero: decided 18 Oct (Drive 1hPTyeojMuDCxkCLbJxtZv_e_9syGIOa0)
set -e
cd /home/claude/mm
P=the-montessori-materials; B=${1:?build name}; D=/home/claude/mat
if [ -d $D/ff/faces/photos-final ]; then F="--photos $D/ff/faces/photos-final"; else F="--photos $D/photos-r1 --faces-preview pages/$P-faces-preview.json"; fi
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/2.5.1.docx --pdf $D/src/2.5.1.pdf --template essay --title "The Montessori Materials" --folder $P \
  --menu-from $D/menu-ref.html --hero $D/src/hero/orig.jpg --hero-pos "center 50%" --section-href /essential-elements/ $F \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
grep -v "Warning\|warn" $D/build/$B.log | cut -c1-260 | tail -90
