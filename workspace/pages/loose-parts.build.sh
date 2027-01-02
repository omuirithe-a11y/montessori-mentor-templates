#!/bin/bash
# Build command for Loose Parts (4.3), 2 Jan 2027, Essay template with Resources lists. Usage: bash pages/loose-parts.build.sh bN
# Word and PDF (Drive ids in loose-parts.py) as /home/claude/lp/src/4.3.docx/.pdf; no blur: pages/loose-parts-noblur.json
set -e
cd /home/claude/mm
P=loose-parts; B=${1:?build name}; D=/home/claude/lp
mkdir -p $D/build; rm -rf $D/build/$B
gunzip -kc pages/mixed-age-groups-resources-menu-ref.html.gz | python3 -c "
import sys;h=sys.stdin.read()
for n,u in (('Play Resources','play-resources'),('Outdoor Play: Varieties','outdoor-play-varieties'),('Outdoor Play: Spaces and Resources','outdoor-play-spaces-and-resources'),('Loose Parts','loose-parts')):
    o='<span class=\"np\">%s</span>'%n;assert h.count(o)==1,n;h=h.replace(o,'<a href=\"/%s/\">%s</a>'%(u,n))
sys.stdout.write(h)" > $D/menu-ref.html
python3 tools/build_page.py --docx $D/src/4.3.docx --pdf $D/src/4.3.pdf --template essay --title "Loose Parts" --folder $P \
  --menu-from $D/menu-ref.html --hero heroes/play/hero.jpg --section-href /play/ --no-blur pages/$P-noblur.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
python3 pages/outdoor-play-varieties-hero.py $D/build/$B/preview
python3 pages/loose-parts-post.py $D/build/$B/preview
tail -5 $D/build/$B.log
