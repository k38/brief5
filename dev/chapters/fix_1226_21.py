F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
def cut(a,b,new):
    global S
    i=S.index(a);j=S.index(b,i);S=S[:i]+new+S[j:]
R("/* ランスの大聖堂の中。","""/* ステンドグラス：鉛の線で組んだ色ガラスを、外の光がすかす。k=0〜 で絵がかわる。rose=1 は丸い窓 */
const GLT={};
function glassTex(k,rose){const id=k+(rose?'r':'');if(GLT[id])return GLT[id];const W=rose?512:256,H=rose?512:704,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');let s=k*7919+31;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 const BL=['#0f2fa8','#1746d6','#2a68f0','#0c2280','#3f8cff'],RD=['#b81024','#e0242c','#8a0c22'],AC=['#ffc93a','#ffe48a','#24a05a','#7a3ad0','#fff4d8'],pk=a=>a[Math.floor(r()*a.length)],LD='#0d0a12';
 const arch=(m)=>{x.beginPath();x.moveTo(m,H-m);x.lineTo(m,W*.78);x.quadraticCurveTo(m+4,W*.26,W/2,m);x.quadraticCurveTo(W-m-4,W*.26,W-m,W*.78);x.lineTo(W-m,H-m);x.closePath();};
 const pc=(f,w=3)=>{x.fillStyle=f;x.fill();x.strokeStyle=LD;x.lineWidth=w;x.stroke();};
 const hito=(X,Y,q)=>{x.beginPath();x.arc(X,Y-q*.36,q*.27,0,7);pc('#ffd65a');x.beginPath();x.moveTo(X,Y-q*.24);x.lineTo(X+q*.36,Y+q*.72);x.lineTo(X-q*.36,Y+q*.72);x.closePath();pc(pk(['#f4f0e0','#e0242c','#2fae6a','#8a4ae0']));x.beginPath();x.moveTo(X,Y-q*.2);x.lineTo(X+q*.1,Y+q*.72);x.lineTo(X-q*.1,Y+q*.72);x.closePath();pc(pk(['#ffc93a','#f8e8c0','#3f8cff']),2);x.beginPath();x.arc(X,Y-q*.34,q*.14,0,7);pc('#ffe6c4',2);};
 if(rose){const C=W/2;x.beginPath();x.arc(C,C,C-4,0,7);x.fillStyle='#2a2630';x.fill();const pet=(n,r0,r1,p,o)=>{for(let i=0;i<n;i++){const a=(i+o)/n*Math.PI*2,rm=(r0+r1)/2,w=(r1-r0)/2;x.save();x.translate(C+Math.sin(a)*rm,C-Math.cos(a)*rm);x.rotate(a);x.beginPath();x.ellipse(0,0,Math.min(w,Math.PI*rm/n*.86),w,0,0,7);pc(p[i%p.length],5);x.beginPath();x.arc(0,-w*.2,w*.32,0,7);pc(pk(AC),3);x.restore();}};pet(16,C*.68,C*.95,[BL[1],RD[1],BL[2],BL[0]],0);pet(12,C*.4,C*.68,[RD[1],BL[1],BL[4]],.5);pet(8,C*.17,C*.41,[BL[2],RD[0]],0);x.beginPath();x.arc(C,C,C*.16,0,7);pc('#fff0b8',5);}
 else{x.save();arch(2);x.fillStyle='#2c2833';x.fill();arch(13);x.clip();x.fillStyle=BL[0];x.fillRect(0,0,W,H);
  const d=23;for(let j=-1;j<H/d+1;j++)for(let i=-1;i<W/d+1;i++){const X=i*d+(j%2?d/2:0),Y=j*d*.94;x.beginPath();x.moveTo(X,Y-d*.94);x.lineTo(X+d/2,Y);x.lineTo(X,Y+d*.94);x.lineTo(X-d/2,Y);x.closePath();const q=r();pc(q<.78?pk(BL):q<.92?pk(RD):pk(AC),2);}
  for(const X of [13,W-31])for(let y=10;y<H;y+=26){x.beginPath();x.rect(X,y,18,26);pc((y/26|0)%2?RD[1]:'#ffc93a',2.5);}
  const n=4,st=(H-W*.42)/n;for(let i=0;i<n;i++){const Y=W*.5+st*(i+.36),q=66;x.beginPath();x.arc(W/2,Y,q+11,0,7);pc(i%2?'#ffc93a':RD[1],4);for(let a=0;a<20;a++){const t=a/20*6.283;x.beginPath();x.arc(W/2+Math.cos(t)*(q+5),Y+Math.sin(t)*(q+5),3.4,0,7);x.fillStyle='#fff2c0';x.fill();}x.beginPath();x.arc(W/2,Y,q,0,7);pc(i%2?BL[2]:'#1238b8',4);if((i+k)%3===2){hito(W/2-24,Y,54);hito(W/2+24,Y+4,50);}else hito(W/2,Y-2,72);}
  x.strokeStyle='#17131c';x.lineWidth=7;for(let y=W*.62;y<H;y+=st){x.beginPath();x.moveTo(0,y+st*.36-W*.12);x.lineTo(W,y+st*.36-W*.12);x.globalAlpha=.0;x.stroke();x.globalAlpha=1;}x.restore();}
 /* 外の光：まん中ほど明るく、ふちは深い色に */
 x.globalCompositeOperation='source-atop';const g1=x.createRadialGradient(W/2,H*(rose?.5:.36),8,W/2,H*(rose?.5:.36),H*(rose?.5:.62));g1.addColorStop(0,'rgba(255,246,214,.5)');g1.addColorStop(.35,'rgba(255,240,205,.2)');g1.addColorStop(.7,'rgba(10,6,40,.05)');g1.addColorStop(1,'rgba(6,4,30,.42)');x.fillStyle=g1;x.fillRect(0,0,W,H);
 const t=new THREE.CanvasTexture(c);t.anisotropy=4;return GLT[id]=t;}
const SFT={};
/* やわらかい光：maru=丸いにじみ sudi=光の筋（上が明るい） */
function softTex(k){if(SFT[k])return SFT[k];const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d'),im=x.createImageData(64,128);for(let j=0;j<128;j++)for(let i=0;i<64;i++){const u=(i+.5)/32-1,v=(j+.5)/128;let a;if(k==='maru'){const d=Math.min(1,Math.hypot(u,v*2-1));a=Math.pow(1-d,2);}else a=Math.pow(Math.max(0,Math.cos(u*Math.PI/2)),1.6)*(1-v*.82)*Math.min(1,(1-v)*5)*(.82+.18*Math.sin(u*13+1));const o=(j*64+i)*4;im.data[o]=im.data[o+1]=im.data[o+2]=255;im.data[o+3]=a*255;}x.putImageData(im,0,0);return SFT[k]=new THREE.CanvasTexture(c);}
/* 床に落ちた色の光：窓の絵をぼかして、ふちを消す */
function yukaTex(k){const id='y'+k;if(SFT[id])return SFT[id];const a=document.createElement('canvas');a.width=9;a.height=22;a.getContext('2d').drawImage(glassTex(k).image,0,0,9,22);const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d');x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(a,0,0,64,128);x.globalCompositeOperation='destination-in';x.drawImage(softTex('maru').image,-14,-28,92,184);return SFT[id]=new THREE.CanvasTexture(c);}
const addM=(map,c,o)=>new THREE.MeshBasicMaterial({map,color:c,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false});
/* 光の筋：窓 a から床 b へ。w0,w1=はば */
function sudiM(g,a,b,w0,w1,c,o){const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute([a[0]-w0,a[1],a[2],a[0]+w0,a[1],a[2],b[0]-w1,b[1],b[2],b[0]+w1,b[1],b[2]],3));q.setAttribute('uv',new THREE.Float32BufferAttribute([0,1,1,1,0,0,1,0],2));q.setIndex([0,2,1,1,2,3]);const m=new THREE.Mesh(q,addM(softTex('sudi'),c,o));m.renderOrder=5;m.userData.o=o;g.add(m);return m;}
/* ランスの大聖堂の中。""")
i=S.index("function scRans()");HEAD,S=S[:i],S[i:]
R("g.add(sky('#2a2834','#3a3444','#1a181e'));lights(g,{hs:'#f0e4d0',hg:'#5a5060',hi:.66,sc:'#ffedc8',si:.75,sp:[-5,10,6],sr:9});",
"""g.add(sky('#0c0a12','#14101a','#08070c'));
 /* 光：堂の中は暗く、左の高い窓から強い光がさしこむ */
 g.add(new THREE.HemisphereLight('#8a92c8','#33262a',.31));{const f=new THREE.DirectionalLight('#ffd9a8',.27);f.position.set(1.5,3,8);g.add(f,f.target);}
 const SL=new THREE.SpotLight('#ffe6b4',1.5,0,.215,1,0);SL.position.set(-3.1,8.2,-6.6);SL.castShadow=true;SL.shadow.mapSize.set(1024,1024);SL.shadow.bias=-.0006;SL.shadow.camera.near=2;SL.shadow.camera.far=22;g.add(SL,SL.target);
 const SD=[],HI=[];""")
cut("const gl=['#3a6ae0','#c8322e','#3a9a5a','#e0a82a'];for(let u=0;u<6;u++)","}}\n","""const w=mesh(new THREE.PlaneGeometry(1.0,2.75),new THREE.MeshBasicMaterial({map:glassTex(j%3+4),transparent:true,alphaTest:.4,fog:false,color:s<0?'#ffffff':'#8a90b8'}),s*3.53,2.95,z-1.05,false);w.rotation.y=-s*Math.PI/2;N.add(w);
  if(s<0){SD.push(sudiM(g,[-3.4,4.0,z-1.05],[.9+(j%2)*.5,.02,z-.1],.42,.8,'#ffe2a8',.3));const c=mesh(new THREE.PlaneGeometry(1.7,2.7),addM(yukaTex(j%3+4),'#ffffff',.8),.75+(j%2)*.4,.035,z-.15,false);c.rotation.set(-Math.PI/2,0,-1.05);c.renderOrder=3;N.add(c);}""")
cut("const gl=['#3a6ae0','#d8322e'"," /* 祭壇 */","""
 /* 奥の窓：3つのとがった窓と、丸いバラ窓 */
 for(const [x,h,k] of [[-1.35,2.0,0],[0,2.35,1],[1.35,2.0,2]]){N.add(mesh(new THREE.PlaneGeometry(.86,h),new THREE.MeshBasicMaterial({map:glassTex(k),transparent:true,alphaTest:.4,fog:false}),x,1.42+h/2,-10.42,false));const a=mesh(new THREE.PlaneGeometry(2.5,h*1.55),addM(softTex('maru'),x?'#6a8cff':'#ffe2a0',x?.42:.55),x,1.6+h/2,-10.36,false);HI.push(a);a.userData.o=x?.42:.55;N.add(a);
  SD.push(sudiM(g,[x,1.5+h*.9,-10.2],[x*.75+.35,.05,-3.4],.42,.95,x?'#c8d4ff':'#ffe6b0',x?.2:.34));}
 N.add(mesh(new THREE.PlaneGeometry(2.9,2.9),new THREE.MeshBasicMaterial({map:glassTex(9,1),transparent:true,alphaTest:.4,fog:false}),0,5.3,-10.42,false));{const a=mesh(new THREE.PlaneGeometry(5,5),addM(softTex('maru'),'#8aa0ff',.45),0,5.3,-10.36,false);a.userData.o=.45;HI.push(a);N.add(a);}
""")
R("sp(a,.03,'#ffd070',x,1.23,0,1,1.8,1);}place(a,0,.36,-8.9);N.add(a);}glowL(N,0,2.2,-7.6,1.1,8,'#ffd890');","""const f=mesh(sph(.026),BM('#fff0b0'),x,1.235,0,false);f.scale.y=1.9;a.add(f);const q=mesh(new THREE.PlaneGeometry(.5,.5),addM(softTex('maru'),'#ffb050',.8),x,1.25,.04,false);q.userData.o=.8;HI.push(q);a.add(q);}place(a,0,.36,-8.9);N.add(a);}glowL(N,0,2.0,-7.9,.62,5.5,'#ffc070');""")
R("const PTM=g.children[g.children.length-1];","const PTM=g.children[g.children.length-1];PTM.material.size=.032;N.traverse(o=>{if(o.isMesh)o.castShadow=false;});const DU=petals(g,70,'#ffe9b8',2.4),DUM=g.children[g.children.length-1];DUM.material=new THREE.PointsMaterial({color:'#ffe6b0',size:.022,transparent:true,opacity:.75,blending:THREE.AdditiveBlending,depthWrite:false,fog:false});")
R("fog:['#4a4454',14,46],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(PTM,k==='kan');},update(t){if(PTM.visible)PT(t*.5);}});}",
"""fog:['#1a1622',9,34],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(PTM,k==='kan');const t={base:[-.1,.6,-3.6],kan:[0,.8,-.6],hiza:[.1,.6,.3],yoroi:[.2,.8,-5.4],haha:[0,.6,-1.7]}[k];SL.target.position.set(...t);SL.position.set(-3.1,8.2,t[2]-4.2);DUM.position.set(t[0],0,t[2]);},update(t){if(PTM.visible)PT(t*.5);DU(t*.22);const b=.93+.07*Math.sin(t*.6);SD.forEach((m,i)=>m.material.opacity=m.userData.o*(b+.05*Math.sin(t*.45+i*1.7)));}});}""")
R("flatGround(N,'#a89c88')","flatGround(N,'#5c5348')")
R("mesh(box(.86,.012,.86),M('#c4b8a0')","mesh(box(.86,.012,.86),M('#74695a')")
R("mesh(box(1.25,.016,13),M('#23458f')","mesh(box(1.25,.016,13),M('#1c3a80')")
R("mesh(box(.2,8,16),M('#a89c88')","mesh(box(.2,8,16),M('#6e6458')")
R("mesh(box(8,9,.3),M('#b0a48e')","mesh(box(8,9,.3),M('#766a5c')")
S=S.replace("M('#c8bca4')","M('#9a8e7a')",1)
S=HEAD+S
open(F,'w').write(S)
