#!/usr/bin/env python3
"""action_pass.py record REPORT.txt FILE... | check FILE...   (2 Jan 2027, 20:00, his words, the insults after them left out: "1. agetns need to ehck ever action you take. every single fucking action. because not only are you doing shit work on esach page, but you're then writing lies into the project files so your shit will corrupt every thing. because ... [...]")
An agent that did not make the change checks it before it is saved. Its report begins PASSED or FAULTS. commit_push.sh refuses files whose exact contents no agent has passed.
  FILE     a path under /home/claude/mm; repo:NAME for a file at the top of the repository (a template); rm:PATH for a file to be deleted from the repository's workspace
  record   keeps the report in records/action-passes/ for exactly these files as they are now; refused unless its first line is PASSED, or if a file is missing
  check    ACTION PASS OK, or STOPPED. One changed letter, and an agent checks again. The reports themselves (records/action-passes/) need no pass.
It can't stop a write to the Project's own files (claude/*.md): there the agent's report is shown to him each time."""
import sys, os, hashlib, json, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'records', 'action-passes'); G = os.environ.get('REPO', '/home/claude/montessori-mentor-templates')
def sha(f):
    if f.startswith('rm:'): return 'deleted'
    p = os.path.join(G, f[5:]) if f.startswith('repo:') else os.path.join(R, f)
    return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.isfile(p) else None
if len(sys.argv) < 3 or sys.argv[1] not in ('record', 'check'): sys.exit('usage: action_pass.py record REPORT.txt FILE... | check FILE...')
what, a = sys.argv[1], sys.argv[2:]; gone = [f for f in (a[1:] if what == 'record' else a) if sha(f) is None]
if gone: sys.exit('STOPPED: no such file: ' + ', '.join(gone))
if what == 'record':
    rep = open(a[0], encoding='utf-8').read().strip()
    if rep.split('\n')[0].strip() != 'PASSED': sys.exit('REFUSED: the report does not begin with PASSED.')
    if not a[1:]: sys.exit('REFUSED: no files named.')
    os.makedirs(D, exist_ok=True); s = time.strftime('%Y-%m-%d-%H%M%S'); n = s + '.json'; k = 1
    while os.path.exists(os.path.join(D, n)): k += 1; n = '%s-%d.json' % (s, k)
    json.dump({'files': {f: sha(f) for f in a[1:]}, 'report': rep}, open(os.path.join(D, n), 'x', encoding='utf-8'), indent=1, ensure_ascii=False); print('RECORDED records/action-passes/' + n)
else:
    ok = set()
    for n in (os.listdir(D) if os.path.isdir(D) else []): ok |= set(json.load(open(os.path.join(D, n), encoding='utf-8'))['files'].items())
    bad = [f for f in a if not f.startswith('records/action-passes/') and (f, sha(f)) not in ok]
    for f in bad: print('  no agent has passed this version of ' + f)
    print("STOPPED: %d files without an agent's pass" % len(bad) if bad else 'ACTION PASS OK'); sys.exit(1 if bad else 0)
