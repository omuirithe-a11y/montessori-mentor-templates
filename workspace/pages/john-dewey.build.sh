#!/bin/bash
# Build command for John Dewey (7.10), Education template. Usage: bash pages/john-dewey.build.sh bN
# Word: Drive 1jwspN4M6C1kQGmR2JM4OTJYB-rjHdcju (6d4bd3a2, 29 Dec 09:14; before: d967f070); PDF 1vpX2e_jVDJ-iKRlIaAlXqlVRIvKd1E4E (cec230b0, 29 Dec; before: 22a7f498) into /home/claude/de/src as 7.10.docx, 7.10.pdf
# menu-ref.html: pages/john-dewey-menu.py. Images not blurred (owner 27 Dec 23:12)
set -e
cd /home/claude/mm
P=john-dewey; B=${1:?build name}; D=/home/claude/de
mkdir -p $D/build; rm -rf $D/build/$B
[ -f $D/menu-ref.html ] || python3 pages/$P-menu.py
python3 tools/build_page.py --docx $D/src/7.10.docx --pdf $D/src/7.10.pdf --template education --title "John Dewey: Education as Life Itself" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/education-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-220 | tail -50
