#!/bin/bash
# Build command for Biography (1.5), rebuilt from her updated Word file of 20 Dec 2026. Usage: bash pages/biography.build.sh bN
# Word: Drive 1rzgboBbxZjAE5Ln-9TLCpS7su_5IsWIE (32085767 bytes, changed 2026-12-20T11:24:32Z, sha256 931c93b6...)
# PDF:  Drive 18KZ3hQv9ov7Qiv1Lq0gPpJU_Hwy9yVnz
# Hero: the live Home-section hero (images/hero.jpg on the live page), sha256 496bf2cd... - the same image as Aun Aprendo's
# Faces: none blurred. Her words, 21 Dec 2026: "no photos on this document need to be blurred." (record pages/biography-noblur.json)
# Images are shown at 960 on this page (30 Oct 2026: Biography, Aun Aprendo, A Montessori Journey).
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/bio/build
python3 tools/build_page.py \
  --docx /home/claude/bio/1.5-Biography.docx \
  --pdf /home/claude/bio/src/1.5-Biography.pdf \
  --template essay \
  --title "Biography of Maria Montessori" \
  --folder biography \
  --menu-from /home/claude/bio/src/menu-from.html \
  --hero /home/claude/bio/src/hero.jpg --hero-pos "center 22%" \
  --section-href / \
  --shown-width 960 \
  --settings pages/biography.py \
  --no-blur /home/claude/bio/biography-no-blur.json \
  --out /home/claude/bio/build/$B > /home/claude/bio/build/$B.log 2>&1
tail -5 /home/claude/bio/build/$B.log
