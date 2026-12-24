exec(open('chapters/lib.py').read())
import re
# 「政敵」：本来味方なのに、かげでジャンヌと反対に動く場面だけ
S=re.sub(r"bgm:'senate',","",open('src.html').read())
FOE=["{bg:'hiro:konpi',tag:","{bg:'hiro:konpi',sp:'charles7'","{bg:'hiro:konpi',t:",
"{bg:'parim:asa',sp:'alenco2'","{bg:'parim:asa',t:'それは、王の命令",
"{bg:'map:fuyu13',tag:['1429年 10月'",
"{bg:'saiban:kosho',tag:","{bg:'saiban:kosho',sp:'cauchon'","{bg:'saiban:kosho',t:","{bg:'saiban:kosho',ev:'uru'"]
for a in FOE:
    assert S.count(a)==1,(a,S.count(a)); i=a.index(",")+1; S=S.replace(a,a[:i]+"bgm:'senate',"+a[i:])
def R(a,b):
    global S
    assert S.count(a)==1,(a[:60],S.count(a)); S=S.replace(a,b)
# 騎兵：その場でたおれて消え、つぎの列が遠くから来る
R("r.userData.b=rnd()*6;KG.add(r);K.push(r);}\n const G=new THREE.Group();g.add(G);for(let i=0;i<8;i++)put(G,'gen'",
"r.userData.b=rnd()*6;r.userData.dl=.04+rnd()*.3;r.userData.sd=i%2?1:-1;const mm=new Map();r.userData.m=[];r.userData.sh=[];r.traverse(o=>{if(!o.isMesh)return;if(o.castShadow)r.userData.sh.push(o);const c=m=>{if(!mm.has(m)){const q=m.clone();mm.set(m,q);r.userData.m.push(q);}return mm.get(m);};o.material=Array.isArray(o.material)?o.material.map(c):c(o.material);});KG.add(r);K.push(r);}\n"
""" /* k=0 走っている … .55 たおれた … 1 消えた */
 const fall=k=>K.forEach(r=>{const u=r.userData,a=Math.min(1,Math.max(0,(k-u.dl)/.24)),e=a*a,o=k<.68?1:Math.max(0,1-(k-.68)/.28);u.f=a;r.rotation.z=u.sd*1.45*e;r.position.y=.2*e;u.fz=.55*(1-(1-a)*(1-a));r.visible=o>.01;u.m.forEach(m=>{const t=o<1;if(m.transparent!==t){m.transparent=t;m.needsUpdate=true;}m.opacity=o;});u.sh.forEach(s=>{s.castShadow=o>.6;});});
 const G=new THREE.Group();g.add(G);for(let i=0;i<8;i++)put(G,'gen'""")
R("const S={z:-12,run:false,mode:'base'};","const S={z:-12,run:false,mode:'base',far:false};")
i=S.index(" const api={reset(){S.z=-12;S.run=false;fly(0)");j=S.index("\n",i)
S=S[:i]+""" const api={reset(){S.z=-12;S.run=false;S.far=false;fall(0);fly(0);pose(false);},
  async charge(){if(S.far){S.far=false;fall(0);S.z=-30;}const z0=S.z,z1=Math.max(z0,-7.8);S.run=true;await tween(.8+(z1-z0)*.11,k=>{S.z=z0+(z1-z0)*k;});S.run=false;},draw(){pose(true);},
  async shot(ok){S.run=true;await tween(.9,k=>fly(k));pose(false);if(ok){await tween(2.3,k=>fall(k));S.far=true;}else await tween(.6,k=>{S.z=Math.min(-7,S.z+.02);});S.run=false;fly(0);},end(){pose(false);}};"""+S[j:]
R("if(!a){S.z=n?-16:-12;pose(false);fly(0);}","if(!a){S.z=n?-16:-12;S.far=false;fall(0);pose(false);fly(0);}")
R("K.forEach(r=>{r.position.z=S.z-r.userData.d;if(S.run)gallop(","K.forEach(r=>{const f=r.userData.f||0;r.position.z=S.z-r.userData.d+(r.userData.fz||0);if(f>0)gallop(r.userData.h,r.userData.b,.5*(1-f));else if(S.run)gallop(")
R("'たおれた馬をよけて、つぎの列が来た！'","'息をつくまもなく、遠くから、つぎの列が来た！'")
# かぶとの面：まっすぐ正面に
R("bx(g,.09,.01,.02,'#1c1a1a',0,.503,-.068)","bx(g,.094,.012,.02,'#1c1a1a',0,.522,-.066)")
a=S.index("""<path d="M38 66 L56 62 L108 88""");b=S.index("""<path d="M70 12 C60 -2 90 -6 104 14""",a)
S=S[:a]+"""<path d="M40 64 Q70 54 100 64 C102 84 92 102 70 114 C48 102 38 84 40 64Z" fill="#c8d0d6"/><path d="M70 60 L86 90 L70 114Z" fill="#a4aeb6"/><path d="M70 60 L54 90 L70 114Z" fill="#dde3e8"/><path d="M44 71 L67 74 V79 L45 76Z M96 71 L73 74 V79 L95 76Z" fill="#1c1a1a"/><path d="M60 90 h.1 M64 96 h.1 M59 98 h.1 M76 96 h.1 M80 90 h.1 M81 98 h.1" stroke="#4a5058" stroke-width="3" stroke-linecap="round"/><circle cx="40" cy="66" r="4" fill="#d9b04a"/><circle cx="100" cy="66" r="4" fill="#d9b04a"/>"""+S[b:]
open('src.html','w').write(S);print('senate',S.count("bgm:'senate'"))
