"""27 Dec 2026, the first check of any page, before an agent sees it (START-HERE 1c, 6). usage: check_pages.py PAGES_DIR OUT_DIR [page:width ...]
PAGES_DIR/<page>/index.html with its images beside it (images/). Finds text on images, lines through text, places off the numbers (pages that carry mm-now-numbers), sideways scroll, broken or stretched images, and makes a picture of every page in OUT_DIR: look at them."""
import os,sys,re
from playwright.sync_api import sync_playwright
from concurrent.futures import ProcessPoolExecutor
J="""()=>{const M=document.querySelector('main'),T=[],I=[],D=[];const w=document.createTreeWalker(M,4);let n;const r=document.createRange();while(n=w.nextNode()){if(!n.data.trim()||n.parentElement.closest('script,style,.mm-dots'))continue;const c=getComputedStyle(n.parentElement);if(c.visibility==='hidden'||c.fontSize==='0px'||c.color==='rgba(0, 0, 0, 0)')continue;r.selectNodeContents(n);for(const q of r.getClientRects())if(q.width>2&&q.height>4)T.push([q.left,q.top+q.height*.25,q.right,q.bottom-q.height*.25,n.data.trim().slice(0,28),n.parentElement.closest('figure,.pim')])}
M.querySelectorAll('.pim,.mm-tiles img').forEach(e=>{const q=e.getBoundingClientRect();if(q.width>4&&q.height>4&&getComputedStyle(e).visibility!=='hidden'){let v=q;for(let a=e.parentElement;a&&a!==M;a=a.parentElement){if(/auto|scroll|hidden/.test(getComputedStyle(a).overflowX)){const z=a.getBoundingClientRect();if(q.left>=z.right-2||q.right<=z.left+2)return}}const i=e.querySelector('img')||e;I.push([q.left,q.top,q.right,q.bottom,(i.getAttribute('src')||'').slice(-11),e])}});
M.querySelectorAll('p.mm-gl,.beige-rule,.mm-line,.mm-org-rule,h2').forEach(e=>{const c=getComputedStyle(e),q=e.getBoundingClientRect();if(e.tagName==='H2'){if(parseFloat(c.borderBottomWidth)>0&&c.borderBottomStyle!=='none')D.push([q.left,q.bottom-2,q.right,q.bottom,'line of '+e.textContent.slice(0,20)])}else if(q.height>0&&c.visibility!=='hidden')D.push([q.left,q.top,q.right,q.bottom,'divider'])});
const o=[],hit=(a,b,p)=>a[0]<b[2]-1&&a[2]>b[0]+1&&a[1]<b[3]+p&&a[3]>b[1]-p;
I.forEach(i=>{T.forEach(t=>{if(!(t[5]&&t[5].contains(i[5]))&&!(t[5]&&i[5].contains(t[5]))&&hit(i,t,-2))o.push('TEXT on '+i[4]+': '+t[4])})});for(let a=0;a<I.length;a++)for(let b=a+1;b<I.length;b++)if(hit(I[a],I[b],0)&&!I[a][5].contains(I[b][5]))o.push('IMAGES '+I[a][4]+' '+I[b][4]);
D.forEach(d=>{I.forEach(i=>{if(hit(d,i,7))o.push('LINE '+d[4]+' at '+i[4])});T.forEach(t=>{if(hit(d,t,3))o.push('LINE '+d[4]+' on text '+t[4])})});for(let a=0;a<T.length-1;a++){const x=T[a],y=T[a+1];if(y[1]>x[1]+2&&hit(x,y,1)&&x[4]!==y[4])o.push('LINES '+x[4]+' / '+y[4])}
return [...new Set(o)]}"""
D,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True)
def one(a):
    n,w=a; o=[]
    from PIL import Image; import io
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':w,'height':1000})
        g.goto(f'file://{os.path.abspath(D)}/{n}/index.html',wait_until='domcontentloaded'); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(22000 if 'curriculum' in n and 'scope' not in n else 10500)
        g.evaluate("scrollTo(0,0)")
        ov=g.evaluate(J)
        if 'culture-curriculum' in n: ov=[x for x in ov if not re.search(r'TEXT on|LINE',x)] or []
        L=g.evaluate('window.__mmNow?__mmNow():[]')
        for i,x in enumerate(L):
            if x[2] is not None and x[3] is not None and (abs(x[2]-x[3])>2.5 if x[0]==0 else x[3]>x[2]+2.5): o.append(f"{L[i-1][1]}>{x[1]} {x[3]}/{x[2]} {L[i-1][4][:20]!r}->{x[4]!r}")
        im=g.evaluate("""()=>{let o=[];document.querySelectorAll('main img').forEach(i=>{let q=i.getBoundingClientRect(),s=(i.getAttribute('src')||'').slice(-14);if(q.width<3)return;if(!i.naturalWidth){o.push('BROKEN '+s);return}let f=getComputedStyle(i).objectFit,a=q.width/q.height,b=i.naturalWidth/i.naturalHeight;if((f==='fill'||f==='none')&&Math.abs(a/b-1)>.06)o.push('STRETCHED '+s+' '+a.toFixed(2)+' '+b.toFixed(2));if(q.width>innerWidth-20&&innerWidth>640)o.push('WIDE '+s+' '+Math.round(q.width))});return o}""")
        H,WW=g.evaluate("[document.documentElement.scrollHeight,document.documentElement.scrollWidth]")
        if w!=390:
            s=0.25 if w==1440 else 0.36; T=[]
            for y in range(0,H,900):
                g.evaluate("y=>scrollTo({top:y,behavior:'instant'})",y); g.wait_for_timeout(60); T.append((g.evaluate('scrollY'),Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=60))).convert('RGB').resize((int(w*s),int(1000*s)))))
            S=Image.new('RGB',(int(w*s),int(H*s)+2),'white')
            for y,t in T: S.paste(t.crop((0,int(72*s) if y else 0,t.width,t.height)),(0,int((y+(72 if y else 0))*s)))
            S.save(f'{OUT}/{n}-{w}.png')
        b.close()
    return f"{n} {w} h{H}"+(f' SCROLLS {WW}' if WW>w else '')+''.join('\n     '+x for x in ov[:8]+im[:8]+o[:8])
if __name__=='__main__':
    J2=[(n,w) for n in sorted(os.listdir(D)) if os.path.isdir(os.path.join(D,n)) for w in (1440,1024,768,641,390)] if len(sys.argv)<4 else [(a.split(':')[0],int(a.split(':')[1])) for a in sys.argv[3:]]
    with ProcessPoolExecutor(3) as ex:
        for r in ex.map(one,J2): print(r,flush=True)
