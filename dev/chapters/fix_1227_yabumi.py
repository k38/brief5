p='src.html'
s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,a
  s=s.replace(a,b)
R("{const a=arrowM(LT,0,0,0,0,0,.5);bx(LT,.09,.05,.12,'#f6f0dc',0,.0,.04);}","{arrowM(LT,0,0,0,0,0,.5);cy(LT,.026,.026,.13,'#f6f0dc',0,.04,0,0,0,0,8);for(const y of [.0,.08])cy(LT,.029,.029,.012,'#a8231d',0,y,0,0,0,0,8);LT.scale.setScalar(1.35);}")
R("const z=.0-k*10,y=1.25+k*1.5+Math.sin(Math.min(1,k)*Math.PI)*1.1;LT.position.set(.3-k*.25,y,z);LT.rotation.x=.35-k*.7;",
  "const u=Math.min(1,k);LT.position.set(.36-u*.68,1.3+u*1.75+Math.sin(u*Math.PI)*.42,-.3-u*11.6);/* 矢の先は、いつも飛ぶむきへ */LT.quaternion.setFromUnitVectors(V3(0,1,0),V3(-.68,1.75+Math.cos(u*Math.PI)*Math.PI*.42,-11.6).normalize());")
R("const k=((t-t0)%4.5)/1.6;LT.visible","const k=((t-t0)%4.5)/1.3;LT.visible")
open(p,'w').write(s)
