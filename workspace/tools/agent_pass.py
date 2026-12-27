#!/usr/bin/env python3
"""27 Dec 2026, owner 20:26: "in future do not send me any links to new pages until an agent has reviewed and passed them."
The gate before ANY preview link goes to him, first link or update:
  agent_pass.py record PAGE_DIR REPORT.txt   after the agent's last report; refused unless its first line is exactly PASSED
  agent_pass.py check  PAGE_DIR              must print AGENT PASS OK before the link is sent
The pass is for the exact files the agent saw. One changed letter or image, and the agent looks again."""
import sys, os, hashlib, json
def sha(d):
    h = hashlib.sha256()
    for r, ds, fs in os.walk(d):
        ds.sort()
        for f in sorted(fs):
            p = os.path.join(r, f); h.update(os.path.relpath(p, d).encode()); h.update(open(p, 'rb').read())
    return h.hexdigest()
m, d = sys.argv[1], os.path.abspath(sys.argv[2]); rec = d.rstrip('/') + '.agent-pass.json'
if m == 'record':
    t = open(sys.argv[3], encoding='utf-8').read().strip()
    if t.split('\n')[0].strip() != 'PASSED': sys.exit('REFUSED: the report does not begin with PASSED. Correct, then the agent looks again.')
    json.dump({'files': sha(d), 'report': t}, open(rec, 'w'), indent=1); print('AGENT PASS RECORDED', sha(d)[:12])
else:
    if not os.path.exists(rec): sys.exit('NO AGENT PASS: do not send the link.')
    if json.load(open(rec))['files'] != sha(d): sys.exit('PAGE CHANGED SINCE THE AGENT PASSED IT: do not send the link.')
    print('AGENT PASS OK')
