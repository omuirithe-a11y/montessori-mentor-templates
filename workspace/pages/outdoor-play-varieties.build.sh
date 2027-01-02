#!/bin/bash
# Build command for Outdoor Play - Varieties (4.2), 2 Jan 2027, Essay template with Resources lists. Usage: bash pages/outdoor-play-varieties.build.sh bN
# Word and PDF (Drive ids in outdoor-play-varieties.py) as /home/claude/op/src/4.2.docx/.pdf; images: pages/outdoor-play-varieties-photos-r1.py
set -e
cd /home/claude/mm
P=outdoor-play-varieties; B=${1:?build name}; D=/home/claude/op
mkdir -p $D/build; rm -rf $D/build/$B
gunzip -kc pages/mixed-age-groups-resources-menu-ref.html.gz | python3 -c "
import sys;h=sys.stdin.read()
for n,u in (('Play Resources','play-resources'),('Outdoor Play: Varieties','outdoor-play-varieties')):
    o='<span class=\"np\">%s</span>'%n;assert h.count(o)==1,n;h=h.replace(o,'<a href=\"/%s/\">%s</a>'%(u,n))
sys.stdout.write(h)" > $D/menu-ref.html
python3 tools/build_page.py --docx $D/src/4.2.docx --pdf $D/src/4.2.pdf --template essay --title "Different Paths to Nature: A Comparison of Outdoor Play Options" --folder $P \
  --menu-from $D/menu-ref.html --hero heroes/play/hero.jpg --section-href /play/ --photos $D/photos-r1 --faces-preview pages/$P-faces-preview.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
python3 pages/$P-hero.py $D/build/$B/preview
tail -5 $D/build/$B.log
