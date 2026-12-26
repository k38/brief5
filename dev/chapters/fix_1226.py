import re
F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:80],S.count(a)); S=S.replace(a,b)
# つながった腕：肩→ひじ→手
R("const SKIN='#e2b48c';","""const SKIN='#e2b48c';
/* 腕：肩 a → ひじ e → 手 h を、すきまなくつなぐ。o: w=太さ c=そで c2=ひじから先 sh=肩のまるみ el=ひじ当て hc=手 cf=そで口 */
const segM=(g,a,b,w,d,c)=>{const p=V3(...a),q=V3(...b),l=p.distanceTo(q),m=mesh(box(w,l+w*.5,d),M(c));m.position.copy(p).add(q).multiplyScalar(.5);m.quaternion.setFromUnitVectors(V3(0,1,0),q.sub(p).normalize());m.userData.up=1;g.add(m);return m;};
const udeM=(g,a,e,h,o)=>{const w=o.w||.05,U=m=>{m.userData.up=1;};if(o.sh)U(sp(g,o.sh,o.sc||o.c,a[0],a[1],a[2]));segM(g,a,e,w,w*1.08,o.c);U(sp(g,w*.62,o.el||o.c,...e));segM(g,e,h,w*(o.fw||.9),w*(o.fw||.9),o.c2||o.c);
 if(o.cf){const k=.8,m=V3(...e).lerp(V3(...h),k);segM(g,[m.x,m.y,m.z],V3(...e).lerp(V3(...h),k+.12).toArray(),w*1.12,w*1.12,o.cf);}U(sp(g,o.hr||.026,o.hc||SKIN,...h));};""")
# 騎士
i=S.index(" for(const s of [-1,1]){sp(g,.045,st,s*.112,.412,0,1,.9,1.1);}");j=S.index(" if(ride){arm(-1,-.95",i)
S=S[:i]+""" const W=o.w||'sword',arm=(s,rx,rz,y=.33,z=-.04)=>udeM(g,[s*.108,.405,0],[s*(.132+.12*rz),.335,.004],[s*(.135+.06*rz),y-.055,z-.065],{w:.046,c:st,sh:.047,el:dk,hc:dk});
"""+S[j:]
# 長弓兵（弓を引く姿はそのまま）
R("for(const s of [-1,1])bx(g,.05,.14,.056,c,s*.118,.33,-.03,-.45,0,s*.22);sp(g,.026,SKIN,-.15,.265,-.085);sp(g,.026,SKIN,.15,.265,-.085);longbowM","for(const s of [-1,1])udeM(g,[s*.092,.395,0],[s*.142,.33,.004],[s*.15,.265,-.085],{w:.05,c,sh:.036});longbowM")
# 弩の兵
R("for(const s of [-1,1])bx(g,.048,.14,.054,c,s*.105,.35,-.06,-.95,0,s*-.3);","")
R("sp(g,.026,SKIN,.02,.335,-.15);sp(g,.026,SKIN,-.02,.335,-.24);","udeM(g,[.092,.395,0],[.132,.325,-.05],[.02,.335,-.15],{w:.048,c,sh:.036});udeM(g,[-.092,.395,0],[-.118,.33,-.09],[-.02,.335,-.24],{w:.048,c,sh:.036});")
# 貴族
R("for(const s of [-1,1]){bx(g,.075,.15,.09,c,s*.128,y+.19,-.03,-.4,s*.2,s*.2);bx(g,.08,.03,.095,f,s*.15,y+.125,-.065,-.4,s*.2,s*.2);sp(g,.025,SKIN,s*.125,y+.105,-.1);}","for(const s of [-1,1])udeM(g,[s*.082,y+.228,0],[s*.138,y+.15,.0],[s*.112,y+.108,-.118],{w:.06,fw:1.1,c,sh:.044,cf:f,hr:.025});")
# 女の人・村の人・神父
R("for(const s of [-1,1])bx(g,.045,.13,.055,o.c2||c,s*.1,.33,-.03,-.45,0,s*.22);sp(g,.024,SKIN,-.12,.265,-.08);sp(g,.024,SKIN,.12,.265,-.08);","for(const s of [-1,1])udeM(g,[s*.076,.388,0],[s*.118,.328,.002],[s*.112,.268,-.085],{w:.044,c:o.c2||c,sh:.032,hr:.024});")
R("for(const s of [-1,1])bx(g,.048,.14,.056,c,s*.112,.335,-.02,-.4,0,s*.22);sp(g,.025,SKIN,.135,.27,-.08);sp(g,.025,SKIN,-.135,.27,-.08);","for(const s of [-1,1])udeM(g,[s*.085,.393,0],[s*.13,.33,.004],[s*.13,.268,-.082],{w:.047,c,sh:.035,hr:.025});")
R("for(const s of [-1,1]){bx(g,.07,.14,.08,c,s*.112,.33,-.03,-.6,0,s*.15);}sp(g,.028,SKIN,0,.285,-.12);","for(const s of [-1,1])udeM(g,[s*.07,.402,0],[s*.13,.325,-.02],[s*.02,.292,-.128],{w:.056,fw:1.05,c,sh:.04,hr:.024});")
# おじぎ：腰から上だけを前へ曲げる
R("""  out.add(new THREE.Mesh(b,o.material));});return out;}""","""  if(oj){const D=(oj*Math.PI)/180,H=n?.3:.345;for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i);let q=o.userData.up||r?1:Math.min(1,Math.max(0,(v.y-H+.03)/.08));q=q*q*(3-2*q)*D;const y=v.y-H,c=Math.cos(q),s=Math.sin(q);P.setXYZ(i,v.x,H+y*c+v.z*s,v.z*c-y*s);}}
  out.add(new THREE.Mesh(b,o.material));});return out;}""")
R("function hosoBake(g,k,p){const fy=","function hosoBake(g,k,p){const oj=/^oj/.test(p||'')?+p.slice(2):0,n=!!NB[k];const fy=")
R(":sit（すわる）",":sit（すわる） :oj30（腰から30度のおじぎ。体ごと rotation.x で倒さない）")
# 体ごと倒していた人を、おじぎに
ANG={'.2':22,'.24':38,'.3':32,'.16':20,'.26':28}
def f(m):
    return f"const j=put({m[1]},'{m[2]}:oj{ANG[m[4]]}',{m[3]});"
S,k=re.subn(r"const j=put\((P\.\w+),'(\w+)',([^;]*?)\);\s*j\.rotation\.order='YXZ';j\.rotation\.x=-(\.\d+);",f,S);print('j',k)
R("['h1','fy','h3','h4'][i],-1.3+i*.95,-1.0,HL-.3,1.4);m.rotation.order='YXZ';m.rotation.x=-.16;","['h1','fy','h3','h4'][i]+':oj16',-1.3+i*.95,-1.0,HL-.3,1.4);")
R("put(P.sari,k,x,z,HL+.1,1.42);m.rotation.order='YXZ';m.rotation.x=-.12;","put(P.sari,k+':oj14',x,z,HL+.1,1.42);")
R("put(P.hiro,k,x,z,rr(-.12,.12),1.4);m.rotation.order='YXZ';m.rotation.x=-.1;","put(P.hiro,k+':oj10',x,z,rr(-.12,.12),1.4);")
open(F,'w').write(S)
