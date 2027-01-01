#!/bin/bash
# Build command for Mixed-Age Groups Resources (2.4.2), 2 Jan 2027. Usage: bash pages/mixed-age-groups-resources.build.sh bN
# Word: Drive 1w4hdVvlmfhBf48qjUHA-gQ7Ne6dqoDqH (97e86295...); PDF 1CgfSTXTQsI0bBUwh8GmZKpFG-j6e6LY7 (852f73bb...) as /home/claude/mr/src/2.4.2.docx/.pdf
# Menu: pages/mixed-age-groups-resources-menu-ref.html.gz (2.4.1 and this page linked). Hero: 2.4.1's, blurred and approved 30 Dec
set -e
cd /home/claude/mm
P=mixed-age-groups-resources; B=${1:?build name}; D=/home/claude/mr
mkdir -p $D/build; rm -rf $D/build/$B; gunzip -kc pages/$P-menu-ref.html.gz > $D/menu-ref.html
python3 tools/build_page.py --docx $D/src/2.4.2.docx --pdf $D/src/2.4.2.pdf --template resources --title "Mixed-Age Groups Resources" --folder $P \
  --menu-from $D/menu-ref.html --hero heroes/mixed-age-groups-hero-blurred.jpg --hero-pos "center 100%" --section-href /essential-elements/ --no-blur pages/$P-noblur.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
tail -5 $D/build/$B.log
