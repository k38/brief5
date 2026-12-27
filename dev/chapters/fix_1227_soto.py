import re
F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
# ---- 外の光：雲のかげが地面をゆっくり流れる。物の地面に近い所だけ、昼の場面だけ ----
R("const MC={};const M=(c,o)=>","""/* 昼の外の場面で、地面にうすい雲のかげを流す（UD=場面の昼かげん, UT=時刻） */
const UD={value:0},UT={value:0},dayP=m=>{m.onBeforeCompile=s=>{s.uniforms.uDay=UD;s.uniforms.uT=UT;
 s.vertexShader='varying vec3 vWp;\\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\n vWp=(modelMatrix*vec4(transformed,1.)).xyz;');
 s.fragmentShader='uniform float uDay,uT;varying vec3 vWp;\\n'+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\\n if(uDay>0.){vec2 q=vWp.xz+vec2(uT*.1,uT*.03);float c=sin(q.x*.62+q.y*.23+1.3)*sin(q.y*.55-q.x*.2+.4)+.45*sin(q.x*.27-q.y*.43+2.);diffuseColor.rgb*=mix(vec3(1.),mix(vec3(.74,.81,.88),vec3(1.,.985,.93),smoothstep(-.45,.5,c)),uDay*(1.-smoothstep(.2,.7,vWp.y)));}');};return m;};
const MC={};const M=(c,o)=>""")
R("MC[k]||(MC[k]=new THREE.MeshPhongMaterial(Object.assign({color:c,flatShading:true,shininess:3},o||{})));","MC[k]||(MC[k]=dayP(new THREE.MeshPhongMaterial(Object.assign({color:c,flatShading:true,shininess:3},o||{}))));")
R("new THREE.Mesh(g,new THREE.MeshPhongMaterial({vertexColors:true,flatShading:true,shininess:2}));m.receiveShadow=true;return m;}","new THREE.Mesh(g,dayP(new THREE.MeshPhongMaterial({vertexColors:true,flatShading:true,shininess:2})));m.receiveShadow=true;return m;}")
# 日なたと日かげの差、うすい雲、太陽の側の明るさ
R("const dayL=(g,o={})=>lights(g,Object.assign({hs:'#f0f8ff',hg:'#5a6a3a',hi:.64,sc:'#fff2d6',si:.85,sp:[-6,10,5],sr:9},o));",
"""/* 昼の外の光。場面からは前と同じ数で明るさを決め、ここで日なたを強く・日かげを暗く青くする */
const KUMO=[[-34,21,-72,30,7],[-8,27,-74,38,8],[26,19,-70,26,6],[44,28,-72,34,9],[8,14,-76,30,4]];
function dayL(g,o={}){const d=lights(g,Object.assign({hs:'#cfe0ff',hg:'#66703c',hi:.64,sc:'#ffeabf',si:.85,sp:[-6,10,5],sr:9},o)),h=g.children.find(q=>q.isHemisphereLight);g.userData.day=1;
 const kf=(l,f)=>{let r=l.intensity;Object.defineProperty(l,'intensity',{get:()=>f(r),set:v=>{r=v;},configurable:true});return()=>r;};
 const raw=kf(d,v=>v>=.6?v*1.17:v);kf(h,v=>v>=.54?v*.7:v*.9);g.userData.sun=raw;
 const add=(t,x,y,z,w,hh,o2,add)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,hh),new THREE.MeshBasicMaterial({map:softTex('maru'),transparent:true,opacity:0,depthWrite:false,fog:false,blending:add?THREE.AdditiveBlending:THREE.NormalBlending}));m.position.set(x,y,z);m.renderOrder=-1;m.frustumCulled=false;m.onBeforeRender=()=>{const k=Math.max(0,Math.min(1,(raw()-.42)/.3));m.material.opacity=o2*k;m.material.color.copy(d.color).lerp(KW,.45);if(!add)m.position.x=x+((clock*.12+30)%60-30)*.4;};g.add(m);};
 for(const [x,y,z,w,hh] of KUMO){add(0,x,y,z,w*.8,hh,.5);add(0,x+w*.16,y+hh*.2,z+.5,w*.42,hh*.95,.45);}
 add(0,(d.position.x<0?-1:1)*34,14,-68,70,44,.15,1);return d;}
const KW=new THREE.Color('#ffffff');""")
S=S.replace("ren.render(scene,cam);requestAnimationFrame(loop);","UD.value=cur&&cur.g.userData.day?Math.max(0,Math.min(1,(cur.g.userData.sun()-.42)/.3)):0;UT.value=clock;ren.render(scene,cam);requestAnimationFrame(loop);")
R("ren.setRenderTarget(snapRT);ren.clear();","UD.value=sc.g.userData.day?1:0;ren.setRenderTarget(snapRT);ren.clear();")
# ---- 庭：声を聞く場面 ----
R("const g=new THREE.Group();g.add(sky('#5aa4e8','#fff6dc','#8aa060'));dayL(g,{sc:'#fff0c8',si:.9,sp:[7,9,1]});","const g=new THREE.Group();const SK=sky('#5aa4e8','#fff6dc','#8aa060');g.add(SK);const sun=dayL(g,{sc:'#fff0c8',si:.9,sp:[7,9,1]}),hemi=g.children.find(o=>o.isHemisphereLight);")
i=S.index(" const R=[];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(.35+i*.06,7)");j=S.index("\n/* 牛や羊をつれて",i)
S=S[:i]+""" /* base=ふつうの昼 koe=声を聞く（まわりが暗くなり、教会の方から光がさす） ima=3年後。かすかな光だけ */
 const LX=1.5,LY=4.9,LZ=-5.0,R=[],SL=new THREE.SpotLight('#ffe6b4',0,0,.17,1,0);SL.position.set(3.4,6.4,-.4);SL.target.position.set(-.12,.5,.7);const PL=new THREE.PointLight('#ffdfa8',0,3.4,1.4);PL.position.set(.75,1.15,1.25);g.add(PL);SL.castShadow=true;SL.shadow.mapSize.set(1024,1024);SL.shadow.bias=-.0008;SL.shadow.camera.near=1;SL.shadow.camera.far=16;g.add(SL,SL.target);
 for(const [a,b,w0,w1,o,c] of [[0,-.15,.16,.62,.5,'#fff0c0'],[-.12,-.5,.08,.2,.34,'#fff8e0'],[.16,.28,.08,.24,.32,'#ffe2a0'],[.4,.9,.06,.3,.16,'#ffe9b8'],[-.45,-1.2,.05,.28,.14,'#ffe9b8'],[.7,1.7,.05,.34,.1,'#fff0d0']])R.push(sudiM(g,[LX+a,LY,LZ],[b,.02,.72],w0,w1,c,o));
 const gl=(x,y,z,w,h,c,o,flat)=>{const m=mesh(new THREE.PlaneGeometry(w,h),addM(softTex('maru'),c,0),x,y,z,false);m.userData.o=o;m.renderOrder=6;if(flat){m.rotation.x=-Math.PI/2;m.renderOrder=3;}g.add(m);R.push(m);};
 gl(LX,3.35,LZ,3.6,3.6,'#fff4d0',1);gl(LX,3.35,LZ+.05,9,7.5,'#ffd890',.5);gl(-.15,.03,.72,2.7,1.9,'#ffdc98',.4,1);gl(-.12,.95,.55,1.5,1.9,'#ffe9b8',.26);
 const DU=petals(g,60,'#fff0c0',1.7),DM=g.children[g.children.length-1];DM.material=new THREE.PointsMaterial({color:'#ffeebc',size:.026,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,fog:false});DM.position.set(-.1,0,.5);
 const G={base:0,koe:1,ima:.22},c0=new THREE.Color('#fff0c8'),c1=new THREE.Color('#7f90d8'),h0=new THREE.Color('#cfe0ff'),h1=new THREE.Color('#6f80c0'),f0=new THREE.Color('#f6f2dc'),f1=new THREE.Color('#4a5270'),k0=new THREE.Color('#ffffff'),k1=new THREE.Color('#3c466c');let K=0,T=0,lt=-9,imm=false;
 const ap=(t)=>{const e=K*K*(3-2*K),b=1+.06*Math.sin(t*.9);sun.intensity=.85-.67*e;sun.color.copy(c0).lerp(c1,e);hemi.intensity=.64-.3*e;hemi.color.copy(h0).lerp(h1,e);SK.material.color.copy(k0).lerp(k1,e);SL.intensity=1.15*e;PL.intensity=.85*e;R.forEach((m,i)=>{m.material.opacity=m.userData.o*e*(b+.07*Math.sin(t*.7+i*1.9));m.visible=e>.01;});DM.material.opacity=.9*e;DM.visible=e>.01;FG.copy(f0).lerp(f1,e);if(cur===me&&scene.fog)scene.fog.color.copy(FG);me.fog[0]='#'+FG.getHexString();},FG=new THREE.Color();
 const cams={base:[.15,.95,-.6,-.35,.85,5.6],koe:[.15,.95,-.6,-.35,.85,5.6],ima:[.15,.95,-.6,-.35,.85,5.6]};
 const me=scRet({g,fog:['#f6f2dc',18,95],cams,same:(a,b)=>a==='base'&&b==='koe',on(v){T=G[v]??0;if(imm||cur!==me||clock-lt>.6||T<K)K=T;ap(clock);},update(t,dt){lt=clock;if(K<T)K=Math.min(T,K+dt/3.2);ap(t);if(DM.visible)DU(t*.16);J.rotation.z=Math.sin(t*.8)*.01;}});
 const ps=me.pose;me.pose=v=>{imm=true;const c=ps(v);imm=false;return c;};return me;}"""+S[j:]
R("id:'koe',ch:0","id:'koe',ch:0") 
i=S.index("{id:'koe',ch:0");j=S.index('\n',i);S=S[:i]+S[i:j].replace("img:'niwa'","img:'niwa:koe'")+S[j:]
R("{bg:'niwa',sp:'jeannette',t:'……だれ？","{bg:'niwa:koe',sp:'jeannette',right:1,t:'……だれ？")
R("{bg:'niwa',t:'声は、よい行いを","{bg:'niwa:koe',t:'声は、よい行いを")
R("{bg:'niwa',tag:['それから'","{bg:'niwa:koe',tag:['それから'")
R("{bg:'niwa',sp:'jeannette',t:'わたしは、ただの","{bg:'niwa:koe',sp:'jeannette',right:1,t:'わたしは、ただの")
R("{bg:'niwa',tag:['1428年'","{bg:'niwa:ima',tag:['1428年'")
open(F,'w').write(S)
