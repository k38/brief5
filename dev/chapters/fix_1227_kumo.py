F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
i=S.index("/* 昼の外の場面で、地面にうすい雲のかげを流す");j=S.index("const MC={};const M=(c,o)=>",i)
S=S[:i]+"""/* 雲のかげ：雲が太陽の光（むきの光）だけをさえぎる。人・家・木・地面のどれも同じかげに入り、もとから日かげの所は変わらない。
   かげは左から右へ流れる。場面の始まりは日なたで、10秒ほどで最初のかげが来る。UD=昼かげん UT=場面が始まってからの秒 US=日ざしのかたむき */
const UD={value:0},UT={value:0},US={value:new THREE.Vector2()},dayP=m=>{m.onBeforeCompile=s=>{s.uniforms.uDay=UD;s.uniforms.uT=UT;s.uniforms.uSun=US;
 s.vertexShader='varying vec3 vWp;\\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\n vWp=(modelMatrix*vec4(transformed,1.)).xyz;');
 s.fragmentShader='uniform float uDay,uT;uniform vec2 uSun;varying vec3 vWp;\\n'+s.fragmentShader.replace('#include <lights_fragment_end>','#include <lights_fragment_end>\\n if(uDay>0.){vec2 q=vWp.xz-uSun*vWp.y;float x=q.x-uT*.45;float f=sin(x*.3+3.97+.5*sin(q.y*.33))+.32*sin(q.y*.47+x*.19+1.);float k=1.-.42*uDay*smoothstep(.5,1.1,f);reflectedLight.directDiffuse*=k;reflectedLight.directSpecular*=k;}');};return m;};
"""+S[j:]
R("g.userData.day=1;","g.userData.day=1;g.userData.sl=d;")
R("cur.g.userData.sun()-.42)/.3)):0;UT.value=clock;","cur.g.userData.sun()-.42)/.3)):0;UT.value=clock-DAY0;if(UD.value)US.value.set(cur.g.userData.sl.position.x,cur.g.userData.sl.position.z).divideScalar(cur.g.userData.sl.position.y);")
R("UD.value=sc.g.userData.day?1:0;","UD.value=0;")
R("function show(name,variant){","let DAY0=0;\nfunction show(name,variant){")
R("if(curName!==key){fresh=true;","if(curName!==key){fresh=true;DAY0=clock;")
R("((clock*.12+30)%60-30)*.4","((clock*.7+30)%60-30)*.4")
R("const q=m.clone();mm.set(m,q);","const q=dayP(m.clone());mm.set(m,q);")
import re
n0=S.count('dayP(')
S=re.sub(r"(?<!dayP\()new THREE\.MeshPhongMaterial\((\{[^{}]*\})\)",r"dayP(new THREE.MeshPhongMaterial(\1))",S);print('dayP',n0,S.count('dayP('))
open(F,'w').write(S)
