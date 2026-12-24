# 2.2.2 Essential Characteristics - page settings (24 Dec 2026), Essay Code Template
# Word: Drive 15h6Fzue6YrpnBpdF5dlCWTiQzFKU5Rus; PDF 1RA8MVZGt3vIUWTQoyGLbHyEQJ8ZGUEVz. No images, no links.
import os
GREYS_TO_INK = True   # one phrase is near-black (1A1A1A) in Word; the page's text colour
# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [('Montessori often note that', 'Montessori often notes that'),
              ('of the Montessori classroom gives', 'of the Montessori classroom give'), ('flow of the environment accommodates', 'flow of the environment accommodate'),
              ('to be free to work.\u201d "It is not', 'to be free to work.\u201d \u201cIt is not'), ('its proper place."', 'its proper place.\u201d')]
# on phones a page number stays with its "p." (no-break space; the words are unchanged)
TEXT_EDITS += [('p. %s.' % n, 'p.\u00a0%s.' % n) for n in (267, 84, 123, 227, 125, 71, 27)]
# The Prepared Environment (live), its page rules of 12 Nov: the gap between lines of quotations 20 ("on this page and in the template");
# no line under a contents entry ("should NOT appear", "In the template and on this page")
CSS = 'html:not(#mm-q):not(#mm-r) body main blockquote,html:not(#mm-q):not(#mm-r) body main blockquote p,html:not(#mm-q):not(#mm-r) body main blockquote cite,html:not(#mm-q):not(#mm-r) body main blockquote span.mm-attr,html:not(#mm-q):not(#mm-r) body main blockquote.pullquote,html:not(#mm-q):not(#mm-r) body main blockquote.pullquote p,html:not(#mm-q):not(#mm-r) body main blockquote.pullquote cite,html:not(#mm-q):not(#mm-r) body main blockquote.pullquote span.mm-attr{line-height:32px !important}html:not(#mm-q) body .toc a,html:not(#mm-q) body .toc a:hover{border-bottom:0 !important}@media (max-width:640px){html body .toc .toc-grid{row-gap:0 !important}}'   # last rule: the Resources template's own (contents entries evenly spaced on phones)


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    for c in main.select('blockquote cite'):   # a tab before one source line (The Montessori Method) set it further in than the others
        t = c.find('span')
        if t is not None and c.contents[0] is t and not t.get_text().replace('\u2409', '').strip(): t.extract()
    l = main.find_all('cite')[-1]; x = list(l.strings)[-1]; assert x.strip().endswith('p. 27'), x
    x.replace_with(x.rstrip() + '.')   # the full stop every other source line has
    for t in list(main.find_all(string=True)):
        n = str(t).replace('\ufeff', '')   # two hidden characters in the Word file
        if n != str(t): t.replace_with(n)
    # the one spacing rule, as on The Prepared Environment (live), this page's parent: with his 12 Nov 40 above a blue heading after text or a quotation
    j = open(os.path.join('/home/claude/mm/pages/essential-characteristics-one-spacing.js'), encoding='utf-8').read()
    main.append(BeautifulSoup('<script id="mm-one-spacing"></script>', 'html.parser').script); main.find('script', id='mm-one-spacing').string = j
