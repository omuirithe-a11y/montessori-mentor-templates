"""his words 25 Dec 11:01 "always use Fröbel, everywhere", 11:30 together with the next menu update. In his own text; published titles, The Froebel Trust and addresses keep their spelling."""
import re
PAGES = {'a-montessori-journey', 'culture-resources', 'play-varieties-and-characteristics', 'play', 'the-english-curriculum', 'english-resources-2', 'english-resources-4', 'the-history-of-education'}
def fix(s, n):
    if n not in PAGES: return s
    a = s.index('<div class="hero') if '<div class="hero' in s else s.index('<main'); h, b = s[:a], s[a:]
    keep = []
    def hide(m): keep.append(m.group(0)); return '\x00%d\x00' % (len(keep) - 1)
    b = re.sub(r'<(script|style)\b.*?</\1>', hide, b, flags=re.S); b = re.sub(r'<span class="res-title">.*?</span>', hide, b, flags=re.S); b = re.sub(r'<[^>]+>', hide, b)
    b = re.sub(r'Froebel(?! Trust|ian|, Translated|\'s Mother)', 'Fröbel', b)
    while '\x00' in b: b = re.sub('\x00(\\d+)\x00', lambda m: keep[int(m.group(1))], b)
    return h + b
