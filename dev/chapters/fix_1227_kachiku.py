F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
# 昼の外を明るく：むらはのこし、日なたを明るく、かげをうすく
R("v>=.6?v*1.17:v","v>=.6?v*1.23:v");R("v>=.54?v*.7:v*.9","v>=.54?v*.78:v*.92");R("sc:'#ffeabf'","sc:'#fff0d2'")
R("vec3(.74,.81,.88)","vec3(.85,.89,.93)");R("vec3(1.,.985,.93)","vec3(1.0,1.0,.97)")
# 1425年：男たちが家畜をつれ去る（ubau）→ 家畜のいない村（kara）
R("const P=PH(g,['base','pest','ko','uti','kane','yake']);","const P=PH(g,['base','pest','ko','uti','kane','yake','ubau','kara']);")
R(" for(const [x,z,r] of [[-1.55,-1.0,.3],[1.45,-.9,-.4],[-2.4,-3.0,.1]]){const q",""" /* うばわれる家畜の列（左から右へ） */const RT=new THREE.Group(),RM=[],RB=[];P.ubau.add(RT);for(const [k,x,z,s] of [['mil',1.15,-.75,1.44],['mi2',-1.5,-.95,1.44],['mil',-.55,-1.65,1.42]])RM.push(put(RT,k,x,z,HL,s));for(const [o,x,z,s] of [[usi(),.45,-.85,1.35],[usi('#6a5240'),-.65,-1.05,1.35],[usi('#a87850'),.2,-1.75,1.3],[hituji(),1.0,-.25,1.3],[hituji(),.5,-.2,1.3],[hituji(),0,-.3,1.25],[hituji(),-.5,-.35,1.3],[hituji(),-1.0,-.3,1.25]])RB.push(put(RT,o,x,z,HL,s));
 put(P.ubau,'mi2',.72,.4,HR+.2,1.46);put(P.ubau,'jac',-.38,.62,HL-.15,1.46);put(P.ubau,'rom',-.95,.35,HL-.3,1.38);put(P.ubau,'jg',-.72,1.0,HL-.35,1.16);
 put(P.kara,'jac',.7,.55,HR+.5,1.46);put(P.kara,'rom',-.75,.55,HL-.55,1.38);put(P.kara,'jg',-.08,.9,Math.PI-.2,1.16);put(P.kara,'h1',-1.25,-.7,HL-.7,1.42);put(P.kara,'h3',1.1,-1.1,HR+.7,1.42);let RT0=0;
 for(const [x,z,r] of [[-1.55,-1.0,.3],[1.45,-.9,-.4],[-2.4,-3.0,.1]]){const q""")
R("kane:[0,.85,-.5,.4,.9,5.9],yake","kane:[0,.85,-.5,.4,.9,5.9],ubau:[-.05,.85,-.55,-.22,1.55,5.9],kara:[0,.85,-.4,-.35,.9,5.7],yake")
R("vis(sG,d);vis(sD,!d);sun.intensity=d?.35:.85;","if(k==='ubau'){RT0=clock;RT.position.x=0;}vis(sG,d);vis(sD,!d);sun.intensity=k==='kane'?.56:d?.4:.85;")
R("if(P.kane.visible)step(RN,t,9,.06);","if(P.kane.visible)step(RN,t,9,.06);if(P.ubau.visible){RT.position.x=Math.min(4.2,Math.max(0,t-RT0-1.2)*.17);if(RT.position.x<4.2){step(RM,t,6,.03);step(RB,t,7,.02);}}")
R("{bg:'mura:kane',tag:['1425年','ドンレミの村'],ev:'usi1425',t:'子どものけんかだけではなかった。ある日、槍を持った男たちが村に乱入し、牛や羊をみんなつれ去ってしまった。'}","{bg:'mura:ubau',tag:['1425年','ドンレミの村'],ev:'usi1425',t:'子どものけんかだけではなかった。ある日、武器を持ったよその男たちが、村に乱入した。そして、牛や羊を、みんなつれ去ってしまったのである。'}")
R("{bg:'mura:kane',sp:'jacques',t:'家畜がいなければ","{bg:'mura:kara',sp:'jacques',right:1,t:'家畜がいなければ")
R("n:'ぬすまれた牛',img:'mura:kane'","n:'ぬすまれた牛',img:'mura:ubau'")
open(F,'w').write(S)
