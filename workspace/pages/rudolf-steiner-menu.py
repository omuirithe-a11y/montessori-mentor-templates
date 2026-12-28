import gzip,re
h=gzip.open('/home/claude/mm/pages/final-27dec/comenius.html.gz','rt',encoding='utf8').read()
for n,u in (('John Locke','john-locke'),('Jean-Jacques Rousseau','jean-jacques-rousseau'),('Johann Pestalozzi','johann-heinrich-pestalozzi'),('Friedrich Fröbel','friedrich-froebel'),('Jean Marc Itard','jean-marc-itard'),('Édouard Séguin','edouard-seguin'),('John Dewey','john-dewey'),('Rudolf Steiner','rudolf-steiner')):
    o='<span class="np">%s</span>'%n; print(n,h.count(o)); h=h.replace(o,'<a href="/%s/">%s</a>'%(u,n))
open('/home/claude/st/menu-ref.html','w',encoding='utf8').write(h)
