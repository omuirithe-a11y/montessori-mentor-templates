#!/bin/bash
echo "RETIRED 28 Dec 2026 (owner 13:00): small faults never delay a page. Use tools/preview_gate.py on the preview and tools/make_upload.py for the upload file (START-HERE section 1b)."; exit 1
# preview_full.sh DIR PAGE BUILD TEMPLATE  (24 Dec 2026, owner 12:01 "Implement 1 and 2")
# 1: the final checks (height and speed at 1440 and 390, code, format, lines, place, links) run on every preview build, not only before the zip.
# 2: one gate - the preview passes the same send gate the zip must pass (in preview mode: only the owner's sign-off waits).
# On a pass it writes DIR/pv/p/PAGE.fullgate.ok holding the sha256 of the preview page; preview_looked.py refuses a preview without it.
set -u; D=$1; P=$2; B=$3; TPL="$4"; R=/home/claude/montessori-mentor-templates; T=$R/workspace/tools
rm -rf $D/pv/p/$P $D/pv/p/$P.fullgate.ok; mkdir -p $D/pv/p && cp -r $D/build/$B/preview/$P $D/pv/p/$P 2>/dev/null || cp -r $D/build/$B/preview $D/pv/p/$P
bash /home/claude/run_final_page.sh $D $P $B "$TPL" | grep -v '^width'
Z=$D/final/$P-UPLOAD.zip; DOCX=$(ls $D/src/*.docx | head -1); O=$D/gate-preview; mkdir -p $O
cd $R && MM_PREVIEW_MODE=1 timeout 2400 bash $T/v8/send_gate_res.sh $Z $T/v8 "$TPL" $DOCX /home/claude/r1/live/the-english-curriculum/index.html /$P/ $Z.full.txt NONE $O > $D/final/preview-gate.txt 2>&1
grep -v '^  ' $D/final/preview-gate.txt | tail -n 25
if tail -1 $D/final/preview-gate.txt | grep -q '^PREVIEW FULL GATE PASSED'; then sha256sum $D/pv/p/$P/index.html | cut -d' ' -f1 > $D/pv/p/$P.fullgate.ok; echo "recorded: $D/pv/p/$P.fullgate.ok"; else exit 1; fi
