#!/usr/bin/env python3
"""References check (20 Dec 2026). Fails if anything START-HERE names is missing or different.

  python3 workspace/tools/refs_check.py [START-HERE.md] [repo root]

Repo root defaults to /home/claude/montessori-mentor-templates (the clone).
START-HERE defaults to workspace/START-HERE.md in the repository: the master copy. Each chat edits that
file and uploads it to the Project with project_write local_path, so the two are the same bytes.
The list of references is workspace/refs.txt (tab-separated: kind, target, expected, note).

Kinds the script checks itself:
  file      target = path (tried under repo root, repo/workspace, repo/workspace/handover...)  expected = -
  sha       target = path                                         expected = first 8 hex of sha256
  contains  target = path                                         expected = text the file must contain
  drive     target = Drive file id (shared by link)               expected = - (first bytes fetched)
  url       target = https address                                expected = 200
Kinds the chat checks with its tools (the script lists them in connector-checks.txt; the chat
writes "<target> OK" or "<target> FAIL <reason>" lines into connector-results.txt in /home/claude/refs-check/):
  folder    target = Drive folder id      expected = folder title     (Drive connector get_file_metadata)
  dfile     target = Drive file id        expected = file title       (Drive connector get_file_metadata)
  artifact  target = claude.ai artifact   expected = -                (Artifact tool get_artifact)
  projectdoc target = Project doc path    expected = -                (Projects project_info: listed)
Registered only (named in START-HERE but not checkable; listed so the cross-check knows them):
  note      target = token                expected = -                note says why

Cross-check: every Drive id, 8-hex fingerprint, artifact link and path named in START-HERE must be
in refs.txt, so the list cannot fall out of step with START-HERE.
Ends with REFS CHECK PASSED or REFS CHECK FAILED.
"""
import hashlib, os, re, subprocess, sys

repo = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/montessori-mentor-templates'
start = sys.argv[1] if len(sys.argv) > 1 else os.path.join(repo, 'workspace', 'START-HERE.md')
reflist = os.path.join(repo, 'workspace', 'refs.txt')
outdir = '/home/claude/refs-check'
os.makedirs(outdir, exist_ok=True)
fails, rows = [], []

def fail(what, why):
    fails.append(f'{what}: {why}')

def find(path):
    for base in (repo, os.path.join(repo, 'workspace'), os.path.join(repo, 'handover-2026-10-29-evening')):
        p = os.path.join(base, path)
        if os.path.isfile(p):
            return p
    return None

def sha8(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:8]

refs = []
for n, line in enumerate(open(reflist, encoding='utf-8'), 1):
    line = line.rstrip('\n')
    if not line or line.startswith('#'):
        continue
    parts = line.split('\t')
    if len(parts) < 3:
        fail(f'refs.txt line {n}', 'needs kind, target, expected')
        continue
    refs.append((parts[0], parts[1], parts[2]))

connector = []
for kind, target, exp in refs:
    if kind == 'file':
        if not find(target): fail(target, "missing from the working copy")
    elif kind == 'sha':
        p = find(target)
        if not p: fail(target, "missing from the working copy")
        elif sha8(p) != exp: fail(target, f'fingerprint {sha8(p)}, START-HERE says {exp}')
    elif kind == 'contains':
        p = find(target)
        if not p: fail(target, "missing from the working copy")
        elif exp not in open(p, encoding='utf-8', errors='replace').read(): fail(target, f'does not contain "{exp}"')
    elif kind == 'drive':
        r = subprocess.run(['curl', '-sSL', '-r', '0-15', '-o', '-', '-w', '\n%{http_code}',
                            f'https://drive.usercontent.google.com/download?id={target}&export=download&confirm=t'],
                           capture_output=True)
        body, _, code = r.stdout.rpartition(b'\n')
        if code not in (b'200', b'206') or body.lstrip().startswith(b'<'):
            fail(f'Drive file {target}', f'not fetched (http {code.decode() or "none"}; not shared by link, moved or deleted?)')
    elif kind == 'url':
        r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', target], capture_output=True, text=True)
        if r.stdout != exp: fail(target, f'http {r.stdout or "none"}, expected {exp}')
    elif kind in ('folder', 'dfile', 'artifact', 'projectdoc'):
        connector.append((kind, target, exp))
    elif kind == 'note':
        pass
    else:
        fail(f'refs.txt kind {kind}', 'unknown kind')

# connector checks: the chat does them and writes the results
todo = os.path.join(outdir, 'connector-checks.txt')
with open(todo, 'w') as f:
    for kind, target, exp in connector:
        f.write(f'{kind}\t{target}\t{exp}\n')
res = os.path.join(outdir, 'connector-results.txt')
done = {}
if os.path.isfile(res):
    for line in open(res):
        bits = line.split(None, 2)
        if len(bits) >= 2: done[bits[0]] = line.strip()
for kind, target, exp in connector:
    if target not in done: fail(f'{kind} {target}', f'not yet checked with the connector (see {todo})')
    elif ' OK' not in done[target] or 'FAIL' in done[target]: fail(f'{kind} {target}', done[target])

# cross-check START-HERE against refs.txt
known = {t for _, t, _ in refs} | {e for _, _, e in refs}
text = open(start, encoding='utf-8').read()
tokens = set(re.findall(r'(?<![A-Za-z0-9_-])1[A-Za-z0-9_-]{24,43}(?![A-Za-z0-9_-])', text))
tokens |= {h for h in re.findall(r'(?<![0-9a-fA-F])[0-9a-f]{8}(?![0-9a-fA-F])', text) if re.search(r'[a-f]', h) and re.search(r'[0-9]', h)}
tokens |= {'https://claude.ai/artifact/' + a for a in re.findall(r'claude\.ai/artifact/([A-Za-z0-9]+)', text)}
tokens |= set(re.findall(r'(?<![\w/.-])((?:[\w.-]+/)+[\w.<>-]+\.(?:py|sh|js|md|txt|html|zip|json))', text))
for tok in sorted(tokens):
    if tok not in known: fail(f'START-HERE names {tok}', 'not in workspace/refs.txt')

print(f'References check {start} against {reflist}: {len(refs)} references, {len(connector)} for the connector, {len(tokens)} names in START-HERE.')
for x in fails: print('  FAIL ' + x)
print('REFS CHECK PASSED' if not fails else f'REFS CHECK FAILED ({len(fails)})')
sys.exit(1 if fails else 0)
