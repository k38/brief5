p='src.html'
s=open(p).read()
for a,b in [("put(P.ya,k,x,-10.5,Math.PI,1.42,2.45)","put(P.ya,k,x*.72,-11.29,Math.PI,1.42,2.52)"),
 ("put(P.yobu,k,x*.8,-10.5,Math.PI,1.42,2.45)","put(P.yobu,k,x*.58,-11.29,Math.PI,1.42,2.52)"),
 ("T.add(place(soldier(k),x,2.4,-9.85,Math.PI,1.42))","T.add(place(soldier(k),x,2.4,-10.07,Math.PI,1.42))"),
 ("place(soldier('ea'),.2,2.4,-2.6,Math.PI,1.42),place(soldier('esh'),1.3,2.4,-2.6,Math.PI,1.42)","place(soldier('ea'),.2,2.4,-2.77,Math.PI,1.42),place(soldier('esh'),1.3,2.4,-2.77,Math.PI,1.42)"),
 ("T.add(place(soldier(k),x,2.5,-9.85,Math.PI,1.42))","T.add(place(soldier(k),x,2.5,-10.07,Math.PI,1.42))"),
 ("T.add(place(soldier(k),x,2.9,-11.85,Math.PI,1.42))","T.add(place(soldier(k),x,2.9,-12.07,Math.PI,1.42))"),
 ("DF.add(place(soldier(k),x,2.2,-8.85,Math.PI,1.42))","DF.add(place(soldier(k),x,2.2,-9.07,Math.PI,1.42))")]:
  assert s.count(a)==1,a
  s=s.replace(a,b)
open(p,'w').write(s)
