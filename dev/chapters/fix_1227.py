F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
def cut(a,b,new):
    global S
    assert S.count(a)==1,(a,S.count(a));i=S.index(a);j=S.index(b,i);S=S[:i]+new+S[j:]
def scene(name):
    i=S.index('function '+name+'(){');j=S.index('\nfunction sc',i+10);return i,j
def RS(name,a,b):
    global S
    i,j=scene(name);t=S[i:j];assert t.count(a)==1,(name,a[:80],t.count(a));S=S[:i]+t.replace(a,b)+S[j:]
# 光の絵は canvas を通さず作る（iPhone で、うすい所の色がくずれて点になるため）
cut("let GLOW=null;function glowTex(){","\n","""/* 光の絵。f(x,y)→[r,g,b,a]。x,y は左下から 0〜1。canvas だと iPhone でうすい所の色がくずれるので、点のならびから直接作る */
function dataTex(w,h,f){const d=new Uint8Array(w*h*4);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const c=f((i+.5)/w,(j+.5)/h),o=(j*w+i)*4;for(let k=0;k<4;k++)d[o+k]=Math.max(0,Math.min(255,c[k]));}const t=new THREE.DataTexture(d,w,h,THREE.RGBAFormat);t.magFilter=t.minFilter=THREE.LinearFilter;t.needsUpdate=true;return t;}
let GLOW=null;function glowTex(){return GLOW||(GLOW=dataTex(64,64,(x,y)=>{const d=Math.min(1,Math.hypot(x-.5,y-.5)*2),k=d<.4?d/.4:(d-.4)/.6;return d<.4?[255,200-80*k,90-60*k,255*(1-.45*k)]:[255,120-40*k,30-30*k,140*(1-k)];}));}""")
R("sp.scale.set(1.3,1.3,1);sp.position.y=.25;","sp.scale.set(1.3,1.3,1);sp.position.set(0,.25,.42);")
cut("function softTex(k){","\n","""function softTex(k){return SFT[k]||(SFT[k]=dataTex(64,128,(x,y)=>{const u=x*2-1,v=1-y;let a;if(k==='maru')a=maruA(x,y);else a=Math.pow(Math.max(0,Math.cos(u*Math.PI/2)),1.6)*(1-v*.82)*Math.min(1,(1-v)*5)*(.82+.18*Math.sin(u*13+1));return[255,255,255,a*255];}));}
function maruA(x,y){return Math.pow(1-Math.min(1,Math.hypot(x*2-1,y*2-1)),2);}""")
cut("x.globalCompositeOperation='destination-in';x.drawImage(softTex('maru').image","\n","""const q=x.getImageData(0,0,64,128).data;return SFT[id]=dataTex(64,128,(u,v)=>{const o=(Math.floor((1-v)*128)*64+Math.floor(u*64))*4;return[q[o],q[o+1],q[o+2],255*maruA(.11+u*.7*1.1,.12+v*.76)];});}""")
# 屋内の光：全体を暗くし、人のいる所だけをやわらかく照らす
R("/* 光の筋：窓 a から床 b へ。","""/* 屋内の暗さ：h=全体の明るさ d=むきの光 p→t=人のあたりを照らす光（c 色, i 強さ, a 広さ）。教会ほど強くしない */
function naka(g,o){const h=g.children.find(q=>q.isHemisphereLight),d=g.children.find(q=>q.isDirectionalLight);if(h){h.intensity=o.h;if(o.hs)h.color.set(o.hs);}if(d){d.intensity=o.d;d.castShadow=false;}
 const s=new THREE.SpotLight(o.c||'#ffe2b4',o.i,0,o.a||.45,1,0);s.position.set(...o.p);s.target.position.set(...o.t);s.castShadow=true;s.shadow.mapSize.set(1024,1024);s.shadow.bias=-.0008;s.shadow.camera.near=.4;s.shadow.camera.far=16;g.add(s,s.target);return s;}
/* 窓のまわりの、ほのかな明るさ */
function madoG(g,x,y,z,w,h,c='#a8c4e8',o=.3){const m=mesh(new THREE.PlaneGeometry(w,h),addM(softTex('maru'),c,o),x,y,z,false);m.renderOrder=4;g.add(m);return m;}
/* 光の筋：窓 a から床 b へ。""")
CR="const cams={base:"
RS('scHall',CR,"naka(g,{h:.38,d:.16,p:[-2.0,4.7,2.8],t:[0,.6,-1.0],i:.95,a:.5});for(const x of [-2.1,0,2.1])madoG(g,x,2.7,-4.93,1.9,3.4,'#ffdca0',.3);"+CR)
RS('scHeya',CR,"naka(g,{h:.28,d:.1,p:[-1.9,2.75,2.5],t:[.1,.5,.2],i:.85,a:.5,c:'#ffdcae'});madoG(g,-1.3,1.6,-2.38,1.5,1.5);"+CR)
RS('scHiro',CR,"naka(g,{h:.26,d:.08,p:[-2.1,3.9,3.0],t:[0,.5,-.3],i:.78,a:.46,c:'#ffcc98'});glowL(g,0,1.1,-6.7,1.1,7,'#ff9248');"+CR)
RS('scPoi',CR,"naka(g,{h:.35,d:.14,p:[-2.3,3.7,2.2],t:[0,.6,-.4],i:.9,a:.5,c:'#ffeccc'});for(const x of [-1.2,1.2])madoG(g,x,2.35,-3.2,1.7,2.4,'#c0d4e8',.3);"+CR)
RS('scKobo',CR,"naka(g,{h:.31,d:.14,p:[-2.3,3.1,2.8],t:[.1,.6,.1],i:.9,a:.5,c:'#ffe4bc'});"+CR)
RS('scKobo',"fog:['#f0e6d0',16,60]","fog:['#2a2018',10,34]")
RS('scKobo',"sky('#6ab0e8','#f6ecd6','#8a7a60')","sky('#1a1410','#2c2018','#140e0a')")
RS('scKobo',"L.intensity=1.3+.2","L.intensity=1.7+.2")
RS('scBou',"const cams={base:","const SL=naka(g,{h:.3,d:.12,p:[-2.1,3.4,2.4],t:[0,.55,.1],i:.88,a:.5,c:'#ffe8c4'}),MG=madoG(g,0,1.75,-2.6,2.0,2.1);const cams={base:")
RS('scBou',"sun.intensity=n?.18:.65;","MG.material.opacity=n?.12:.3;SL.intensity=n?.4:.88;SL.color.set(n?'#a0b0f0':'#ffe8c4');SL.target.position.z=k==='base'?-.9:.1;sun.intensity=n?.08:.12;")
RS('scBou',"hemi.intensity=n?.4:.62;","hemi.intensity=n?.26:.3;")
RS('scSaiban',"const cams={base:","const SL=naka(g,{h:.28,d:.12,p:[-3.2,5.2,2.6],t:[0,.6,-.6],i:.95,a:.42});for(const x of [-2.2,0,2.2])madoG(H,x,3.4,-7.1,2.2,4.2,'#b8cce0',.32);madoG(C,-.9,2.65,-2.66,1.5,1.6,'#9ab4dc',.34);madoG(R,-1.35,2.0,-2.68,1.9,2.6,'#a8c4e0',.3);const cams={base:")
RS('scSaiban',"sun.intensity=c?.28:.7;","SL.position.set(c?-1.8:r?-2.1:-3.2,c?3.6:r?3.5:5.2,c?2.2:2.6);SL.target.position.set(0,.6,k==='base'?-1.6:k==='byo'?-1.0:.1);SL.angle=c||r?.5:k==='base'?.5:.38;SL.intensity=c?.55:.95;SL.color.set(c?'#c4d4f0':r?'#ffe4bc':'#ffe8c8');sun.intensity=c?.1:r?.12:.18;")
RS('scSaiban',"hemi.intensity=c?.6:.6;","hemi.intensity=c?.42:r?.31:.38;")
open(F,'w').write(S)
