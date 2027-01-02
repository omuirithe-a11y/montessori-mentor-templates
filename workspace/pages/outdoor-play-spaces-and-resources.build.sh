#!/bin/bash
# Build command for Outdoor Play - Spaces and Resources (4.2.1), 2 Jan 2027, Resources template. Usage: bash pages/outdoor-play-spaces-and-resources.build.sh bN
# Word and PDF (Drive ids in the .py) as /home/claude/os/src/4.2.1.docx/.pdf; no blur: his words in the -noblur.json
set -e
cd /home/claude/mm
P=outdoor-play-spaces-and-resources; B=${1:?build name}; D=/home/claude/os
mkdir -p $D/build; rm -rf $D/build/$B
gunzip -kc pages/mixed-age-groups-resources-menu-ref.html.gz | python3 -c "
import sys;h=sys.stdin.read()
for n,u in (('Play Resources','play-resources'),('Outdoor Play: Varieties','outdoor-play-varieties'),('Outdoor Play: Spaces and Resources','outdoor-play-spaces-and-resources')):
    o='<span class=\"np\">%s</span>'%n;assert h.count(o)==1,n;h=h.replace(o,'<a href=\"/%s/\">%s</a>'%(u,n))
sys.stdout.write(h)" > $D/menu-ref.html
python3 tools/build_page.py --docx $D/src/4.2.1.docx --pdf $D/src/4.2.1.pdf --template resources --title "Nature Play Spaces, Natural Landscapes, Playscapes and Playgrounds - Resources" --folder $P \
  --menu-from $D/menu-ref.html --hero heroes/play/hero.jpg --section-href /play/ --no-blur pages/$P-noblur.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
python3 pages/play-resources-hero.py $D/build/$B/preview
# phones: the template's footer script counts an image's reserved box too; without it a last row that has not loaded yet lay under the footer (agent, 2 Jan 2027; for the template: ask him)
python3 -c "
f='$D/build/$B/preview/index.html';t=open(f,encoding='utf-8',newline='').read();i=t.index('<script id=\"mm-phone-gaps-js\">');j=t.index('</script>',i);a='m.querySelectorAll(\'img\'),';assert t[i:j].count(a)==1
open(f,'w',encoding='utf-8',newline='').write(t[:i]+t[i:j].replace(a,'m.querySelectorAll(\'img,.pim\'),')+t[j:])"
tail -5 $D/build/$B.log
