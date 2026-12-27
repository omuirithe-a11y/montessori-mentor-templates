"""27 Dec 2026, owner 09:44: "make it 30 everywhere" (from a green or red heading's line to the top of the next text or image). usage: under30.py IN OUT; also used by fix_week_27dec.py"""
import sys
N = '/* 27 Dec 2026 (owner 09:44 "make it 30 everywhere"): 30 under the line of a red or green heading */'
def set30(s):
    a = "m2+25-(ti[0]-h.getBoundingClientRect().bottom)"          # Resources: ti is the top of the letters' box; the capitals start 5.9 lower
    if a in s: assert s.count(a) == 1; s = s.replace(a, "m2+24.1-(ti[0]-h.getBoundingClientRect().bottom)" + N)
    b = "if(y.matches('h1,h2,h3,h4')&&(txtCol(y)==='rgb(238, 0, 0)'"   # essays and Education: the one spacing script
    if b in s and N not in s: assert s.count(b) == 1; s = s.replace(b, N + "if(x.matches('h2.mm-hc-EE0000,h2.mm-hc-00B050')&&!y.matches('h2.mm-hc-EE0000,h2.mm-hc-00B050'))return 30;" + b)
    return s
if __name__ == '__main__':
    s = open(sys.argv[1], encoding='utf-8', newline='').read(); t = set30(s); open(sys.argv[2], 'w', encoding='utf-8', newline='').write(t); print('set' if t != s else 'nothing to set', sys.argv[2])
