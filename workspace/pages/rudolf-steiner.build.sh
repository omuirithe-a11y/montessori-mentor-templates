#!/bin/bash
# Build command for Rudolf Steiner (7.11), Education template. Usage: bash pages/rudolf-steiner.build.sh bN
# Word: Drive 1F0zybyuv5B5O8E2BLaZBJSeNaftg6HE8 (3fffc5cb...); PDF 1SFQuHNefcgYr5yUKDeSBRS0507CzHVR6 (75535327...) into /home/claude/st/src as 7.11.docx, 7.11.pdf
# menu-ref.html: pages/rudolf-steiner-menu.py. Images not blurred (owner 27 Dec 23:12)
set -e
cd /home/claude/mm
P=rudolf-steiner; B=${1:?build name}; D=/home/claude/st
mkdir -p $D/build; rm -rf $D/build/$B
[ -f $D/menu-ref.html ] || python3 pages/$P-menu.py
python3 tools/build_page.py --docx $D/src/7.11.docx --pdf $D/src/7.11.pdf --template education --title "Rudolf Steiner - Waldorf Education and Anthroposophy" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/education-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-220 | tail -50
