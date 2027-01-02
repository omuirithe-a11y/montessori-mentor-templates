"""2 Jan 2027, 13:51, his words: "Every template should have 40 below the gero and 40 above the footer". The Resources template had 66 and 66 (3 Nov; 20 Oct); Essay and Education already had 40 and 40.
patch(text) is used on the Resources template and, with the next menu update, on the finished Resources pages. Above 640 only; from the image to the capitals of the first line, and from the line itself (not the tails) or the last image to the footer.
The 66 between an introduction and the next element (3 Nov 19:50) is a different space and is not touched."""
import sys
P=[("else fit(x,hb);","else fit(x,hb,40);   /* 2 Jan 2027 (owner 13:51): 40 below the hero in every template; was 66 */\n"),
   ("pt+60.5-gap","pt+40-gap"),
   ("G=ph?40:60;","G=40;   /* 2 Jan 2027 (owner 13:51): 40 above the footer in every template, from the line itself; was 60 from the tails */\n"),
   ("b=Math.max(b,base+cv.measureText(s[i]).actualBoundingBoxDescent);","b=Math.max(b,base);")]
def patch(t):
    t=t.replace("base+cv.measureText('g').actualBoundingBoxDescent);","base+cv.measureText(s[i]).actualBoundingBoxDescent);")   # the older footer script, on pages of 25 Dec and before
    for a,b in P:
        assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    return t
if __name__=='__main__':
    for f in sys.argv[1:]:
        s=patch(open(f,encoding='utf-8',newline='').read());open(f,'w',encoding='utf-8',newline='').write(s);print('corrected',f)
