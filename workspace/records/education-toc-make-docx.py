import json,docx
from docx.shared import Pt,Cm,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement as O
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
D=json.load(open('toc.json'))
for d in D:
    n=[]
    for k,x in d['items']:
        n.append([k,x])
        if d['slug']=='comenius' and k=='blue' and x[-4:] in('1628','1631','1658'): n+=[['bold','Key Ideas'],['bold','Historical Significance']]
        if x=='Steiner and Goethe': n+=[['bold','Key Shared Ideas'],['bold','Divergences']]
    d['items']=n
json.dump(D,open('toc2.json','w'),ensure_ascii=False)
C=dict(red='EE0000',redsub='EE0000',blue='0432FF',green='00B050',black='000000',bold='000000')
IND=dict(red=0,green=0,black=0,blue=1,redsub=1,bold=2)
w=docx.Document();s=w.sections[0]
s.page_width,s.page_height=Cm(21),Cm(29.7)
s.left_margin=s.right_margin=Cm(2.3);s.top_margin=s.bottom_margin=Cm(1.9)
def font(st,sz,b=False):
    st.font.name='Georgia';st.font.size=Pt(sz);st.font.bold=b;st.font.color.rgb=RGBColor(0,0,0)
    rf=st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib): del rf.attrib[a]
    for a in('ascii','hAnsi','cs','eastAsia'): rf.set(qn('w:'+a),'Georgia')
n=w.styles['Normal'];font(n,11);n.paragraph_format.space_after=Pt(4)
l=n.element.get_or_add_rPr();g=O('w:lang');g.set(qn('w:val'),'en-GB');l.append(g)
for a,z in(('Title',20),('Heading 1',15)): font(w.styles[a],z)
pb=w.styles['Title'].element.pPr.find(qn('w:pBdr'))
if pb is not None: w.styles['Title'].element.pPr.remove(pb)
w.styles['Heading 1'].paragraph_format.space_before=Pt(0);w.styles['Heading 1'].paragraph_format.space_after=Pt(4)
def link(p,u):
    r=w.part.relate_to(u,docx.opc.constants.RELATIONSHIP_TYPE.HYPERLINK,is_external=True)
    h=O('w:hyperlink');h.set(qn('r:id'),r);x=p.add_run(u);x.font.color.rgb=RGBColor(5,99,193);x.font.underline=True;x.font.size=Pt(10);h.append(x._r);p._p.append(h)
def item(k,x):
    p=w.add_paragraph();p.paragraph_format.left_indent=Cm(IND[k]*1.0);p.paragraph_format.space_after=Pt(3)
    r=p.add_run(x);r.font.color.rgb=RGBColor.from_string(C[k]);r.bold=k=='bold';return p
def nm(d): return (d['num']+' ' if d['num'] else '')+d['title'][0]
w.add_paragraph('Education - possible tables of contents',style='Title')
w.add_paragraph('Every heading on the 13 Education pages, in its exact words and order, as on 28 December 2026. Delete the lines you don’t want in a table of contents.')
item('red','Red - main headings');item('blue','Blue - sub-headings');item('bold','Black bold - headings under a sub-heading');item('green','Green - Resources, Notes, Quotations and Photo Credits')
w.add_paragraph('Not listed: the names and titles of individual entries inside the Resources, Reading List and Photo Credits sections.').paragraph_format.space_before=Pt(6)
w.add_paragraph('Number of lines in each table of contents:').paragraph_format.space_before=Pt(8)
W=[Cm(9.6),Cm(2.2),Cm(2.4),Cm(2.2)]
T=w.add_table(rows=1,cols=4);T.style='Table Grid';T.autofit=False
def row(cells,v,b=False):
    for i,(c,x) in enumerate(zip(cells,v)):
        c.width=W[i];p=c.paragraphs[0];p.paragraph_format.space_before=p.paragraph_format.space_after=Pt(2.5);r=p.add_run(str(x));r.bold=b;r.font.size=Pt(10)
        if i:p.alignment=AL.CENTER
row(T.rows[0].cells,['Page','Red only','Red + blue','All'],True)
for i,x in enumerate(W): T.columns[i].width=x
for d in D:
    K=[k for k,_ in d['items']];gi=K.index('green')
    # red/blue counts: the essay itself; green sections and what is under them only in All
    R=[];sec=''
    for k in K:
        if k=='green':sec='g'
        elif k=='red':sec=''
        R.append((k,sec))
    r=sum(a=='red' for a,_ in R);b=sum(a=='blue' and z=='' for a,z in R);bk=K.count('black')
    row(T.add_row().cells,[nm(d),r or '-',(r+b) or '-',len(K)]);print(nm(d),r,r+b,len(K),bk)
q=w.add_paragraph('The History of Education has no red or blue headings: its list is the 17 educators. Jean-Marc Itard has no red headings, only blue. “Red + blue” leaves out the blue headings inside green sections.');q.paragraph_format.space_before=Pt(8)
for d in D:
    h=w.add_paragraph(nm(d),style='Heading 1');h.paragraph_format.page_break_before=True
    if len(d['title'])>1:w.add_paragraph(d['title'][1])
    p=w.add_paragraph('Preview: ' if d['prev'] else '');link(p,d['url']);p.paragraph_format.space_after=Pt(12)
    for k,x in d['items']:item(k,x)
w.core_properties.title='Education - possible tables of contents';w.core_properties.author=''
w.save('Education - possible tables of contents.docx')
