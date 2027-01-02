#!/bin/bash
# 6 Nov 2026 (owner 10:53 "yes", lessons list item 4; lesson 48): copy changed files to the repo's workspace/, refresh both
# fingerprint lists, check them, commit, push, then read GitHub's copy back - "pushed" is reported only when origin's main
# equals the local commit.  Usage: commit_push.sh "<message>" <path relative to /home/claude/mm> [...]
set -u
MSG=$1; shift; M=${MM:-/home/claude/mm}; R=${REPO:-/home/claude/montessori-mentor-templates}; W=$R/workspace
# 2 Jan 2027, 20:00 (his words, the insults left out, in tools/action_pass.py): nothing is saved that an agent has not passed, and nothing that was not named goes along
REPO="$R" python3 "$M/tools/action_pass.py" check "$@" || exit 4
for f in "$@"; do case "$f" in rm:*) p=${f#rm:}; if grep -qxE -- "[0-9a-f]{64}  (\./)?$(printf '%s' "$p" | sed 's/[][\.*^$+?(){}|]/\\&/g')" "$W/FINGERPRINTS.txt" || [[ "$p" == tools/v8/* ]]; then echo "STOPPED before anything was changed: $p is in a fingerprint list, and this program does not delete such files"; exit 6; fi;; esac; done
NAMED=(); for f in "$@"; do case "$f" in repo:*) NAMED+=("${f#repo:}");; rm:*) NAMED+=("workspace/${f#rm:}");; *) NAMED+=("workspace/$f");; esac; done
while IFS= read -r -d '' l; do p=${l:3}; ok=0; for n in "${NAMED[@]}"; do [ "$n" = "$p" ] && ok=1; done; [ $ok = 1 ] || { echo "STOPPED: changed in the repository but not named: $p"; exit 5; }; done < <(git -C "$R" status --porcelain -z --untracked-files=all)
# 7 Nov 2026 (S9): a decisions-log line written with a time later than the clock is refused
for f in "$@"; do case "$f" in records/DECISIONS-LOG*.md) python3 "$M/tools/log_time_check.py" "$W/$f" "$M/$f" || exit 3;; esac; done
for f in "$@"; do case "$f" in repo:*) ;; rm:*) git -C "$R" rm -q --ignore-unmatch "workspace/${f#rm:}" || { echo "COMMIT FAILED: cannot delete $f"; exit 1; };; *) mkdir -p "$W/$(dirname "$f")"; cp "$M/$f" "$W/$f" || { echo "COMMIT FAILED: cannot copy $f"; exit 1; };; esac; done
[ -f "$M/templates/Essay Code Template.html" ] && ! cmp -s "$M/templates/Essay Code Template.html" "$R/Essay Code Template.html" && echo "NOTE: the Essay template differs from the repo copy - not copied (template changes need her agreement and are copied by hand)"
cd "$W" && python3 - <<'P'
import hashlib,os
for fp,base in [('tools/v8/FINGERPRINTS.txt','tools/v8'),('FINGERPRINTS.txt','.')]:
    out=[]
    for line in open(fp):
        line=line.rstrip('\n')
        if '  ' not in line: out.append(line); continue
        h,p=line.split('  ',1); f=os.path.join(base,p)
        if os.path.exists(f) and len(h)==64: h=hashlib.sha256(open(f,'rb').read()).hexdigest()
        out.append(h+'  '+p)
    open(fp,'w').write('\n'.join(out)+'\n')
P
BAD=$(sha256sum -c FINGERPRINTS.txt 2>/dev/null | grep -vc ": OK"); BAD8=$(cd tools/v8 && sha256sum -c FINGERPRINTS.txt 2>/dev/null | grep -vc ": OK")
[ "$BAD" = 0 ] && [ "$BAD8" = 0 ] || { echo "COMMIT FAILED: fingerprints do not check ($BAD, $BAD8)"; exit 1; }
cp FINGERPRINTS.txt "$M/"; cp tools/v8/FINGERPRINTS.txt "$M/tools/v8/"
cd "$R" && for n in "${NAMED[@]}" workspace/FINGERPRINTS.txt workspace/tools/v8/FINGERPRINTS.txt; do [ -e "$n" ] && git add -- "$n"; done; git commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" || { echo "COMMIT FAILED: nothing to commit or commit refused"; exit 1; }
git push -q 2>&1 | tail -2
L=$(git rev-parse HEAD); O=$(git ls-remote origin -h refs/heads/main | cut -f1)
[ "$L" = "$O" ] && echo "PUSHED AND READ BACK: GitHub main = ${L:0:7}" || { echo "PUSH NOT CONFIRMED: local ${L:0:7}, GitHub ${O:0:7}"; exit 1; }
