import re
p='src.html'
s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:100])
  s=s.replace(a,b)
i=s.index("/* 土の道：ふみかためた土のむら");j=s.index("/* 石だたみ */\nfunction isimiti",i)
s=s[:i]+r"""/* 土の道：1枚のなめらかな帯。ふちと、とちゅうで終わる所は、まわりの地面の色へなだらかに変わる。
   gc=まわりの地面の色 W1=おくのはば owari=おくで消えていく長さ hf(x,z)=地面の高さ wr=わだちの間（半分） yoko=1 で左右にのびる道 */
function tutimiti(g,x0,z0,z1,W,col='#b0a078',o={}){const r=RN(o.sd||211),q=new THREE.Group(),L=z0-z1,dy=o.y||.014,hf=o.hf||(()=>0),wr=o.wr||.21,W1=o.W1||W,ow=o.owari||0,gc=new THREE.Color(o.gc),A=new THREE.Color(col),D=new THREE.Color(iroM(col,-.07));
 const cx=z=>x0+Math.sin(z*.55+(o.sd||0))*.035,sm=(a,b,v)=>{v=Math.min(1,Math.max(0,(v-a)/(b-a)));return v*v*(3-2*v);},hw=z=>(W+(W1-W)*sm(.45,.9,(z0-z)/L))/2*(ow?.55+.45*sm(0,ow*1.3,z-z1):1),ka=z=>ow?sm(0,ow,z-z1):1,H=(x,z)=>hf(x,z)+dy;
 const N=Math.ceil(L/.24),TS=[-1.36,-1.0,-.8,-.42,0,.42,.8,1.0,1.36],KS=[0,.5,1,1,1,1,1,.5,0],V=[],Q=[];for(let k=0;k<=N;k++){const z=z0-k*L/N,e=[Math.sin(z*1.9+1)*.05+(r()-.5)*.07,Math.sin(z*1.5+4)*.05+(r()-.5)*.07],v=[],c=[];TS.forEach((t,m)=>{const x=cx(z)+t*hw(z)+(m<3?e[0]:m>5?e[1]:0),d=z+(m>1&&m<7?(r()-.5)*.05:0);v.push([x,H(x,d),d]);c.push(gc.clone().lerp(A.clone().offsetHSL(0,0,(r()-.5)*.022),KS[m]*ka(z)));});V.push(v);Q.push(c);}
 const P=[],C=[],pu=(v,c)=>{P.push(...v);C.push(c.r,c.g,c.b);},four=(a,b,c,d,ca,cb,cc,cd)=>{pu(a,ca);pu(b,cb);pu(c,cc);pu(a,ca);pu(c,cc);pu(d,cd);};for(let k=0;k<N;k++)for(let m=0;m<TS.length-1;m++)four(V[k][m],V[k][m+1],V[k+1][m+1],V[k+1][m],Q[k][m],Q[k][m+1],Q[k+1][m+1],Q[k+1][m]);
 /* わだち：とぎれない2本の線 */for(const e of [-wr,wr]){let a=null;for(let k=0;k<=N;k++){const z=z0-k*L/N,x=cx(z)+e+(r()-.5)*.008,h=.026+r()*.007,c=gc.clone().lerp(D,ka(z)),b=[[x-h,H(x,z)+.0045,z],[x+h,H(x,z)+.0045,z],c];if(a&&ka(z)>.12)four(a[0],a[1],b[1],b[0],a[2],a[2],b[2],b[2]);a=b;}}
 const G=new THREE.Group(),bg=new THREE.BufferGeometry();bg.setAttribute('position',new THREE.Float32BufferAttribute(P,3));bg.setAttribute('color',new THREE.Float32BufferAttribute(C,3));bg.computeVertexNormals();const st=new THREE.Mesh(bg,VCM);st.receiveShadow=true;G.add(st);
 for(let i=0;i<L*4;i++){const z=z0-r()*L,x=cx(z)+(r()*2-1)*hw(z)*1.15;if(ka(z)<.5)continue;sp(q,.013+r()*.022,[iroM(col,.06),iroM(col,-.06),'#a8a090'][i%3],x,H(x,z),z,1.3,.6,1);}for(let i=0;i<L*3;i++){const z=z0-r()*L,x=cx(z)+(r()*2-1)*hw(z)*.72;if(ka(z)<.8)continue;const m=mesh(geo('hx',()=>new THREE.CircleGeometry(1,7).rotateX(-Math.PI/2)),M(iroM(col,(r()-.5)*.05)),x,H(x,z)+.0025,z);m.scale.set(.05+r()*.1,1,.05+r()*.1);q.add(m);}
 const b=new THREE.Mesh(bakeG(q),VCM);b.receiveShadow=true;G.add(b);if(o.kusa!==0)G.add(kusaT(o.kusa||Math.round(L*9),(r0,i)=>{const z=z0-r0()*L;return[cx(z)+(i%2?1:-1)*(hw(z)*1.12+r0()*.32),z];},{s:1.05,sd:(o.sd||211)+3,cs:o.cs}));
 if(o.yoko){G.rotation.y=Math.PI/2;G.position.set(o.cx||0,0,o.cz||0);}g.add(G);return G;}
"""+s[j:]
# 下にしいていた、まっすぐな板をなくす
for a in ["g.add(mesh(box(40,.02,1.7),M('#7a6a4c'),0,.004,.55,false));","g.add(mesh(box(40,.02,1.9),M('#b8a478'),0,.006,.45,false));","g.add(mesh(box(1.6,.02,16),M('#a89a7c'),0,.016,-3.5,false));","g.add(mesh(box(40,.02,1.6),M('#57584a'),0,.006,.2,false));","MA.m.add(mesh(box(1.7,.02,15),M('#b0a184'),0,.014,-3.5,false));","g.add(mesh(box(60,.02,1.7),M('#b8a884'),0,.012,-.2,false));","g.add(mesh(box(1.7,.02,14),M('#b4a27c'),0,.012,-3.5,false));"]: R(a,"")
R("{sd:312,yoko:1,cx:0,cz:.55,y:0.016,","{sd:312,yoko:1,cx:0,cz:.55,gc:'#6f7b50',")
R("{sd:338,yoko:1,cx:0,cz:.45,y:0.02}","{sd:338,yoko:1,cx:0,cz:.45,gc:'#86a060'}")
R("{sd:350,yoko:1,cx:0,cz:.2,y:0.02,","{sd:350,yoko:1,cx:0,cz:.2,gc:'#3c4a3c',")
R("{sd:362,yoko:1,cx:0,cz:-.2,y:0.024}","{sd:362,yoko:1,cx:0,cz:-.2,gc:'#8ca769'}")
# ヴォークルール：雪の日と春で、ふちの色を分ける。門にむかって道もせまく
R("tutimiti(g,0,3.8,-6.8,1.6,'#a89a7c',{sd:348,y:.028,kusa:0});","tutimiti(YK,0,4.4,-7.5,1.7,'#a89a7c',{sd:348,y:.024,kusa:0,gc:'#e6edf4',W1:.95});tutimiti(HK,0,4.4,-7.5,1.7,'#a89a7c',{sd:348,y:.024,kusa:60,gc:'#8b9e70',W1:.95});")
R("tutimiti(MA.m,0,3.8,-10.5,1.7,'#b0a184',{sd:355,y:.026});","tutimiti(MA.m,0,4.4,-8.6,1.7,'#b0a184',{sd:355,gc:'#8ba369',owari:1.2});")
# サン・ルー：道は丘をのぼって、とりでの入口へ
R("tutimiti(g,0,3.8,-6.2,1.7,'#b4a27c',{sd:368});","tutimiti(g,.1,4.4,-9.6,1.7,'#b4a27c',{sd:368,gc:'#86a066',W1:.95,owari:.8,hf:(x,z)=>{const d=36-x*x-(z+10.5)**2;return d>0?Math.max(0,.16*Math.sqrt(d)-.035):0;}});")
R("tutimiti(O,0,3.8,-16,1.9,'#b8a478',{sd:401,y:.012,np:330});","tutimiti(O,0,4.4,-36,1.9,'#b8a478',{sd:401,gc:'#93a369',W1:1.5,owari:14,kusa:170});")
# コンピエーニュ
R("T.add(miti('ko',0,3.6,-3.7,1.0,1.1,19));","tutimiti(T,0,4.4,-3.9,2.0,'#b0a078',{sd:19,gc:'#8aa066'});")
i=s.index(" /* 門の前の道：ふみかためた土とわだち */const miti=(k,");j=s.index("tutimiti(T,0,4.4,-3.9",i);s=s[:i]+" /* 門の前の道 */"+s[j:]
R("for(const e of [-.5,.5])for(let i=0;i<70;i++)bx(q,.1,.004,.37,'#8a7852',e+Math.sin(i*.5)*.04,.121,3.8-i*.36,0,(r()-.5)*.12,0);","for(const e of [-.22,.22])for(let i=0;i<140;i++)bx(q,.055,.004,.2,'#8f7e58',e+Math.sin(i*.12)*.03,.121,3.9-i*.18,0,0,0);")
open(p,'w').write(s)
s=open(p).read()
# パリへの道：草を道の上に生やさない（城の前と川の場面では、まん中にも生やす）
R("kusaji(g,'#93a369',{sd:397,z1:-7,n:200,gap:(x,z)=>z<-3.4});","kusaji(g,'#93a369',{sd:397,z1:-7,n:180,gap:(x,z)=>z<-3.4||Math.abs(x)<1.15});")
R("S.add(asi(44,","kusaji(S,'#93a369',{sd:404,z1:-2.4,n:46,np:18,ni:8,nr:0,gap:(x,z)=>Math.abs(x)>1.15});kusaji(T,'#93a369',{sd:405,z1:-3.4,n:50,np:18,ni:8,nr:0,gap:(x,z)=>Math.abs(x)>1.15});S.add(asi(44,")
open(p,'w').write(s)
s=open(p).read()
R("W1:.95});tutimiti(HK","W1:.95,wr:.165});tutimiti(HK")
R("gc:'#8b9e70',W1:.95}","gc:'#8b9e70',W1:.95,wr:.165}")
open(p,'w').write(s)
s=open(p).read()
R("tutimiti(YK,0,4.4","tutimiti(YK,.05,4.4")
R("tutimiti(HK,0,4.4","tutimiti(HK,.05,4.4")
open(p,'w').write(s)
