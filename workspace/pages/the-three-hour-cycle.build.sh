#!/bin/bash
# Build command for The Three-Hour Cycle (2.3.0), 25 Dec 2026. Usage: bash pages/the-three-hour-cycle.build.sh bN
# Menu: the live menu (Constructivism, 25 Dec) with this page linked. Hero: Montessori's diagram, Drive 1-Mjz8FHP5uLz3fjvNStXk6o59ufDnbT7, as decided 18 Oct
# Preview from the round 1 blurred images until he answers the faces sheet
set -e
cd /home/claude/mm
P=the-three-hour-cycle; B=${1:?build name}; D=/home/claude/tc
if [ -d $D/ff/faces/photos-final ]; then F="--photos $D/ff/faces/photos-final"; else F="--photos $D/photos-r1 --faces-preview pages/$P-faces-preview.json"; fi
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/2.3.0.docx --pdf $D/src/2.3.0.pdf --template essay --title "The Uninterrupted Three-Hour Cycle" --folder $P \
  --menu-from $D/menu-ref.html --hero $D/src/hero/orig.jpeg --hero-pos "center 50%" --section-href /essential-elements/ $F \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
grep -v "Warning\|warn" $D/build/$B.log | cut -c1-260 | tail -60
