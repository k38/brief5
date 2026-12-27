import re
p='src.html'
s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:100])
  s=s.replace(a,b)
H=r"""/* ===== 地面のこまかさ（草地・土の道・石だたみ・雪・畑・砂）。どれも自前の乱数なので、場面のならびは変わらない ===== */
const RN=n=>{let sd=n;return()=>(sd=(sd*16807)%2147483647)/2147483647;},HX8=()=>geo('hx8',()=>new THREE.CircleGeometry(.5,8).rotateX(-Math.PI/2)),RK=()=>geo('rk',()=>new THREE.DodecahedronGeometry(.3,0));
/* 草地：色のむら、土の見える所、小石、草のたば、小さな花。gap(x,z)=true の所には置かない */
function kusaji(g,col,o={}){const r=RN(o.sd||137),z0=o.z0??3.3,z1=o.z1??-7,gap=o.gap||(()=>0),dy=o.y||0,X=z=>1.9+(z0-z)*.36,at=()=>{for(let k=0;k<8;k++){const z=z0-Math.pow(r(),1.25)*(z0-z1),x=(r()*2-1)*X(z);if(!gap(x,z))return[x,z];}return null;};
 const q=new THREE.Group(),C=HX8(),np=o.np??80;for(let i=0;i<np;i++){const a=at();if(!a)continue;const t=i%6===5,m=mesh(C,M(t?(o.tuti||iroM('#'+new THREE.Color(col).lerp(new THREE.Color(o.tc||'#a3956c'),.42).getHexString(),(r()-.5)*.03)):iroM(col,(r()-.5)*.055)),a[0],dy+.003+i*.00006,a[1]);const k=t?.35+r()*.5:.7+r()*1.3;m.scale.set(k*(1+r()*.7),1,k*.6);m.rotation.y=r()*.8-.4;q.add(m);}
 for(let i=0;i<(o.ni??30);i++){const a=at();if(a)sp(q,.018+r()*.028,['#b8b09a','#9a927e','#c4bca6'][i%3],a[0],dy+.01,a[1],1.3,.6,1);}for(let i=0;i<(o.nr??5);i++){const a=at();if(!a||Math.abs(a[0])<1.7)continue;const m=mesh(RK(),M(['#a49c8a','#b0a894','#8f8776'][i%3]),a[0],dy+.03,a[1]);m.scale.set(.35+r()*.35,.25+r()*.25,.35+r()*.3);m.rotation.y=r()*6;q.add(m);}
 const b=new THREE.Mesh(bakeG(q),VCM);b.receiveShadow=true;g.add(b);
 const t=kusaT(o.n??190,(rr0,i)=>{for(let k=0;k<8;k++){const z=z0-Math.pow(rr0(),1.15)*(z0-z1),x=(rr0()*2-1)*X(z);if(!gap(x,z)&&!(Math.abs(x)<.9&&z>-1&&z<1.3&&rr0()<.75))return[x,z];}return[0,-60];},{s:o.s||1.25,sd:(o.sd||137)+4,cs:o.cs,hana:o.hana===0?null:o.hana||['#fffaf0','#f0d46a','#c890a0']});t.position.y=dy;g.add(t);return[b,t];}
/* 土の道：ふみかためた土のむら、わだち、小石、道ばたの草。yoko=1 で左右にのびる道 */
function tutimiti(g,x0,z0,z1,W,col='#b0a078',o={}){const r=RN(o.sd||211),q=new THREE.Group(),C=HX8(),L=z0-z1,n=o.np||Math.round(L*11),dy=o.y||.024;for(let i=0;i<n;i++){const u=(i+r())/n,f=1+Math.max(0,u-.45)*.5,m=mesh(C,M(iroM(col,(r()-.5)*.06)),x0+(r()-.5)*W*1.08,dy+(i%40)*.0001,z0-u*L);m.scale.set((.4+r()*.7)*f,1,(.3+r()*.45)*f);m.rotation.y=r()*.6-.3;q.add(m);}
 for(const e of [-.36,.36])for(let i=0;i<L/.32;i++)bx(q,.085,.004,.34,iroM(col,-.075),x0+e+Math.sin(i*.4+e)*.04,dy+.0065,z0-.16-i*.32,0,(r()-.5)*.12,0);
 for(let i=0;i<L*3.2;i++)sp(q,.016+r()*.028,[iroM(col,.07),iroM(col,-.07),'#a8a090'][i%3],x0+(r()-.5)*W*1.25,dy+.004,z0-r()*L,1.3,.6,1);
 const b=new THREE.Mesh(bakeG(q),VCM);b.receiveShadow=true;const G=new THREE.Group();G.add(b);if(o.kusa!==0)G.add(kusaT(o.kusa||Math.round(L*9),(r0,i)=>[x0+(i%2?1:-1)*(W*.56+r0()*.3),z0-r0()*L],{s:1.05,sd:(o.sd||211)+3,cs:o.cs}));
 if(o.yoko){G.rotation.y=Math.PI/2;G.position.set(o.cx||0,0,o.cz||0);}g.add(G);return G;}
/* 石だたみ */
function isimiti(g,X,z0,z1,cols,o={}){const q=new THREE.Group(),P1=geo('hx6',()=>new THREE.CircleGeometry(.5,6).rotateX(-Math.PI/2)),r=RN(o.sd||43);let z=z0;while(z>z1){const f=(z<-5?2.1:z<-2.4?1.5:1.1)*(o.k||1),d=.21*f;for(let x=-X+r()*.1;x<X;){const w=(.18+r()*.13)*f;if(!o.mizo||Math.abs(x+w/2)>.08*f){const m=mesh(P1,M(cols[Math.floor(r()*cols.length)]),x+w/2,.006+r()*.004,z+(r()-.5)*.03);m.scale.set(w*1.12,1,d*1.1);q.add(m);}x+=w;}z-=d*.93;}if(o.mizo)bx(q,.1,.004,z0-z1,o.mizo,0,.004,(z0+z1)/2);
 for(let i=0;i<26;i++)bx(q,.05+r()*.05,.008,.02,['#b89a54','#8a7a5a'][i%2],(r()-.5)*X*1.7,.014,z0-r()*7,0,r()*6,0);const b=new THREE.Mesh(bakeG(q),VCM);b.receiveShadow=true;g.add(b);return b;}
/* 雪：ふきだまり、足あと、雪からのぞく草 */
function yukiji(g,o={}){const q=new THREE.Group(),r=RN(o.sd||61),C=HX8(),gap=o.gap||(()=>0),z1=o.z1??-5;for(let i=0;i<60;i++){const z=3.2-r()*(3.2-z1),x=(r()*2-1)*(1.9+(3.2-z)*.36);if(gap(x,z))continue;const m=mesh(C,M(['#eef4fa','#dbe5f0','#e4ecf5'][i%3]),x,.0135+i*.00006,z);m.scale.set(.8+r()*1.4,1,.35+r()*.5);m.rotation.y=r()*.6-.3;q.add(m);}
 for(let i=0;i<16;i++){const e=i%2?1:-1,z=3-r()*(3-z1),x=e*(1.5+r()*2.4);if(gap(x,z))continue;const m=mesh(geo('sph86',()=>new THREE.SphereGeometry(.5,8,6)),M('#f2f6fb'),x,.0,z);m.scale.set(.5+r()*.8,.12+r()*.14,.35+r()*.4);q.add(m);}
 /* 足あと */for(const [x0,z0,dx,dz] of o.asi||[[-.9,3.0,.05,-.3],[.7,2.8,.02,-.29],[1.3,2.4,-.12,-.26]])for(let i=0;i<13;i++){const x=x0+dx*i+(i%2?.07:-.07),z=z0+dz*i;const m=mesh(C,M('#b9c8dc'),x,.0185,z);m.scale.set(.085,1,.16);m.rotation.y=Math.atan2(dx,dz);q.add(m);}
 const b=new THREE.Mesh(bakeG(q),VCM);b.receiveShadow=true;const G=new THREE.Group();G.add(b,kusaT(o.n||80,(r0,i)=>{for(let k=0;k<8;k++){const z=3-r0()*(3-z1),x=(r0()*2-1)*(1.9+(3-z)*.36);if(!gap(x,z)&&Math.abs(x)>.8)return[x,z];}return[0,-60];},{s:1.05,sd:67,cs:['#a89a6c','#8e8458','#b8aa7c']}));g.add(G);return G;}
"""
R("/* 高い森の木（幹・根・枝・葉のかさ。夜の森用） */",H+"/* 高い森の木（幹・根・枝・葉のかさ。夜の森用） */")
def A(name,code):
  """場面の flatGround の行のおわりに足す"""
  global s
  i=s.index("function "+name+"(");j=s.index("\n",i);s=s[:j]+code+s[j:]
def A0(name,mark,code):
  """場面の中の目印の直前に足す"""
  global s
  i=s.index("function "+name+"(");k=s.index(mark,i);s=s[:k]+code+s[k:]
A0("scTitle","flatGround(g,'#758d56');g.add(ground('#758d56',90,.18,40));","kusaji(g,'#758d56',{sd:301,z0:6.2,z1:-12,n:290,np:110,ni:40,y:.02});")
A0("scCrecy","kusa(g,40);","kusaji(g,'#859f61',{sd:303,z1:-11,n:220,y:.02});")
# 砂浜
A("scHama","""g.add(baked('sunaji',()=>{const q=new THREE.Group(),r=RN(71),C=HX8();for(let i=0;i<80;i++){const z=3.3-r()*6.2,m=mesh(C,M(iroM('#d8c694',(r()-.5)*.05)),(r()*2-1)*(2+(3.3-z)*.36),.003+i*.00006,z);m.scale.set(.8+r()*1.8,1,.16+r()*.22);m.rotation.y=(r()-.5)*.3;q.add(m);}/* ぬれた砂と、うちよせた海草 */for(let i=0;i<46;i++){const m=mesh(C,M(iroM('#b8a47c',(r()-.5)*.04)),-5+i*.22,.009+i*.00004,-3.05+(r()-.5)*.16);m.scale.set(.6,1,.5+r()*.2);q.add(m);}for(let i=0;i<34;i++)bx(q,.1+r()*.16,.015,.03,['#4a5a3a','#5e6a42','#6a5a3a'][i%3],(r()*2-1)*4,.014,-2.55+(r()-.5)*.22,0,r()*3,0);/* 貝がらと小石 */for(let i=0;i<60;i++){const z=3-r()*5.6;sp(q,.018+r()*.024,['#f6efe2','#e8b8a4','#a89c88','#d8d0c0'][i%4],(r()*2-1)*(1.9+(3-z)*.34),.012,z,1.3,.55,1);}/* 足あと */for(const [x0,z0,dx,dz] of [[-1.5,2.7,.07,-.27],[1.5,2.9,-.06,-.28],[.2,-.2,.05,-.25]])for(let i=0;i<9;i++){const m=mesh(C,M('#bfac7a'),x0+dx*i+(i%2?.07:-.07),.0125,z0+dz*i);m.scale.set(.085,1,.16);m.rotation.y=Math.atan2(dx,dz);q.add(m);}return q;},null,false));g.add(kusaT(60,(r,i)=>[(i%2?1:-1)*(1.8+r()*1.9),3-r()*4.6],{s:1.9,sd:73,cs:['#a8a868','#b8b478','#98985c']}));""")
A("scHarf","kusaji(g,'#899669',{sd:307,z1:-5.2,y:.02,tc:'#8a7c58'});")
mich=lambda z,w,col,sd,y=.02,ku="":f"tutimiti(g,0,7,-7,{w},'{col}',{{sd:{sd},yoko:1,cx:0,cz:{z},y:{y}{ku}}});"
A("scAme","kusaji(g,'#6f7b50',{sd:311,z1:-1.3,n:150,hana:0,cs:['#5f7048','#6e7c50','#566642'],gap:(x,z)=>z<1.45&&z>-.35});"+mich('.55',1.7,'#7a6a4c',312,.016,",cs:['#5f7048','#6e7c50']"))
A("scYoru","kusaji(g,'#434a34',{sd:313,z1:-6,n:170,hana:0,tc:'#4e4634',cs:['#46553a','#526244','#3c4a32'],gap:(x,z)=>Math.hypot(x,z+1.6)<1.1});")
# どろの畑：土のかたまり、刈りかぶ、水たまり
A("scNo","""g.add(baked('dorohata',()=>{const q=new THREE.Group(),r=RN(79);for(let i=0;i<240;i++){const z=3.2-Math.pow(r(),1.3)*13,x=(r()*2-1)*(1.9+(3.2-z)*.36),m=mesh(RK(),M(['#7a6a48','#8e7e58','#6e5f40','#988862'][i%4]),x,.02,z);m.scale.set(.09+r()*.15,.07+r()*.09,.09+r()*.13);m.rotation.y=r()*6;q.add(m);}for(let i=0;i<60;i++){const m=mesh(HX8(),M('#5e5038'),(r()-.5)*4.4,.028,2.8-r()*6);m.scale.set(.085,1,.15);m.rotation.y=(r()-.5)*.8;q.add(m);}return q;},null,false));g.add(kusaT(170,(r,i)=>{const z=3.1-r()*11;return[Math.round(((r()*2-1)*(1.9+(3.1-z)*.34))/.26)*.26+(r()-.5)*.05,z];},{s:.95,sd:83,cs:['#c0aa68','#ac965a','#d0ba7a']}));for(const [x,z,a,b] of [[-1.35,1.75,.42,.13],[1.3,.5,.36,.11],[-.2,-1.1,.5,.13],[1.7,-2.2,.6,.16],[-1.9,-2.6,.6,.16]]){const m=mesh(geo('c24',()=>new THREE.CircleGeometry(1,24).rotateX(-Math.PI/2)),new THREE.MeshLambertMaterial({color:'#8d98a0',emissive:'#20262c'}),x,.031,z,false);m.scale.set(a,1,b);g.add(m);}""")
R("for(let i=0;i<90;i++)g.add(mesh(box(rr(.2,.4),.012,rr(.16,.3)),M(i%2?'#7a7468':'#98917f'),rr(-1.8,1.8),.005,rr(-16,3),false));","for(let i=0;i<360;i++)rnd();isimiti(g,2.3,3.6,-16,['#8f8878','#9a9280','#827b6c','#a29a88'],{sd:89,mizo:'#4e493f'});")
R("for(let i=0;i<90;i++)H.add(mesh(box(rr(.25,.5),.012,rr(.2,.36)),M(i%2?'#90866f':'#b0a68e'),rr(-4,4),.005,rr(-9,3),false));","for(let i=0;i<360;i++)rnd();isimiti(H,4.4,3.6,-10,['#a59b85','#b0a68e','#958b75','#a89e8a'],{sd:97,k:1.25});")
A("scKi","kusaji(g,'#8cad63',{sd:317,z1:-9,n:230,y:.03,gap:(x,z)=>Math.hypot((x+1.35)/.85,(z+.9)/.6)<1});")
R("const w=water(1.3,.8,'#6ab0d0');w.position.set(-1.35,.03,-.9);g.add(w);","const w=mesh(geo('c24',()=>new THREE.CircleGeometry(1,24).rotateX(-Math.PI/2)),M('#6ab0d0',{shininess:90}),-1.35,.05,-.9,false);w.scale.set(.68,1,.44);g.add(w);")
A("scNiwa","kusaji(g,'#89a961',{sd:331,z1:-7,n:200,y:.02,gap:(x,z)=>x>-1.15&&x<1.85&&z<-.2&&z>-2.75});g.add(baked('hatatuti',()=>{const q=new THREE.Group(),r=RN(103);for(let k=0;k<4;k++)for(let i=0;i<30;i++){const m=mesh(RK(),M(['#6a4e34','#7a5c40','#5c422c'][i%3]),-.95+r()*2.6,.055,-.5-k*.62+(r()-.5)*.3);m.scale.set(.14+r()*.16,.12+r()*.1,.14+r()*.14);m.rotation.y=r()*6;q.add(m);}for(let i=0;i<60;i++){const m=mesh(HX8(),M(iroM('#9a8a60',(r()-.5)*.05)),-1.05+r()*2.8,.026+i*.00004,-.3-r()*2.4);m.scale.set(.4+r()*.5,1,.16+r()*.14);q.add(m);}return q;},null,false));")
A("scMichi","kusaji(g,'#86a060',{sd:337,z1:-2.2,n:170,gap:(x,z)=>z<1.45&&z>-.55});"+mich('.45',1.9,'#b8a478',338)+"g.add(asi(40,(r,i)=>[(r()*2-1)*5,(i%3?-2.25:-4.15)-r()*.15],341));")
A("scVau","const YK=yukiji(g,{gap:(x,z)=>Math.abs(x)<1.0,z1:-6,asi:[[-1.35,3.0,.02,-.3],[1.4,2.6,.03,-.29]]});const HK=new THREE.Group();g.add(HK);kusaji(HK,'#8b9e70',{sd:347,z1:-6.5,n:190,gap:(x,z)=>Math.abs(x)<.95});tutimiti(g,0,3.8,-6.8,1.6,'#a89a7c',{sd:348,y:.028,kusa:0});")
i=s.index("function scVau");k=s.index("vis(sn,!h);",i);s=s[:k]+"vis(sn,!h);vis(YK,!h);vis(HK,h);"+s[k+len("vis(sn,!h);"):]
A("scTabi","kusaji(g,'#3c4a3c',{sd:349,z1:-1.8,n:170,hana:0,tc:'#4a4a3c',cs:['#42583f','#4c6348','#384c38'],gap:(x,z)=>z<1.05&&z>-.65});"+mich('.2',1.6,'#57584a',350,.02,",cs:['#42583f','#4c6348']")+"g.add(asi(30,(r,i)=>[(r()*2-1)*5,-1.85-r()*.12],351));")
i=s.index("function scShino");j=s.index("kusa(MA.k,60);",i);s=s[:j]+"kusaji(MA.k,'#8ba369',{sd:353,z1:-6.1,n:190});kusaji(MA.m,'#8ba369',{sd:354,z1:-7,n:150,gap:(x,z)=>Math.abs(x)<1});tutimiti(MA.m,0,3.8,-10.5,1.7,'#b0a184',{sd:355,y:.026});"+s[j:]
A("scNisin","kusaji(g,'#a8a07c',{sd:359,z1:-7,n:190,hana:0,tc:'#94865e',cs:['#a89c64','#98905a','#b8aa74']});")
A("scKawa","kusaji(g,'#8ca769',{sd:361,z1:-3.8,n:180,gap:(x,z)=>z<.75&&z>-1.15});"+mich('-.2',1.7,'#b8a884',362,.024)+"g.add(asi(40,(r,i)=>[(i%2?1:-1)*(1.3+r()*4),-3.85-r()*.2],363));")
A("scSanru","kusaji(g,'#8aa06a',{sd:367,z1:-5.2,n:180,gap:(x,z)=>Math.abs(x)<1});tutimiti(g,0,3.8,-6.2,1.7,'#b4a27c',{sd:368});")
A("scNiti","kusaji(g,'#8ea76d',{sd:373,z1:-9,n:230});")
A("scJar","kusaji(g,'#8fa46a',{sd:379,z1:-7.2,n:220});")
A("scPata","kusaji(g,'#97a666',{sd:383,z1:-9,n:230,cs:['#8c9c58','#a0a866','#7e8e4e','#b0b070']});")
A("scTro","kusaji(g,'#95a667',{sd:389,z1:-6.7,n:210});")
A("scParim","kusaji(g,'#93a369',{sd:397,z1:-7,n:200,gap:(x,z)=>z<-3.4});")
R("for(let i=0;i<40;i++)O.add(mesh(box(rr(.2,.4),.012,rr(.2,.4)),M('#b8a478'),rr(-1.6,1.6),.006,rr(-16,3),false));","for(let i=0;i<160;i++)rnd();tutimiti(O,0,3.8,-16,1.9,'#b8a478',{sd:401,y:.012,np:330});kusaji(O,'#93a369',{sd:402,z0:-3.4,z1:-13,n:90,np:30,ni:0,nr:0,gap:(x,z)=>Math.abs(x)<1.1});")
i=s.index("function scParim");k=s.index("const w=water(110,17,'#5a90b0');w.position.set(0,.04,-11);S.add(w);",i);s=s[:k]+"S.add(asi(44,(r,i)=>[(i%2?1:-1)*(1.0+r()*3.6),-2.6-r()*.25],403));"+s[k:]
A("scFuyu","const YK=yukiji(g,{z1:-4.8}),HK=new THREE.Group();g.add(HK);kusaji(HK,'#8a9462',{sd:409,z1:-4.9,n:200,cs:['#8a9058','#9c9a60','#7c824c'],hana:['#d8a04a','#c8803a','#e0c070']});")
i=s.index("function scFuyu");k=s.index("vis(SP,w);",i);s=s[:k]+"vis(SP,w);vis(YK,w);vis(HK,!w);"+s[k+len("vis(SP,w);"):]
R("flatGround(B,'#8a9d6f');","flatGround(B,'#8a9d6f');kusaji(B,'#8a9d6f',{sd:419,z1:-8,n:170});")
A("scKasu","kusaji(g,'#9ea666',{sd:421,z1:-10,n:230,cs:['#98a05a','#a8ac64','#88924e','#b8b470']});")
open(p,'w').write(s)
