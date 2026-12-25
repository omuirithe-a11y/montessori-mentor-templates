#!/bin/bash
# Build command for Anji Play (2.2.4), 25 Dec 2026. Usage: bash pages/anji-play.build.sh bN [settings]
# Word: Drive 1nvn2nEU93b8RQ4GRPR-2pZhCcbZZIqCc (53263b1d...); PDF 10FYJSImAFN1pz0jLYqVFQ1lloCNlbX4S (e0cdf67d...)
# Menu: the live menu (The Outdoor Environment, 25 Dec) with this page linked. Hero: his own image (25 Dec 09:39, heroes/anji-play-hero-original.jpg), cut so that the words "Anji play" are its centre (heroes/anji-play-hero.png)
# Image: one drawing of an adult, not blurred (owner 25 Dec 08:57 "confirmed", pages/anji-play-noblur.json)
set -e
cd /home/claude/mm
B=${1:?build name}; S=${2-pages/anji-play.py}
mkdir -p /home/claude/anji/build
python3 tools/build_page.py \
  --docx /home/claude/anji/src/2.2.4.docx --pdf /home/claude/anji/src/2.2.4.pdf \
  --template resources --title "Anji Play" --folder anji-play \
  --menu-from /home/claude/anji/menu-ref.html \
  --hero /home/claude/montessori-mentor-templates/workspace/heroes/anji-play-hero.png --hero-pos "center 50%" --section-href /essential-elements/ \
  --no-blur pages/anji-play-noblur.json \
  ${S:+--settings $S} --out /home/claude/anji/build/$B > /home/claude/anji/build/$B.log 2>&1 || true
tail -5 /home/claude/anji/build/$B.log
