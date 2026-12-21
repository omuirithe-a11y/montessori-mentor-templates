#!/bin/bash
# mkpreview.sh bN : the build's zip without copy protection, plus the one spacing rule -> /home/claude/r1/pv/p/english-resources-1
set -e; B=$1; cd /home/claude/r1/pv
python3 /home/claude/montessori-mentor-templates/handover-2026-10-29-evening/tools-v5-fixA/strip_protect.py ../build/$B/english-resources-1.zip edit.zip
rm -rf p && mkdir p && cd p && unzip -q ../edit.zip && cd english-resources-1
python3 -c "
from bs4 import BeautifulSoup
s=BeautifulSoup(open('index.html',encoding='utf-8').read(),'html.parser')
one=s.new_tag('script');one['id']='mm-one-spacing'
one.string=open('/home/claude/montessori-mentor-templates/workspace/pages/pe-final/mm-one-spacing.js',encoding='utf-8').read()
s.find('head').append(one);open('index.html','w',encoding='utf-8').write(str(s))"
cd /home/claude/mm && python3 /home/claude/montessori-mentor-templates/workspace/tools/preview_check.py /home/claude/r1/pv/p/english-resources-1 ${2:-/home/claude/r1/build/$B.log} 2>&1 | tail -3
