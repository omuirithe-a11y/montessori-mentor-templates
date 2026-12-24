# 3.5.8 The Moveable Alphabet - page settings (22 Dec 2026). Owner 21:24: "start on 7, and then on 8 (Moveable Alphabet)".
# Word: Drive "English/3.5.8 The Moveable Alphabet/1. The Moveable Alphabet.docx" (1RP_bW0yt2TY9swUmnxYZCNNv2_SlftEL, changed 24 Nov 2026).
# PDF: made from the Word file here (LibreOffice), no PDF in his Drive folder. Essay Code Template (an essay, as The English Curriculum).
# Faces: round 1 sheet; the preview starts from the round 1 images (START-HERE section 4).
CSS = ""
MASK_WHITE = ['image4.jpg', 'image7.jpg']   # objects on a white background have the white masked (his rule); engravings, the advertisement and the journal cover keep their white
# typos (his rule, 27 Oct: "correct all typos on every page"); listed for him
TEXT_EDITS = [('From this ear we can trace', 'From this era we can trace'), ('language, Tard’s systematic', 'language, Itard’s systematic'),
              ('following Duma’s model', 'following Dumas’ model'), ('was static piece of furniture', 'was a static piece of furniture')]
from bs4 import BeautifulSoup as _BS
def POST_MAIN(main, s, report):
    # 1. the four concepts: Word sets each label, tabs, then its text - a label column and a text column, as the PDF (labels above their text on phones)
    labels = ['Learning Through Play', 'Sensory and Kinaesthetic Mindset', 'Empirical Learning', 'Phonemic Awareness']
    n = 0
    for p in main.find_all('p'):
        t = p.get_text()
        lab = next((l for l in labels if t.startswith(l)), None)
        if not lab: continue
        rest = t[len(lab):].strip()
        p.replace_with(_BS('<p class="mm-cl"><span class="mm-cl-a">%s</span><span class="mm-cl-b">%s</span></p>' % (lab, rest), 'html.parser').p); n += 1
    report.append(('settings', 'concept list in two columns, as the PDF', str(n)))
    # 2. the cutout-letters tray (image 7) belongs beside "Evolution 1" (PDF page 3), not in a pair with the Thollois case (image 6)
    _p89 = next((p for p in main.find_all('p') if p.get_text().startswith('In 1889, he published')), None)
    _set = _p89.find_parent('div', class_='mm-set') if _p89 is not None else None
    _figs = _set.find_all('figure') if _set is not None else []
    im7 = _figs[1].find('img') if len(_figs) == 2 else None
    tw = next((p for p in main.find_all('p') if p.get_text().startswith('Twenty years later Montessori')), None)
    if im7 is not None and tw is not None:
        fig = im7.find_parent('figure').extract()
        fl = _BS('<div class="mm-float"><div class="mm-imgs"></div></div>', 'html.parser').div; fl.div.append(fig); tw.insert_before(fl)
        report.append(('settings', 'image 7 beside "Evolution 1", as the PDF', ''))
        # image 6 alone left in the pair: a float beside the 1889 paragraph, as image 5 beside the one before it (phones: full width above, not a 100 px thumbnail under it)
        f6 = _set.find('figure').extract(); fl6 = _BS('<div class="mm-float"><div class="mm-imgs"></div></div>', 'html.parser').div; fl6.div.append(f6)
        _p89.extract(); _set.insert_before(fl6); fl6.insert_after(_p89); _set.decompose()
        report.append(('settings', 'image 6 beside the 1889 paragraph', ''))
    # 3. the timeline: three steps, each with its label under it, as the PDF (Word: tabs and Wingdings arrows)
    ps = [p for p in main.find_all('p') if p.get_text().startswith("1732: Dumas") or p.get_text().startswith('Playful Typographical')]
    if len(ps) == 2:
        # owner 23 Dec 14:45: the Word arrows were typed because Word had no better arrow - a drawn arrow between the stages, linking both lines
        cells = [("1732: Dumas' Bureau", 'Playful Typographical'), ("1801: Itard's Tactile Inlays", 'Therapeutic Sensorial Restoration'),
                 ('1910: Montessori Alphabet', 'Organic Writing-First')]
        arrow = ('<span class="mm-tl-ar" aria-hidden="true"><svg viewBox="0 0 64 16" width="64" height="16"><line x1="2" y1="8" x2="52" y2="8" '
                 'stroke="#1E4D7B" stroke-width="2" stroke-linecap="round"/><path d="M50 2 L62 8 L50 14 Z" fill="#1E4D7B"/></svg></span>')
        h = '<div class="mm-tl">' + arrow.join('<p class="mm-tl-c"><span class="mm-tl-a">%s</span><span class="mm-tl-b">%s</span></p>' % c for c in cells) + '</div>'
        ps[0].replace_with(_BS(h, 'html.parser').div); ps[1].decompose()
        report.append(('settings', 'timeline as three steps with labels under them, as the PDF', ''))
    # 4. review 1 (23 Dec): the Origin pair (images 1 and 2) sat in an image column that slipped below the first line at 641-1024 and shrank to 70 px
    #    thumbnails under the text on phones: it becomes a float beside the text like every other image on the page
    _st = main.find('div', class_='mm-set')
    if _st is not None and _st.find('div', class_='mm-imgs') is not None and _st.find('div', class_='mm-text') is not None:
        _fl = _BS('<div class="mm-float mm-pair2"></div>', 'html.parser').div; _fl.append(_st.find('div', class_='mm-imgs').extract())
        _tx = _st.find('div', class_='mm-text'); _st.insert_before(_fl)
        for c in list(_tx.children): _st.insert_before(c.extract())
        _st.decompose(); report.append(('settings', 'Origin images 1 and 2 as a float beside the text (review 1)', ''))
    # 5. review 1: "Chambon's Deep Dive" and "Archival Engravings" stood 14 px under the images above them (the template measures headings from
    #    the letters above, not images): a hidden full stop clears the image, so those headings stand their usual gap below it
    # 6. owner 23 Dec 14:38 "Find a link that works": the CARTA page moved; its Wild Boy of Aveyron page on the same library (tested 200)
    for _a in main.find_all('a', href='https://carta.anthropogeny.org/libraries/bibliography/wild-boy-aveyron'):
        _a['href'] = 'https://carta.anthropogeny.org/node/320523'; report.append(('settings', 'CARTA link moved to its working page (owner 14:38)', ''))
    main.append(_BS('<style id="mm-p8-css">'
        'main p.mm-cl{margin-top:4px !important;margin-bottom:0 !important}main p.mm-cl .mm-cl-a{display:block}'
        '@media (min-width:641px){main p.mm-cl{display:flex}main p.mm-cl .mm-cl-a{flex:0 0 15em}main p.mm-cl .mm-cl-b{flex:1 1 auto}}'
        'main .mm-tl{display:flex;justify-content:center;align-items:center;gap:18px;flex-wrap:nowrap;margin:11px 0 28px}'
        'main .mm-tl p.mm-tl-c{margin:0 !important;text-align:center !important;text-align-last:center !important;flex:0 1 auto}main .mm-tl p.mm-tl-c span{text-align:center !important}main .mm-tl .mm-tl-a,main .mm-tl .mm-tl-b{display:block}'
        'main .mm-tl .mm-tl-b{font-style:italic;color:#555}'
        'main .mm-tl .mm-tl-ar{flex:0 0 auto;display:flex;align-items:center}main .mm-tl .mm-tl-ar svg{display:block}'
        '@media (max-width:900px){main .mm-tl{flex-direction:column;gap:6px}main .mm-tl .mm-tl-ar{height:44px;justify-content:center}main .mm-tl .mm-tl-ar svg{transform:rotate(90deg);width:40px;height:16px}}'
                                'main .mm-float.mm-pair2 .mm-imgs{display:flex;gap:12px;justify-content:center}@media (max-width:640px){main .mm-float.mm-pair2 .mm-imgs{justify-content:flex-start}main .mm-float.mm-pair2 .pim{height:150px !important}}'
        '</style>', 'html.parser').style)
