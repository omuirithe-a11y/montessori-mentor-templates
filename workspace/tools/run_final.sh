#!/bin/bash
echo "RETIRED 28 Dec 2026 (owner 13:00): small faults never delay a page. Use tools/preview_gate.py on the preview and tools/make_upload.py for the upload file (START-HERE section 1b)."; exit 1
# run_final.sh N B : final upload zip + checks for English Resources N from build B (as done for Resources 1, 22 Dec)
set -u; N=$1; B=$2; P=english-resources-$N; R=/home/claude/montessori-mentor-templates; D=/home/claude/r$N
mkdir -p $D/final && cd $D/final && rm -rf u *.txt
python3 $R/workspace/pages/pe-final/make_final.py $D/build/$B/$P.zip $D/pv/p/$P/index.html $P-UPLOAD.zip > make.log 2>&1 || { tail -5 make.log; exit 1; }
mkdir u && (cd u && unzip -q ../$P-UPLOAD.zip)
Z=$P-UPLOAD.zip; DOCX=$(ls $D/src/*.docx | head -1)
python3 -I $R/workspace/tools/v8/strip_compare_nolive.py "$R/Resources Code Template.html" $Z $DOCX /home/claude/r1/live/the-english-curriculum/index.html /$P/ > $Z.code.txt 2>&1; echo "code: $(tail -1 $Z.code.txt)"
timeout 900 python3 $R/workspace/tools/v8/format_check_word.py $Z $DOCX --settings /home/claude/mm/pages/$P.py > $Z.format.txt 2>&1; echo "format: $(tail -1 $Z.format.txt)"
: > $Z.lines.txt; for w in 1440 1280 1024 900 768 641 480 390; do timeout 300 python3 $R/workspace/tools/lines_v2.py file://$PWD/u/$P/index.html $w 2>&1 | tail -1 >> $Z.lines.txt; done; echo "lines:"; cat $Z.lines.txt | cut -c1-90
timeout 1500 python3 $R/workspace/tools/v8/place_check.py $Z > $Z.place.txt 2>&1; echo "place: $(tail -1 $Z.place.txt)"
A=$R/workspace/tools/allowed/$P-compare.txt; [ -f $A ] || echo "# $P: final page vs the approved preview; nothing allowed to differ" > $A
python3 $R/workspace/tools/compare_bytes.py $D/pv/p/$P $Z > $Z.compare.txt 2>&1; echo "compare: $(tail -1 $Z.compare.txt)"  # 23 Dec (owner 07:49 "Yes"): byte check in place of the render compare
timeout 600 python3 $R/workspace/tools/link_gate.py $Z $R/workspace/tools/allowed/$P-links.txt > $Z.links.txt 2>&1; echo "links: $(tail -1 $Z.links.txt)"  # 23 Dec (owner 14:57 "Make changes that bite"): every link tested; the gate refuses unresolved ones
