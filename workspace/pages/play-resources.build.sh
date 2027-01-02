#!/bin/bash
# Build command for Play Resources (4.1.1), 2 Jan 2027. Usage: bash pages/play-resources.build.sh bN
# Word and PDF (Drive ids in play-resources.py) as /home/claude/pr/src/4.1.1.docx/.pdf; images: pages/play-resources-photos-r1.py
set -e
cd /home/claude/mm
P=play-resources; B=${1:?build name}; D=/home/claude/pr
mkdir -p $D/build; rm -rf $D/build/$B
gunzip -kc pages/mixed-age-groups-resources-menu-ref.html.gz | python3 -c "import sys;h=sys.stdin.read();o='<span class=\"np\">Play Resources</span>';assert h.count(o)==1;sys.stdout.write(h.replace(o,'<a href=\"/play-resources/\">Play Resources</a>'))" > $D/menu-ref.html
python3 tools/build_page.py --docx $D/src/4.1.1.docx --pdf $D/src/4.1.1.pdf --template resources --title "Play Resources" --folder $P \
  --menu-from $D/menu-ref.html --hero heroes/play/hero.jpg --section-href /play/ --photos $D/photos-r1 --faces-preview pages/$P-faces-preview.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
python3 pages/$P-hero.py $D/build/$B/preview
tail -5 $D/build/$B.log
