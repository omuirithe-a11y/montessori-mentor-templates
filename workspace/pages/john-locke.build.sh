#!/bin/bash
# Build command for John Locke (7.4), Education template. Usage: bash pages/john-locke.build.sh bN
# Word: Drive 1eNsGLk6CXjiULPgzfPjyn9_P9STtO-uq (ba7dfe19...); PDF 1JnFC591fbIxh7k7UPy4XoOiVMZwghWUc (5ff8f0de...)
# menu-ref.html = final-27dec/comenius with John Locke linked to /john-locke/. Images not blurred (owner 27 Dec 19:41 "yes")
set -e
cd /home/claude/mm
P=john-locke; B=${1:?build name}; D=/home/claude/jl
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.4.docx --pdf $D/src/7.4.pdf --template education --title "John Locke on Education: A Foundation for Modern Pedagogy" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
