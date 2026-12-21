#!/bin/bash
# mkpreview.sh bN : the build's zip without copy protection, plus the one spacing rule -> /home/claude/r2/pv/p/english-resources-2
set -e; B=$1; cd /home/claude/r2/pv
python3 /home/claude/montessori-mentor-templates/handover-2026-10-29-evening/tools-v5-fixA/strip_protect.py ../build/$B/english-resources-2.zip edit.zip
rm -rf p && mkdir p && cd p && unzip -q ../edit.zip && cd english-resources-2
# 21 Dec 2026 (owner 18:28: "all resources page should follow the resources template"): no one spacing rule on Resources pages
cd /home/claude/mm && python3 /home/claude/montessori-mentor-templates/workspace/tools/preview_check.py /home/claude/r2/pv/p/english-resources-2 ${2:-/home/claude/r2/build/$B.log} 2>&1 | tail -3
