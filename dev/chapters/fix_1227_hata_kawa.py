import re,colorsys
p='src.html'
s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90])
  s=s.replace(a,b)
# ---- 1. 旗を、風になびく布にする
R("function hata(c,mt){return baked('hata_'+c,()=>hataG(c),mt);}",r'''/* 旗の布：もようは絵にして、布の面を風でなびかせる（根もとは動かず、先ほど大きくゆれる） */
const yuri2=(x,X,Y,q,c='#e8b83a')=>{x.save();x.translate(X,Y);x.scale(q,q);x.fillStyle=c;x.beginPath();x.moveTo(0,-1);x.bezierCurveTo(.42,-.5,.3,-.05,.1,.22);x.lineTo(-.1,.22);x.bezierCurveTo(-.3,-.05,-.42,-.5,0,-1);x.fill();for(const e of [-1,1]){x.beginPath();x.moveTo(e*.14,.22);x.bezierCurveTo(e*.2,-.35,e*.72,-.62,e*.8,-.16);x.bezierCurveTo(e*.84,.1,e*.6,.12,e*.56,-.08);x.bezierCurveTo(e*.42,-.14,e*.36,.06,e*.32,.22);x.fill();x.beginPath();x.moveTo(e*.1,.36);x.quadraticCurveTo(e*.2,.62,e*.46,.6);x.quadraticCurveTo(e*.3,.8,0,.56);x.lineTo(0,.36);x.fill();}x.fillRect(-.42,.22,.84,.13);x.beginPath();x.moveTo(-.1,.35);x.lineTo(.1,.35);x.lineTo(0,.95);x.fill();x.restore();};
const HATX={};function hataTex(k){if(HATX[k])return HATX[k];const jd=k==='jd',W=jd?512:320,H=256,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
 if(jd){/* 本人の言葉：白い布に、ゆりの花をちらし、世界を持つ神と2人の天使、名前「JHESUS MARIA」、絹のふさ */
  const sh=m=>{x.beginPath();x.moveTo(m,m);x.lineTo(300,m+8);x.quadraticCurveTo(420,m+30,W-m,m+62);x.quadraticCurveTo(W-70,104,392,128);x.quadraticCurveTo(W-70,152,W-m,H-m-62);x.quadraticCurveTo(420,H-m-30,300,H-m-8);x.lineTo(m,H-m);x.closePath();};
  sh(1);x.fillStyle='#c9a24a';x.fill();sh(9);x.fillStyle='#f6f2e6';x.fill();
  for(const [X,Y,q] of [[232,58,17],[290,86,16],[232,198,17],[290,170,16],[250,128,18],[340,62,15],[340,196,15],[318,128,16],[392,82,14],[392,174,14],[440,82,11],[440,174,11],[30,40,13],[30,216,13]])yuri2(x,X,Y,q,'#d9a62e');
  /* 神 */x.fillStyle='#e8b83a';x.beginPath();x.arc(118,78,25,0,7);x.fill();x.fillStyle='#e8c49c';x.beginPath();x.arc(118,80,14,0,7);x.fill();x.fillStyle='#6a4428';x.beginPath();x.arc(118,75,15,Math.PI,0);x.fill();x.fillStyle='#b8322c';x.beginPath();x.moveTo(118,92);x.quadraticCurveTo(150,104,154,190);x.lineTo(82,190);x.quadraticCurveTo(86,104,118,92);x.fill();x.fillStyle='#2f55a8';x.beginPath();x.moveTo(88,130);x.quadraticCurveTo(120,150,150,128);x.lineTo(156,190);x.lineTo(80,190);x.fill();x.fillStyle='#4f8ac8';x.beginPath();x.arc(140,128,13,0,7);x.fill();x.strokeStyle='#e8b83a';x.lineWidth=3;x.stroke();x.beginPath();x.moveTo(140,115);x.lineTo(140,102);x.moveTo(134,108);x.lineTo(146,108);x.stroke();
  /* 天使 */for(const [X,e,cc] of [[54,1,'#d88a9a'],[182,-1,'#8ab0d8']]){x.fillStyle='#fffdf4';x.strokeStyle='#c8b888';x.lineWidth=2;x.beginPath();x.moveTo(X-e*4,122);x.quadraticCurveTo(X-e*34,96,X-e*26,160);x.quadraticCurveTo(X-e*14,150,X-e*4,140);x.fill();x.stroke();x.fillStyle=cc;x.beginPath();x.moveTo(X,114);x.quadraticCurveTo(X+e*16,140,X+e*18,190);x.lineTo(X-e*18,190);x.quadraticCurveTo(X-e*12,140,X,114);x.fill();x.fillStyle='#e8c49c';x.beginPath();x.arc(X+e*2,106,10,0,7);x.fill();x.strokeStyle='#e8b83a';x.lineWidth=3;x.beginPath();x.arc(X+e*2,104,15,0,7);x.stroke();}
  x.fillStyle='#8a2c24';x.font='bold 24px serif';x.textAlign='center';x.fillText('JHESUS  MARIA',118,226);
 }else{const f=(q,a,b,w,h)=>{x.fillStyle=q;x.fillRect(a,b,w,h);},fr=(a,b,w,h,q)=>{f('#234a94',a,b,w,h);for(const [u,v] of [[.28,.3],[.72,.3],[.5,.72]])yuri2(x,a+w*u,b+h*v,q);},en=(a,b,w,h)=>{f('#b02a22',a,b,w,h);for(let i=0;i<3;i++){const Y=b+h*(.24+i*.27),X=a+w*.5;x.fillStyle='#e8b83a';x.beginPath();x.ellipse(X,Y,w*.24,h*.055,0,0,7);x.fill();x.beginPath();x.arc(X-w*.27,Y-h*.045,h*.066,0,7);x.fill();for(const l of [-.2,-.06,.1,.2])x.fillRect(X+w*l,Y,w*.045,h*.12);x.strokeStyle='#e8b83a';x.lineWidth=4;x.beginPath();x.moveTo(X+w*.22,Y);x.quadraticCurveTo(X+w*.4,Y-h*.02,X+w*.3,Y-h*.13);x.stroke();}};
  if(k==='fr')fr(0,0,W,H,52);else if(k==='or'){fr(0,0,W,H,48);f('#f4f0e6',0,20,W,18);for(const X of [.2,.5,.8])f('#f4f0e6',W*X-9,38,18,26);}
  else if(k==='en'){fr(0,0,W/2,H/2,24);en(W/2,0,W/2,H/2);en(0,H/2,W/2,H/2);fr(W/2,H/2,W/2,H/2,24);}
  else if(k==='sg'){f('#f4f0e6',0,0,W,H);f('#c02c24',W/2-24,0,48,H);f('#c02c24',0,H/2-24,W,48);}
  else if(k==='bu'){f('#f4f0e6',0,0,W,H);x.strokeStyle='#c02c24';x.lineWidth=30;x.beginPath();x.moveTo(0,0);x.lineTo(W,H);x.moveTo(W,0);x.lineTo(0,H);x.stroke();}
  else f(k,0,0,W,H);
  x.strokeStyle='#00000030';x.lineWidth=8;x.strokeRect(0,0,W,H);}
 const t=new THREE.CanvasTexture(c);t.anisotropy=4;return HATX[k]=t;}
const NUNX={};function nunoM(k){if(NUNX[k])return NUNX[k];const m=dayP(new THREE.MeshPhongMaterial({map:hataTex(k),alphaTest:.5,side:THREE.DoubleSide,shininess:3})),f0=m.onBeforeCompile;m.onBeforeCompile=q=>{f0(q);q.vertexShader='uniform float uT;varying float vFd;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n float fq=clamp(position.x/.6,0.,1.),fp=position.x*13.-uT*3.6+position.y*3.;transformed.z+=sin(fp)*.034*sqrt(fq)+sin(fp*.47+1.)*.02*fq;transformed.y+=-.05*fq*fq+cos(fp*.6)*.008*fq;vFd=cos(fp)*sqrt(fq);');q.fragmentShader='varying float vFd;\n'+q.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n diffuseColor.rgb*=.95+.2*vFd;');};return NUNX[k]=m;}
function hata(c,mt,kaze=1){if(mt)return baked('hata_'+c,()=>hataG(c),mt);const g=new THREE.Group(),jd=c==='jd',w=jd?.66:.44,h=.34;g.add(baked('hatap',()=>{const q=new THREE.Group();cy(q,.011,.013,1.25,'#5a3a22',0,.625,0,0,0,0,5);q.add(mesh(cone(.022,.06,5),M('#d9b04a'),0,1.28,0));return q;}));
 const n=mesh(geo('nuno'+w,()=>{const q=new THREE.PlaneGeometry(w,h,18,3);q.translate(w/2+.008,1.05,0);return q;}),nunoM(c));n.scale.z=kaze;g.add(n);return g;}''')
# 馬で進むときは、旗は風を受けてうしろへ流れる
R("const f=hata(o.flag,o.mt);f.position.set(.15,.42,-.06);f.scale.setScalar(.9);h.add(f);","const f=hata(o.flag,o.mt,1.35);f.position.set(.15,.42,-.06);f.scale.setScalar(.9);f.rotation.y=o.fy??-.95;h.add(f);")
# たおれた旗は、布も地面にねかせる
R("const NUNX={};","const neruH=f=>{const n=f.children[1];if(n){n.rotation.y=1.5;n.scale.z=.3;n.position.y=.0;}};\nconst NUNX={};")
import re as _r
for a in ["f.rotation.z=1.35;","f.rotation.z=a;","h.rotation.z=1.38;","f.rotation.z=rz;","h.rotation.z=1.42;","f.rotation.z=1.42;"]:
  c=s.count(a);assert c>=1,a
  v=a[0];s=s.replace(a,a+"neruH(%s);"%v)
  print(a,c)
# ---- 2. 裁判の問い
R("k:'つづけて「髪は、あったのか」と聞かれると、「どうして、切られなくちゃいけないんですか」。ほがらかなジャンヌが、そこにいた。'","k:'つづけて「髪は、はえていたのか」と聞かれると、「どうして、髪を切られていると思うのですか？」と聞き返した。あるのが当たり前でしょう、ということだ。どちらの答えも、裁判の記録にのこっている。'")
# ---- 3. 川の夕ぐれ
i=s.index(" /* 川の夕ぐれ */");j=s.index(" const P=PH(g,['base','syo','hiro','yu','dun','tal','kinen']);")
s=s[:i]+r''' /* 川の夕ぐれ：対岸の町はかげ絵、太陽は町のむこう。やがて日がしずみ、星が出る（火や煙は出さない） */
 const YU={k:0};{const TM=dayP(new THREE.MeshPhongMaterial({vertexColors:true,flatShading:true,shininess:2,color:'#8d7488',side:THREE.DoubleSide})),kage=o=>{o.traverse(m=>{if(m.isMesh&&m.material===VCM){m.material=TM;m.castShadow=false;}});return o;};
 const sN=sky('#0f1636','#5a4a72','#1c1c30');sN.material.transparent=true;sN.material.opacity=0;sN.scale.setScalar(.985);sN.renderOrder=-3;YU.sN=sN;Y.add(sN);YU.st=stars(260);YU.st.material.opacity=0;YU.st.scale.setScalar(.95);Y.add(YU.st);
 {const l=new THREE.DirectionalLight('#ffb27a',1.05);l.position.set(4.6,4.4,-13);l.castShadow=true;const c=l.shadow.camera;c.left=-8;c.right=8;c.top=8;c.bottom=-8;c.near=1;c.far=40;l.shadow.mapSize.set(1024,1024);l.shadow.bias=-.0008;Y.add(l,l.target);YU.l=l;}
 /* 太陽と、にじむ光、横にのびる雲 */const kumo=(x,y,z,w,h,c,o,ad)=>{const m=mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:softTex('maru'),color:c,transparent:true,opacity:o,depthWrite:false,fog:false,blending:ad?THREE.AdditiveBlending:THREE.NormalBlending}),x,y,z,false);m.renderOrder=-2;m.userData.o=o;Y.add(m);return m;};
 YU.g=[kumo(5.5,6,-92,95,46,'#ff9a5a',.62,1),kumo(5.5,5,-91,30,22,'#ffd49a',.75,1)];YU.sun=mesh(sph(3.1,24,16),new THREE.MeshBasicMaterial({color:'#fff4d4',fog:false,transparent:true,depthWrite:false}),5.5,5.4,-89,false);YU.sun.renderOrder=-1;Y.add(YU.sun);
 YU.c=[[-16,17,-88,44,3.4,'#ffb48c',.7],[6,21,-88,52,3.0,'#f29a8c',.62],[18,13,-88,34,2.4,'#ffc69a',.75],[-10,11,-88,30,1.9,'#ffcaa0',.7],[-4,27,-88,60,4.4,'#b87a92',.55],[14,31,-88,44,3.6,'#9a6e94',.5]].map(a=>kumo(...a));
 /* 遠くの丘と、対岸の町 */okaRow(Y,6,-66,-60,-40,40,'#6a5870');Y.add(mesh(box(140,.7,12),M('#4e4650'),0,.05,-35,false));
 Y.add(kage(place(daiseido(),-3.3,.35,-41,.12,.62)));Y.add(kage(place(kyokai(),6.9,.35,-40,-.1,2.0)),kage(place(kyokai(),-11,.35,-41,.1,1.9)));
 let sd=57;const r=()=>(sd=(sd*16807)%2147483647)/2147483647,WI=[];for(let q=0;q<2;q++)for(let i=0;i<15;i++){const x=-13.5+i*1.86+(r()-.5)*.7,z=-32.4-q*2.6-r()*.5,k=1.15+r()*.5+q*.2;Y.add(kage(place(mati(Math.floor(r()*4)),x,.38+q*.15,z,(r()-.5)*.5,k)));if(r()<.62)WI.push([x+(r()<.5?-.29:.29)*k,.38+q*.15+.78*k,z+.56*k]);}
 for(let i=0;i<17;i++)Y.add(kage(place(jouheki(2.1,.62,'#a89c94'),-16.8+i*2.1,.36,-30.7)));for(const x of [-9.4,-1.0,4.7,11.5])Y.add(kage(place(maruto(1.35,.42,'#5c5068'),x,.36,-30.6)));
 {const q=new THREE.Group();for(const [x,y,z] of WI)q.add(mesh(box(.13,.17,.02),new THREE.MeshBasicMaterial({color:'#ffd486',fog:false,transparent:true}),x,y,z,false));YU.wi=q.children.map(m=>m.material);Y.add(q);}
 /* 川：空の色をうつし、太陽の下に光の道 */const WM=new THREE.ShaderMaterial({uniforms:{uT:UT,uK:{value:0}},vertexShader:'varying vec3 p;void main(){p=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}',fragmentShader:`uniform float uT,uK;varying vec3 p;
  void main(){float d=clamp((-p.z-3.5)/26.,0.,1.);float s1=sin(p.z*5.2+sin(p.x*.7+uT*.35)*1.6+uT*.9),s2=sin(p.z*11.-p.x*1.3+uT*1.5),s3=sin(p.x*3.1+p.z*2.3-uT*.8);
  vec3 a=vec3(.20,.18,.32),b=vec3(.62,.38,.42),c=vec3(.95,.64,.46);vec3 k=d<.55?mix(a,b,d/.55):mix(b,c,(d-.55)/.45);k+=vec3(.07,.05,.06)*(s1*.6+s2*.4)*(1.1-d*.6);
  /* 対岸のかげ */float t=smoothstep(.70+.05*sin(p.x*1.7)+.03*sin(p.x*4.3)-.13*exp(-pow((p.x+2.7)/1.7,2.)),.93,d+.012*s1);k=mix(k,vec3(.27,.20,.29),t*.82);
  /* 光の道 */float cx=.35+d*1.55,w=.42+(1.-d)*.3+.25*s3*(1.-d);float g=exp(-pow((p.x-cx)/w,2.));float gl=smoothstep(-.25,.9,s1*.55+s2*.55+.25*s3);k+=vec3(1.,.72,.42)*g*(.22+.78*gl)*(1.-uK*.92);
  k=mix(k,vec3(.10,.11,.24)+vec3(.05,.05,.08)*(s1*.5+s2*.3)+d*vec3(.14,.10,.14),uK*.86);gl_FragColor=vec4(k,1.);}`});YU.w=WM;{const w=new THREE.Mesh(new THREE.PlaneGeometry(150,28).rotateX(-Math.PI/2),WM);w.position.set(0,.03,-16.6);Y.add(w);}
 /* 川もや */YU.m=[[-6,1.2,-29.5,34,1.7,.34],[9,1.0,-28.5,30,1.4,.3]].map(([x,y,z,w,h,o])=>{const m=mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:softTex('maru'),color:'#f0b8a0',transparent:true,opacity:o,depthWrite:false,fog:false}),x,y,z,false);m.userData.o=o;Y.add(m);return m;});
 /* つながれた小舟 */{const b=new THREE.Group(),h=mesh(new THREE.SphereGeometry(1,12,6,0,Math.PI*2,Math.PI/2,Math.PI/2),M('#4a3428',{side:THREE.DoubleSide}));h.scale.set(.95,.26,.3);h.position.y=.24;b.add(h);bx(b,.1,.03,.5,'#6a4c36',-.25,.22,0);bx(b,.1,.03,.5,'#6a4c36',.3,.22,0);bx(b,1.3,.025,.05,'#7a5a40',.1,.29,.1,0,.2,.05);place(b,-1.05,.0,-6.2,.35,1.15);YU.b=b;Y.add(b);}
 /* こちらの岸 */flatGround(Y,'#59604a',0).visible=false;{const sh=new THREE.Shape();sh.moveTo(-14,-9);sh.lineTo(-14,4.6);sh.bezierCurveTo(-6,5.0,-3.4,4.4,-1.4,3.5);sh.bezierCurveTo(.4,2.8,2.4,3.0,4.0,3.7);sh.bezierCurveTo(6,4.4,9,4.6,14,4.4);sh.lineTo(14,-9);const q=mesh(new THREE.ExtrudeGeometry(sh,{depth:.16,bevelEnabled:true,bevelSize:.12,bevelThickness:.08,bevelSegments:2}).rotateX(-Math.PI/2),M('#5a6248'),0,-.24,0,false);Y.add(q);Y.add(mesh(sph(1,16,8),M('#5e6749'),.42,-.2,-1.25,false));Y.children[Y.children.length-1].scale.set(1.5,.36,.95);}
 Y.add(baked('kisi',()=>{const q=new THREE.Group();let sd=91;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let i=0;i<430;i++){const x=(r()*2-1)*4.6,z=2.4-r()*5.4,h=.07+r()*.13,m=mesh(cone(.016,1,3),M(['#6a7450','#59654a','#7c7e54','#4e5a42'][i%4]),x,h/2-.01,z);m.scale.set(1,h,1);m.rotation.z=(r()-.5)*.5;q.add(m);}
  /* あし */for(const [cx,cz,n] of [[-2.0,-3.9,26],[1.95,-3.3,22],[3.2,-3.8,20],[-3.4,-4.3,18],[-.75,-3.5,9]])for(let i=0;i<n;i++){const x=cx+(r()-.5)*.95,z=cz+(r()-.5)*.35,h=.45+r()*.55,m=mesh(cone(.013,1,3),M(['#5e6440','#747048','#4c5538'][i%3]),x,h/2-.05,z);m.scale.y=h;m.rotation.z=(r()-.5)*.24;q.add(m);if(i%3===0)cy(q,.017,.017,.11,'#6a4630',x-m.rotation.z*h*.5,h-.06,z,0,0,0,5);}
  /* 白い花と、むらさきの花 */for(let i=0;i<120;i++){const near=i<62,a=r()*6.28,d=near?.12+r()*.95:0,x=near?.42+Math.cos(a)*d*1.2:(r()*2-1)*4,z=near?-1.05+Math.sin(a)*d*.62:2-r()*4.8,h=(near?.12:.07)+r()*.1,y=near?Math.max(0,.15-d*.13):0;cy(q,.004,.004,h,'#5a6a48',x,y+h/2,z,0,0,0,3);for(let k=0;k<4;k++)sp(q,.016,i%5===3?'#b8a0d8':i%7===2?'#f2dca0':'#fffaf0',x+Math.cos(k*1.57)*.018,y+h,z+Math.sin(k*1.57)*.018);}return q;},null,false));
 /* 木の十字と、花の輪 */{const c=new THREE.Group();bx(c,.075,1.18,.065,'#7a583c',0,.5,0);bx(c,.62,.075,.06,'#80603f',0,.8,.004);bx(c,.1,.1,.075,'#6a4a32',0,.8,0);for(const e of [-1,1])bx(c,.018,.085,.072,'#5a3e2a',e*.29,.8,.004);for(let i=0;i<20;i++){const a=i/20*6.283;sp(c,.027+(i%3)*.005,['#fffaf0','#6f8458','#f6e6c0','#fffaf0','#7a8e60'][i%5],Math.cos(a)*.165,.8+Math.sin(a)*.165,.05);}for(let i=0;i<7;i++)c.add(place(rock(.5,'#8a8078'),Math.cos(i*.9)*.17,-.03,Math.sin(i*.9)*.12));place(c,.42,.15,-1.15,-.16,1.12);Y.add(c);}
 /* やなぎ */Y.add(place(baked('yanagi',()=>{const q=new THREE.Group();let sd=23;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;cy(q,.085,.15,1.2,'#4a3a30',0,.6,0,0,0,-.08,8);for(const [x,z,rz] of [[.26,.05,-.8],[-.24,0,.75],[.05,.22,-.2]])cy(q,.035,.07,.7,'#4a3a30',x,1.4,z,z,0,rz,6);for(let i=0;i<9;i++){const a=i*2.4,m=mesh(new THREE.IcosahedronGeometry(1,0),M(['#5c6a44','#50603e'][i%2]),Math.cos(a)*.46,1.78+(i%3)*.12,Math.sin(a)*.36);m.scale.set(.36,.2,.32);q.add(m);}for(let i=0;i<300;i++){const a=r()*6.283,d=.4+r()*.6,h=.45+r()*.8,m=mesh(cone(.0065,1,3),M(['#687848','#566640','#76844e'][i%3]),Math.cos(a)*d,1.86-h/2-d*.12,Math.sin(a)*d*.8);m.rotation.set(Math.PI,0,Math.cos(a)*.1);m.scale.y=h;q.add(m);}return q;}),-2.5,0,-3.1,.4,1.75));
 /* 風にのる白い花びらと、ねぐらへ帰る鳥 */YU.p=[];for(let i=0;i<15;i++){const m=mesh(new THREE.PlaneGeometry(.045,.03),new THREE.MeshBasicMaterial({color:'#fff6ea',side:THREE.DoubleSide,transparent:true,opacity:.9}),0,0,0,false);Y.add(m);YU.p.push(m);}
 YU.t=[];for(let i=0;i<7;i++){const b=new THREE.Group();for(const e of [-1,1]){const w=mesh(new THREE.PlaneGeometry(.5,.12),new THREE.MeshBasicMaterial({color:'#4a3a50',side:THREE.DoubleSide,fog:false}),e*.24,0,0,false);w.rotation.x=-.9;const h=new THREE.Group();h.add(w);h.userData.e=e;b.add(h);}Y.add(b);YU.t.push(b);}}
'''+s[j:]
R("yu:[0,.95,-2.0,.25,1.05,5.0]","yu:[.12,1.5,-2.0,-.12,.22,5.6]")
R("sun.intensity=h?.5:y?.45:.8;","sun.intensity=h?.5:y?0:.8;sun.castShadow=!y;if(y)YU.t0=-1;")
R("hemi.intensity=h?.66:y?.5:.62;const f=h?'#d4d0c8':y?'#d09a7c':'#e8e2d2';this.fog=[f,18,y?110:75];if(scene.fog&&cur===this){scene.fog.color.set(f);scene.fog.far=this.fog[2];}},update(){}});}",
"hemi.intensity=h?.66:y?.72:.62;hemi.color.set(y?'#c8b0cc':'#cfe0ff');hemi.groundColor.set(y?'#6a5650':'#66703c');const f=h?'#d4d0c8':y?'#cf9080':'#e8e2d2';this.fog=[f,y?26:18,y?120:75];if(scene.fog&&cur===this){scene.fog.color.set(f);scene.fog.near=this.fog[1];scene.fog.far=this.fog[2];}},update(t){if(!Y.visible)return;if(!(YU.t0>=0))YU.t0=t;const e=t-YU.t0,q=Math.max(0,Math.min(1,(e-5)/26)),k=q*q*(3-2*q);\n  YU.sN.material.opacity=k*.9;YU.st.material.opacity=Math.max(0,k-.35)*1.35;YU.w.uniforms.uK.value=k;YU.sun.position.y=5.4-k*9;YU.g.forEach(m=>{m.material.opacity=m.userData.o*(1-k*.86);});YU.c.forEach((m,i)=>{m.material.opacity=m.userData.o*(1-k*.75);m.position.x+=.002*(i%2?1:.6);});YU.m.forEach(m=>{m.material.opacity=m.userData.o*(1-k*.6);});YU.l.intensity=1.05*(1-k*.8);hemi.intensity=.72-.16*k;YU.wi.forEach((m,i)=>{m.opacity=Math.min(1,Math.max(.25,k*2.2-(i%7)*.12));});YU.b.position.y=Math.sin(t*.9)*.018;YU.b.rotation.z=Math.sin(t*.7)*.02;if(scene.fog&&cur===this)scene.fog.color.set('#cf9080').lerp(YU.fc||(YU.fc=new THREE.Color('#3a3458')),k);\n  YU.p.forEach((m,i)=>{const u=((t*.045+i*.137)%1),a=i*1.7;m.position.set(-2.6+u*5.6+Math.sin(t*.6+a)*.2,.35+((i*.37)%1)*1.5+Math.sin(u*5+a)*.25,-.6-((i*.61)%1)*3.2);m.rotation.set(t*.9+a,t*.6+a,a);});YU.t.forEach((b,i)=>{const u=((e*.022+.25)%1);b.position.set(-16+u*36+[0,-1.5,-1.4,-3,-2.9,-4.5,-4.4][i],9.6+[0,.7,-.6,1.3,-1.1,1.9,-1.7][i]*.7+u*2,-46);b.children.forEach(h=>{h.rotation.z=h.userData.e*(.25+.35*Math.sin(t*4.2+i*.8));});});}});}")
# ---- 4. 草と木の色：黄緑をおさえる（場面と戦いの盤）
SK={'#3f7a4a','#5a7a3a','#3f5a3a','#6ab04a','#4f9a3e'}
def f(m,tree):
  c=m.group(0);r,g,b=[int(c[k:k+2],16)/255 for k in(1,3,5)];h,l,q=colorsys.rgb_to_hls(r,g,b);H=h*360
  if c in SK or not(55<=H<=135 and q>.2 and .2<l<.8):return c
  if H<82:h+=5/360
  q*=.86 if l<.45 else .72;l*=.985
  return '#%02x%02x%02x'%tuple(round(v*255) for v in colorsys.hls_to_rgb(h,l,q))
L=s.split('\n');a=next(i for i,l in enumerate(L) if l.startswith('function zoki('));b=next(i for i,l in enumerate(L) if l.startswith('const SCN={map:'))
gs=next(i for i,l in enumerate(L) if l.startswith('function scGoge('));ge=next(i for i,l in enumerate(L) if i>gs and l.startswith('/* カスティヨン。'))
n=0
for i,l in enumerate(L):
  sc=a-1<=i<b and not(gs+3<=i<ge) and "'#8db45c'" not in l
  bt=l.startswith('const TOP=') or 'gcol:' in l or ',top:{' in l or "'#74a04c'" in l or "||'#7a8a56'" in l or "M('#5a8a34')" in l or 'hillAt(g,x,z,r*1.5' in l
  if (sc or bt) and '<svg' not in l:
    t=re.sub(r'#[0-9a-f]{6}\b',lambda m:f(m,0),l);n+=t!=l;L[i]=t
s='\n'.join(L);print('lines recoloured',n)
open(p,'w').write(s)
