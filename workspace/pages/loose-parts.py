# 4.3 Loose Parts - page settings (2 Jan 2027), Essay template with the Resources lists, as 4.2
# Word: Drive 1mQ-JMWRYa_3XZk7FNgfOwex04zoStIOk (d3c22b1e); PDF 1KUOCDiqntq_FTJIAzrCsxMqNCltX0FHJ (bc14f6c9), both of 1 Jan
# No faces blurred: the plan he said yes to at 19:11 says so; he was not asked separately, and Claude had told him none needed it (18:56)
# His answers, 2 Jan 2027: the chart 364 high (19:07); "the British artist and designer Simon Nicholson" (19:11)
import re
GREYS_TO_INK = True
NO_TOC = True   # Word has no contents list
LABEL_COL = '228px'
SHOWN_SIZE = {'image7.jpg': 728}   # the chart stands 364 high: its copy on the page twice that, so it is sharp
KEEP_SPELLING = ['Categorized By Schema', 'Preschool Program']   # published titles
# the essay: words in Word, words on the page (19:11, and typos: 27 Oct, correct all; listed for him)
ESSAY = [
 ('In 1971, architect Simon Nicholson published', 'In 1971, the British artist and designer Simon Nicholson published'),
 ('ropes, crates, tires, and hardware', 'ropes, crates, tyres, and hardware'),
 ('fabric scraps, tires, and tools', 'fabric scraps, tyres, and tools'),
 ('equipment\u2014a fixed slide or a climbing frame\u2014offers', 'equipment - a fixed slide or a climbing frame - offers'),
 ('a design heuristics shifting', 'a design heuristic, shifting'),
]
PENNY = 'https://theinternationale.com/pennywilson/'
U = dict(
 nich1='https://playvolutionhq.com/wp-content/uploads/2018/03/Imagination-Playground-Theory-of-Loose-Parts-Simon-Nicholson.pdf',
 nich2='https://playvolutionhq.com/wp-content/uploads/2024/12/theory-of-loose-parts-Open-University.pdf',
 ou='https://www.open.ac.uk/blogs/History-of-the-OU/?p=2250',
 stott='https://arrow.tudublin.ie/context/aaschadpart/article/1058/viewcontent/Systems_in_Play_Simon_Nicholson_s_Design_12_Course__University_of_California__Berkeley__1966.pdf',   # Word: a file on his Mac
 asla1='https://www.asla.org/news-insights/the-field/in-the-flow-loose-parts-play', asla2='https://www.asla.org/news-insights/the-field/in-the-flow-loose-parts-play-take-two',
 manual='https://www.popupadventureplay.org/wp-content/uploads/2019/08/Loose-Parts-Manual.pdf',
 toolkit='https://www.inspiringscotland.org.uk/wp-content/uploads/2019/07/Loose-Parts-Play-Toolkit-2019-web.pdf',
 reslist='https://creativestarlearning.co.uk/wp-content/uploads/2020/06/EY-Outdoor-Loose-Parts-Play-Resource-List-.pdf',
 ipa='https://ipausa.org/wp-content/uploads/2021/08/loose-parts-play-by-ipa.pdf',   # Word: ipaworld.org, gone; the same PDF
 ndna='https://ndna.org.uk/wp-content/uploads/2022/07/Wales-Introduction-to-Loose-Parts-Play-Factsheet.pdf',
 scot='https://www.playscotland.org/resources/print/Playful-Schools-Toolkit-for-delivering-Loose-Parts-Play-in-Covid19.pdf?plsctml_id=20530',
 mb1='https://miriambeloglovsky.com/books/', mb2='https://miriambeloglovsky.com/about/', mb3='https://miriambeloglovsky.com/the-theory-of-loose-parts-revealed-a-comprehensive-guide-for-educators/',
 mb4='https://miriambeloglovsky.com/wondering-what-to-do-with-loose-parts/', mb5='https://drive.google.com/file/d/1VDX3zFifGV6W8yTU3-FFTDCBfBQ49ebw/view',
 gull='http://insideoutsidemichiana.blogspot.com/',   # Word: "insideoutsidemichiana"
 gullpb='https://naturalstart.org/sites/default/files/journal/9._loose_parts_book_reviews.pdf', gull2='http://insideoutsidemichiana.blogspot.com/2016/04/loose-parts-books.html', gull3='http://insideoutsidemichiana.blogspot.com/2017/12/loose-parts-professional-development.html',
 psu='http://bkc-od-media.vmhost.psu.edu/documents/HO_Pre_Environments-OpenEnded.pdf', learn71='https://learn71.ca/wp-content/uploads/2021/12/Loose-parts-getting-started.pdf', childdev='https://www.childdev.com/wp-content/uploads/2023/08/Loose-Parts-Guide-ebook.pdf',
 fact1='https://www.mbkgroup.co.uk/wp-content/uploads/2021/02/7.-Loose-Parts-Fact-Sheet.pdf',   # Word: mbktraining.co.uk, moved here
 fact2='https://www.pkc.gov.uk/media/37604/Let-the-Children-Play-Loose-Parts-Play/pdf/Let_the_Children_Play_-_Loose_Parts_Play.pdf',
 pv5='https://playvolutionhq.com/5-sources-for-amazing-loose-parts/', eil1='https://earlyimpactlearning.com/materials-for-loose-parts-play-at-least-100-ideas/', eil2='https://earlyimpactlearning.com/14-benefits-of-loose-parts-play-with-examples/',
 emp='https://theempowerededucatoronline.com/2017/05/open-ended-play-materials-for-outdoors.html/', schema='https://www.brucecounty.on.ca/sites/default/files/Loose%20Parts%20By%20Schema_0.pdf',
 edutopia='https://www.edutopia.org/article/integrating-loose-parts-play-preschool-program', outto='https://outtoplay.ca/when-a-junkyard-becomes-beautiful-what-its-like-to-play-and-teach-with-big-loose-parts/',
 outsiders='https://theoutsidersplayadvocates.com/blog/what-are-the-best-loose-parts', wonder='https://worldforumfoundation.org/wp-content/uploads/2020/11/256-EXCHANGE-WONDER.pdf',
 lld1='https://learninglandscapesdesign.com/why-loose-parts-rule-the-world-of-play/', lld2='https://learninglandscapesdesign.com/natural-loose-parts/', lld3='https://learninglandscapesdesign.com/loose-parts-play-the-hall-of-fame/',   # lld3: no link in Word
 unicorn='http://www.jaggo.ie/wp-content/uploads/2013/08/imadeaunicorn.pdf', cp1='https://www.communityplaythings.com/resources/articles/the-return-of-play', cp2='https://www.communityplaythings.com/resources/articles/the-learning-in-loose-parts',
 cp3='https://www.communityplaythings.com/resources/articles/10-favorite-math-activities-outdoors',   # Word's address leads here: the author's newer version
 putney='https://www.putneyschool.org/explore-putney/', putney2='https://www.putneyschool.org/wp-content/uploads/2025/11/LooseParts_Feature_F25.pdf', ajp='https://www.museumofplay.org/app/uploads/2024/11/AJP-16-2-3-Article-3-Loose-Parts.pdf',
 almon='https://static1.squarespace.com/static/5d24bb215f3e850001630a72/t/5d3776b2c5b24900015ca8a7/1563915961429/Playing_It_Up_With_Loose_Parts.pdf')


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    A = lambda k, t, c='': '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, U.get(k, k).replace('&', '&amp;'), t)
    PDF = lambda k: A(k, 'PDF', ' class="pdf"')
    def one(sel, start):
        x = [e for e in main.select(sel) if T(e).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    figs = {re.search(r'image\d+', f.find('img')['data-name'])[0]: f for f in main.select('figure')}; assert len(figs) == 15, sorted(figs)
    # --- everything after the essay is rebuilt below, from Word
    last = one('p', 'These Play Things can be used alone'); keep = {k: figs[k] for k in ('image7', 'image8', 'image9', 'image10', 'image11', 'image12', 'image13', 'image14', 'image15', 'image16')}
    for f in keep.values():
        f.extract()
        if f.has_attr('style'): f['style'] = ';'.join(x for x in f['style'].split(';') if x.strip() and not x.strip().startswith('--h:'))
    sec = last.find_parent('section')
    for x in list(sec.find_next_siblings()): x.decompose()
    for x in list(last.find_next_siblings()): x.decompose()
    for x in list(main.select('.mm-row,.photo-row,.mm-float,.ext-float')):
        if not x.find('img'): x.decompose()
    # --- the essay
    for p in main.find_all('p'):
        for a, b in ESSAY:
            if a in p.get_text():
                h = ''.join(str(c) for c in p.contents); pat = re.sub(r'(?:\\?\s)+', r'(?:\\s|<[^>]+>)+', r'(?:<[^>]+>)*'.join(re.escape(c) for c in a)) if a not in h else re.escape(a)
                n = re.subn(pat, lambda m: b, h); assert n[1] == 1, (a, n[1]); p.clear(); p.append(BeautifulSoup(n[0], 'html.parser'))
    p = one('p', 'In 1971'); h = ''.join(str(c) for c in p.contents); i, j = h.index('titled '), h.index('in which he stated'); p.clear()
    p.append(BeautifulSoup(h[:i] + 'titled \u201c<em>How NOT to Cheat Children: The Theory of Loose Parts</em>\u201d in the journal <em>Landscape Architecture</em>, ' + h[j:], 'html.parser'))
    for a, b in ESSAY: assert b in re.sub(r'\s+', ' ', main.get_text()) or 'organi' in b, b
    first = one('p', 'Natural materials'); d = B('<div class="mm-labs mm-wide"></div>'); first.insert_before(d)
    for lab in ('Natural materials:', 'Manufactured objects:', 'Abstract elements:'):
        x = one('p', lab); t = T(x)[len(lab):].strip(); d.append(B('<p class="mm-hanglab"><span class="mm-lab"><span class="mm-blue">%s</span> </span>%s</p>' % (lab, t))); x.decompose()
    for x in main.find_all('h2', class_='mm-hc-FF0000'): x['class'] = ['mm-hc-EE0000']   # the site has one red
    for x in list(main.select('p a')):   # a comma stands outside its link
        if x.get_text().endswith(','): x.replace_with(BeautifulSoup(str(x).replace(',</a>', '</a>,'), 'html.parser'))
    kx = one('h2', 'Play KX').find_parent('section'); pv = kx.find_previous_sibling('section')
    for g in main.select('p.mm-gl'): g.extract()
    pv.append(B('<p class="mm-gl"></p>'))   # his divider above Play KX, inside the section before it as on the finished pages (the spacing script passes over it otherwise)
    assert len(main.select('p.mm-gl')) == 1
    one('h2', 'Play KX')['class'] = ['mm-hc-EE0000', 'mm-noline']   # his words, 2 Jan 2027, 21:07: "Play KX - remove the red line"; 22 under it: pages/loose-parts-post.py
    for x in list(main.find_all(string=True)):   # curly marks and short dashes throughout
        y = re.sub(r'(^|[\s(])"(?=\S)', '\\1\u201c', str(x)).replace('"', '\u201d'); y = re.sub(r"(^|[\s(])'(?=\w)", '\\1\u2018', y).replace("'", '\u2019').replace(' \u2013 ', ' - ')
        if y != x: x.replace_with(NavigableString(y))
    # --- the lists: the Resources layout of 4.2
    H = lambda t: '<h3 class="material-name res-src">%s</h3>' % t
    D = lambda h: '<p class="res-desc">%s</p>' % h
    def I(t, u=None, grp='', ink='', after='', gap=''): return '<div class="res-item"%s%s><span class="res-title">%s%s</span>%s%s</div>' % (' data-pdf-group="%s"' % grp if grp else '', ' data-gap="%s"' % gap if gap else '', t, '<span class="mm-ink">%s</span>' % ink if ink else '', ' ' + PDF(u) if u else '', after)
    E = lambda *x: '<div class="res-entry">%s</div>' % ''.join(x)
    S = lambda t, *x: '<section class="section" id="%s"><h2 class="mm-hc-00B050">%s</h2>%s</section>' % (re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-'), t, ''.join(x))
    ROW = lambda n, *k: '<div class="mm-row" data-above="40" data-level="%d"><div class="mm-imgs">%s</div></div>' % (n, ''.join(str(keep.pop(i)) for i in k))
    TWO = lambda t, u, gap: '<div class="res-item mm-two"%s><span class="res-title">%s</span> <span class="mm-ink">%s</span></div>' % (gap, t, A(u, 'here'))
    LINE = '<p class="mm-gl"></p>'   # his words, 2 Jan 2027, 21:09 and 21:12: a divider before every red heading in Resources and in Ideas and Materials
    chart = '<div class="mm-float mm-tall"><div class="mm-imgs">%s</div></div>' % keep.pop('image7')
    q = lambda t: t.replace("'", '\u2019')
    res = S('Resources',
      E(D(q("There are two versions of Simon Nicholson's article: the original article, titled <em>How NOT To Cheat Children: The Theory Of Loose Parts</em>, first appeared in a 1971 issue of <em>Landscape Architecture</em>. The Open University later published an expanded version titled <em>The Theory of Loose Parts</em>.")),
        I('How NOT to Cheat Children: The Theory of Loose Parts', 'nich1', 'a', after=' (7\u00a0pages)'), I('The Theory of Loose Parts', 'nich2', 'a', after=' (10\u00a0pages)'),
        LINE + H('TAD292 <em>Art and environment</em> (1976-85)'), D('Two articles about this course, in which Simon Nicholson sought to develop <em>\u2018Strategies for creative work.\u2019</em>'),
        D('The Open University: %s' % A('ou', 'Decades of impact: TAD292 lives on')), I(q("Systems in Play: Simon Nicholson's Design 12 Course, UC Berkeley, 1966,"), 'stott', ink=' by Timothy Stott')),
      LINE + E(H('American Society of Landscape Architects'), I('In the Flow: Loose Parts Play'), D('\u2018Take a look at some of the %s that our team compiled of children engaging in loose play in the woods, on the playground, at the shore, and some of the projects they have left behind for others to enjoy.\u2019' % A('asla1', 'images')),
        I('In the Flow: Loose Parts Play, Take Two'), D('\u2018Enjoy this %s and please consider how loose parts play opportunities can be safely programmed into your projects.\u2019' % A('asla2', 'second photo series'))),
      LINE + E(H('Playground Ideas'), I('Loose Parts Manual', 'manual', 'b'), '<div class="mm-pair" data-gap="40">%s%s</div>' % (I('Loose Parts Play - A Toolkit', 'toolkit', 'b'), I('Resource List', 'reslist')),
        D('\u2018A guideline on how to develop the skills to support inclusive, all-weather, unstructured, and imaginative outdoor play, including theory and practical guidance, as well as pages to print, photocopy, and share.\u2019')),
      LINE + E(H('International Play Association'), I('Loose Parts Play in Good Times and Bad', 'ipa', 'c')),
      LINE + E(H('National (Wales) Day Nurseries Association'), I('A Brief Introduction to Loose Parts Play', 'ndna', 'c')),
      LINE + E(H('Play Scotland'), I('Toolkit for delivering Loose Parts Play in COVID-19', 'scot', 'c'), D('\u2018The toolkit includes a description of what Loose Parts Play is, a summary of the importance of Loose Parts Play, considerations for planning and risks associated with engaging in Loose Parts Play during COVID-19, a list of resources, and a hygiene checklist.\u2019')),
      LINE + E(H('Playful Transformation'), D('Miriam Beloglovsky has written a number of %s on Loose Parts, and \u201cfounded %s with the mission to weave together play, collaboration, public policy, education, critical reflection, inquiry, creativity, and innovation. Play is central to human transformation, building community, and enhancing education, leading to authentic equity and civil society.\u201d' % (A('mb1', 'books'), A('mb2', 'Playful Transformation'))),
        I('The Theory of Loose Parts Revealed: A Comprehensive Guide for Educators'), D('%s how the Theory of Loose Parts play can transform your play ecosystem into a culture of creativity and inquiry. Understand its meaning and application to effectively use unscripted materials in early childhood education.' % A('mb3', 'Discover')),
        I('Wondering what to do with Loose Parts?'), D('An %s about \u201chow the understanding of Loose Parts has deviated from the original concept [and] misconceptions and misunderstandings that keep emerging.\u201d' % A('mb4', 'article')),
        I('Checklist Infographic', 'mb5', ink=' - Loose Parts for children with diverse abilities.')),
      LINE + E(H('Dr. Carla Gull'), D('Dr. Gull teaches at the University of Phoenix, hosts the podcast <em>Loose Parts Nature Play</em>, leads nature programming in her local area, facilitates professional development in early childhood, and shares insights on %s on social media.' % A('gull', '<em>Loose Parts Play</em>')),
        I('Picture Books in which children use Loose Parts', 'gullpb'), D('\u201cThese books look at children using loose parts in some way, often in a natural context.\u201d'), D('More %s and <em>Loose Parts Professional Development Books</em> %s.' % (A('gull2', 'here'), A('gull3', 'here')))),
      ROW(3, 'image12', 'image11', 'image10', 'image9', 'image8'))
    ideas = S('Ideas and Materials for Teachers and Playworkers',
      E(chart, I('Open-Ended Materials and Loose Parts', 'psu', 'd'), I('Getting Started with Loose Parts', 'learn71', 'd'), I('A Guide &amp; Inventory Of Loose Parts', 'childdev', 'd'), I('Loose Parts Fact-Sheet 1', 'fact1', 'd'), I('Loose Parts Fact-Sheet 2', 'fact2', 'd'),
        I('5 Sources for Amazing Loose Parts', ink=', from ' + A('pv5', '<span class="mm-redlink">Playvolution HQ</span>')), I(A('eil1', 'Materials For Loose Parts Play - At Least 100 Ideas')),
        I('Using Open Ended Materials in Outdoor Play'), D('A detailed blog post from %s' % A('emp', 'The Empowered Educator')), I('Loose Parts and Intelligent Playthings Categorized By Schema', 'schema'),
        I('Integrating Loose Parts Play in a Preschool Program'), D('Children use pine cones, old toys, and more in %s, but it\u2019s important that they also get a chance to play with bigger aspects of their learning environment and shape it according to their own vision.' % A('edutopia', 'loose parts play'))),
      LINE + E(H('Out to Play Forest and Nature School'), I('When a Junkyard Becomes Beautiful: What it\u2019s like to %s with big loose parts' % A('outto', 'play and teach'))),
      LINE + E(H('The Outsiders - Outside School Hours Care'), I(A('outsiders', 'What are the best loose parts?')), I(A('eil2', '14 Benefits Of Loose Parts Play With Examples'))),
      LINE + E(H('Nature Action Collaborative For Children'), I('Set Your Imagination Loose with Large Loose Parts!', 'wonder')),
      LINE + E(H('Learning Landscapes Design'), '<div class="mm-twos" data-gap="22">%s%s%s%s</div>' % (TWO('Why Loose Parts Rule the World of Play', 'lld1', ''), TWO('Natural Loose Parts', 'lld2', ' data-gap="40"'), TWO('Loose Parts Play - The Hall of Fame', 'lld3', ' data-gap="40"'),
        '<p class="res-desc" data-gap="22">\u2018Who does loose parts play well? This post outlines our list of loose parts rock stars, their foci, and a glimpse into the resulting play. The activities are self-chosen, the materials are flexible, the play and learning is inevitable.\u2019</p>')),
      LINE + E(H('Community Playthings'), I('I Made a Unicorn: Open-ended Play with Blocks and Simple Materials', 'unicorn'), I('The Return of Play', ink=', by ' + A('cp1', 'Joan Almon')), I('The Learning in Loose Parts', ink=', by ' + A('cp2', 'Heather Fox and Susie Wirth')),
        I('Math Play with Loose Parts', ink=', a post by %s which contains many useful ideas and photos.' % A('cp3', 'Dorie Ranheim'))),
      LINE + E(H('The Putney School'), D('A %s in Putney, Vermont. <span class="mm-blue">\u2018The Theory of Loose Parts: Putney is a Loose Parts</span> <span class="mm-keep"><span class="mm-blue">School.\u2019</span> %s</span>' % (A('putney', 'school'), PDF('putney2')))),
      E(I('The Role of Materials, Relationships, Space, and Time in Children\u2019s Loose Parts Play', 'ajp'),
        D('\u2018The authors review the historical foundations of loose parts play, focusing on influential individuals and theories, and compare the prominent materials used in each approach to the current application of loose parts in early learning environments. They discuss loose parts -pipe cleaners, acorns, fabric, stones, and so forth- as versatile materials not originally intended for children\u2019s play that they can manipulate, modify, and use in their play activities, elaborate four key factors in play that influence children\u2019s participation, and they highlight some developmental benefits.\u2019')),
      ROW(4, 'image15', 'image16', 'image14', 'image13'))
    books = S('Books', E(I('Loose Parts: Inspiring Play in Young Children'), D('Miriam Beloglovsky and Lisa Daly')), E(I('Playing it Up with Loose Parts, Playpods, and Adventure Playgrounds', 'almon'), D('Joan Almon, The Alliance for Childhood.')), E(I('Beautiful Stuff: Learning with Found Materials'), D('Cathy Weisman Topal and Lella Gandini')))
    for x in (res, ideas, books): main.append(B(x))
    for x in main.select('.res-item[data-pdf-group="a"]'): x['data-pg'] = ''   # tablets: title, label and number of pages on lines of even length beside the chart
    z = s.new_tag('script') if hasattr(s, 'new_tag') else B('<script></script>'); z.string = PG; main.append(z)
    for x in main.find_all('span', style=re.compile('0F1115')): del x['style']   # text black, 2 Jan 2027
    assert not keep, list(keep); main.smooth()
    for w in ('-by', '-pipe'):   # his dash stays on the line of the word after it (phones), 2 Jan 2027
        t = [x for x in main.find_all(string=re.compile(' %s ' % w))]; assert len(t) == 1, (w, len(t))
        t[0].replace_with(BeautifulSoup(str(t[0]).replace('&', '&amp;').replace(' %s ' % w, ' <span class="mm-nb">%s</span> ' % w), 'html.parser'))
    n = [a['href'] for a in main.find_all('a', href=True)]; assert len(n) == 50, len(n); assert len(main.find_all('img')) == 15
    lost = [k for k, u in U.items() if u not in n]; assert not lost, lost
    report.append(('settings', 'lists rebuilt from Word: %d links, 15 images' % len(n), ''))


CSS = ('html body main section > h2.mm-hc-EE0000.mm-noline{border-bottom:0 !important}html body main .mm-nb{white-space:nowrap}html body main .mm-labs p{margin:0 !important;padding-top:0 !important;padding-bottom:0 !important}html body main .mm-labs.mm-wide p + p{margin-top:8px !important}'
       'html body main p.res-desc .mm-blue{display:inline !important}'
       'html:not(#mm-u):not(#mm-v) body main .mm-tall .pim{height:364px !important;width:auto !important;max-height:none !important}'
       'html body main .mm-pair{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:24px}'
       'html body main .res-item.mm-pdf-inline a.pdf[href*="playvolutionhq.com/wp-content"]{margin-right:19.5px}@media (max-width:640px){html body main .res-item a.pdf[href*="playvolutionhq.com/wp-content"]{margin-right:19.5px}}'   # the number of pages 24 after the label
       '@media (min-width:641px){html body main .mm-twos{display:grid;grid-template-columns:max-content 1fr;column-gap:24px}html body main .mm-twos > *{grid-column:1/-1}html body main .mm-twos > .mm-two{display:grid !important;grid-template-columns:subgrid}}')
CSS += '@media (max-width:640px){html body main .res-item[data-pg]{white-space:nowrap}html body main .res-item[data-pg] .res-title{white-space:normal}}html body main .res-item .res-title a:has(.mm-redlink),html body main .res-item .mm-redlink{color:#EE0000 !important}@media (max-width:640px){html body main .mm-two > span + span{margin-left:20.4px}html body main .mm-pair > .res-item + .res-item{margin-top:12px !important}}'
PG = "(function(){var g=document.querySelectorAll('main .res-item[data-pg]');function f(){[].forEach.call(g,function(e){if(innerWidth<641)e.removeAttribute('data-pdf-group');else e.setAttribute('data-pdf-group','a')})}f();addEventListener('resize',f);var d=document.querySelector('main .mm-tall'),p=d&&d.nextElementSibling;function k(){if(innerWidth<=640)p.setAttribute('data-gap','40');else p.removeAttribute('data-gap')}if(p){k();addEventListener('resize',k)}})();"
