import re
p='src.html'
s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90])
  s=s.replace(a,b)
# ---- 地図
R(" R.patay=grp(", ''' /* 文ごとの地図（同じ図の使い回しをやめる） */
 R.kawa9b=grp(route([[2.33,48.78],[2.16,48.45],[1.9,48.17]],red,.055),route([[1.62,47.8],[1.5,47.98],[1.74,48.14]],red,.045),flagM(2.35,48.86,'en',1.8),flagM(2.14,47.87,'fr',1.6));R.kawa9b.add(hring(1.9,47.9,'#ffd25a',.5),hring(1.69,47.82,'#ff5a3c',.4),hring(1.6,47.75,'#ff5a3c',.4));
 R.kawa9c=grp(route([[2.1,47.85],[1.9,47.84],[1.75,47.83],[1.62,47.755]],bur(),.05),flagM(2.14,47.87,'fr',1.6));R.kawa9c.add(hring(1.9,47.9,'#ffd25a',.6),hring(1.69,47.82,'#ff5a3c',.45),hring(1.6,47.75,'#ff5a3c',.45));
 R.laku=grp(route([[5.665,48.455],[5.63,48.51],[5.65,48.565]],bur(),.02));R.laku.add(hring(5.67,48.44,'#ffffff',.14),hring(5.66,48.58,'#ffd25a',.17));
 R.maku=grp(flagM(5.62,48.44,'fr',.5),flagM(5.79,48.46,'bu',.5));R.maku.add(hring(5.62,48.44,'#ffd25a',.17),hring(5.79,48.46,'#ff5a3c',.17));
 R.f22o=grp(flagM(.4,49.2,'en',2.0),flagM(4.5,47.3,'bu',2.0),flagM(2.0,46.6,'fr',2.2),flagM(-.45,44.7,'en',1.8));R.f22o.add(hring(1.9,47.9,'#ff5a3c',.8));
 R.poit=grp(route([[.24,47.15],[.2,46.86],[.33,46.62]],bur(),.055),flagM(2.35,46.7,'fr',2.0));R.poit.add(hring(.24,47.17,'#ffffff',.5),hring(.34,46.58,'#ffd25a',.6));
 R.denis=grp(route([[2.83,49.42],[2.6,49.2],[2.37,48.97]],bur(),.05),flagM(2.35,48.8,'en',1.8));R.denis.add(hring(2.36,48.95,'#ffd25a',.4),hring(2.83,49.42,'#ffffff',.45));
 R.burj=grp(route([[2.63,47.69],[2.55,47.4],[2.4,47.1]],bur(),.05));R.burj.add(hring(2.63,47.69,'#ffffff',.4),hring(2.4,47.08,'#ffd25a',.5));
 R.inori=grp(flagM(2.2,48.86,'en',1.8),flagM(1.9,47.75,'fr',1.8));R.inori.add(hring(1.9,47.9,'#ffd25a',.7),hring(2.83,49.42,'#ff5a3c',.55));
 R.mamo=grp(flagM(2.83,49.42,'fr',2.0),route([[2.95,49.5],[3.35,49.72],[3.75,49.95]],red,.055),flagM(2.2,48.86,'en',1.8));R.mamo.add(hring(2.83,49.42,'#ffd25a',.6));
 R.bole=grp(route([[2.83,49.42],[3.02,49.7],[3.2,49.96]],bur(),.055),flagM(.95,49.3,'en',2.2),flagM(2.35,48.86,'en',1.6));R.bole.add(hring(2.83,49.42,'#ffffff',.45),hring(3.2,49.98,'#ffd25a',.6));
 R.bord=grp(route([[1.2,45.45],[.4,45.2],[-.45,44.9]],bur(),.05),flagM(1.2,45.5,'fr',1.8));R.bord.add(hring(-.57,44.84,'#ffd25a',.5));
 R.umi17=grp(route([[-1.45,50.7],[-3.2,49.95],[-5.6,49.1],[-5.7,47.9],[-3.6,46.4],[-1.7,45.7],[-.95,45.35],[-.6,44.95]],red,.09),flagM(2.35,48.8,'fr',2.2));R.umi17.add(hring(-.57,44.84,'#ffd25a',.8));
 R.patay=grp(''')
R("flagM(2.1,47.0,'fr',1.8),route([[1.9,47.88]","flagM(2.1,47.0,'fr',1.8),route([[1.9,47.88]")
R("R.toku.add(hring(1.9,47.9,'#ffd25a',.7));","R.toku.add(hring(1.9,47.9,'#ffd25a',.7),hring(2.12,47.865,'#ff5a3c',.4),hring(1.69,47.82,'#ff5a3c',.4),hring(1.6,47.75,'#ff5a3c',.4));")
R(",route([[2.83,49.42],[2.6,49.2],[2.36,48.96]],'#ffffff',.045)","")
R("R.fuyu13=grp(route([[2.63,47.69],[2.4,47.08],[3.12,46.79],[3.33,46.56],[3.12,46.95],[3.02,47.18]],bur(),.05))","R.fuyu13=grp(route([[2.4,47.08],[2.8,46.88],[3.1,46.8]],bur(),.05),route([[3.14,46.86],[3.16,47.0],[3.04,47.14]],bur(),.05))")
R("const CAM={","const CAM={kawa9b:cm(1.95,47.55,12.5,6.8),kawa9c:cm(1.9,47.5,8,4.4),laku:cm(5.64,48.42,3.6,2.1),maku:cm(5.71,48.33,3.4,2.0),f22o:cm(2.1,46.7,34,15),poit:cm(1.0,46.3,13,7),denis:cm(2.7,48.65,10,5.5),burj:cm(2.7,46.9,9,5),inori:cm(2.7,47.9,17,9),mamo:cm(3.0,48.85,11,6),bole:cm(2.2,49.0,13,7),bord:cm(.1,44.4,12,6.6),umi17:cm(-1.2,46.6,36,18),")
R("const TEXV={","const TEXV={kawa9b:'f22',kawa9c:'f22',f22o:'f22',poit:'f22',denis:'f22',burj:'f22',inori:'f22',mamo:'f22',bole:'f22',bord:'two',umi17:'two',")
R("L('ドンレミ',5.67,48.12,'big',.3,'domr')]","""L('ドンレミ',5.67,48.12,'big',.3,'domr'),
  L('オルレアン',2.12,47.72,'hl',.2,'kawa9b'),L('ジャルジョー',2.66,47.88,'hl',.2,'kawa9b'),L('マン',1.38,47.86,'pv',.2,'kawa9b'),L('ボージャンシー',1.55,47.58,'pv',.2,'kawa9b'),L('ファストルフの援軍',1.5,48.5,'pv',.2,'kawa9b'),L('タルボット',1.12,48.12,'pv',.2,'kawa9b'),L('パリ',2.7,48.82,'hl',.2,'kawa9b'),
  L('ジャルジョー',2.42,47.72,'hl',.2,'kawa9c'),L('オルレアン',1.95,48.02,'hl',.2,'kawa9c'),L('マン',1.55,47.93,'big',.2,'kawa9c'),L('ボージャンシー',1.55,47.6,'big',.2,'kawa9c'),
  L('ドンレミ',5.76,48.415,'big',.1,'laku'),L('ラクサールの家',5.81,48.555,'hl',.1,'laku'),L('ヴォークルール',5.8,48.64,'',.1,'laku'),L('ムーズ川',5.54,48.66,'',.05,'laku'),
  L('ドンレミ',5.6,48.405,'big',.05,'maku'),L('王太子の味方',5.58,48.365,'hl',.05,'maku'),L('マクセ',5.82,48.425,'big',.05,'maku'),L('ブルゴーニュ派',5.84,48.385,'pv',.05,'maku'),
  L('パリ',2.35,49.12,'hl',.4,'f22o'),L('イングランド側',.3,48.75,'pv',.3,'f22o'),L('オルレアン',1.75,47.5,'big',.3,'f22o'),L('王太子の土地',1.7,45.9,'hl',.4,'f22o'),L('ブルゴーニュ公',4.5,46.6,'pv',.3,'f22o'),
  L('シノン',-.2,47.3,'hl',.2,'poit'),L('ポワティエ',.34,46.34,'big',.2,'poit'),
  L('サン・ドニ',2.0,49.02,'big',.2,'denis'),L('パリ',2.62,48.78,'pv',.2,'denis'),L('王の軍',3.2,49.42,'hl',.2,'denis'),L('コンピエーニュ',2.83,49.58,'',.2,'denis'),
  L('ブールジュ',2.4,46.9,'big',.2,'burj'),L('ジアン',2.95,47.72,'hl',.2,'burj'),L('ロワール川',3.35,47.3,'',.2,'burj'),
  L('オルレアン',1.95,47.5,'big',.2,'inori'),L('コンピエーニュ',2.83,49.72,'hl',.2,'inori'),L('パリ',2.35,48.62,'pv',.2,'inori'),
  L('コンピエーニュ',3.4,49.28,'big',.2,'mamo'),L('ブルゴーニュ公の軍',3.6,49.6,'pv',.2,'mamo'),L('パリ',2.35,48.66,'pv',.2,'mamo'),
  L('ボールヴォワール',2.75,50.2,'big',.2,'bole'),L('コンピエーニュ',3.3,49.36,'hl',.2,'bole'),L('パリ',2.35,48.66,'pv',.2,'bole'),
  L('ボルドー',-.45,44.55,'big',.2,'bord'),L('フランス軍',1.15,45.2,'hl',.2,'bord'),L('イングランド王の土地',-.2,44.05,'pv',.2,'bord'),
  L('イングランド',-1.6,51.15,'big',.4,'umi17'),L('タルボットの軍',-4.4,48.7,'pv',.3,'umi17'),L('ボルドー',.3,44.4,'big',.3,'umi17'),L('フランス',1.6,47.0,'big',.3,'umi17')]""")
def T(start,a,b):
  global s
  L=s.split('\n');h=[i for i,l in enumerate(L) if start in l and "bg:'map:"+a+"'" in l]
  assert len(h)==1,(start,h);L[h[0]]=L[h[0]].replace("bg:'map:"+a+"'","bg:'map:"+b+"'");s='\n'.join(L)
T('川ぞいの町が、つぎつぎに','kawa9','kawa9b')
R('川ぞいの町が、つぎつぎにフランスへもどっていく。しかし、北からは、ファストルフの援軍が近づいていた。そして、オルレアンでひと足先に去ったタルボットも、その軍にくわわろうとしていた。',
  'ジャルジョーは、フランスにもどった。だが、北のパリからは、ファストルフの援軍が近づいていた。オルレアンをひと足先に去ったタルボットも、その軍にくわわろうとしていた。')
T('休まず川を下った','kawa9','kawa9c')
T('ある日、村を出て、親せき','meuse','laku')
T('すぐ近くのマクセ','meuse','maku')
T('ここでオルレアンまで落ちたら','f22','f22o')
T('南の町ポワティエへ送られ','loire','poit')
T('王をのこして先に進み','paris12','denis')
T('ブールジュの町へうつる','fuyu13','burj')
T('この時代、身分の高い捕虜','haru13','inori')
T('秋まで戦いぬき','haru13','mamo')
T('城から城へと','rouen15','bole')
T('のこるは、南西の町ボルドー','kasu17','bord')
T('「イングランド王さま、どうか','kasu17','umi17')
# ---- 顔：髪とこめかみの間をうめる
R("s==='bowl'?`<path d=\"M43 68 C38 36 54 30 70 30 C86 30 102 36 97 68 C95 60 93 56 90 55 C76 59 64 59 50 55 C47 56 45 60 43 68Z\" fill=\"${c}\"/>`",
  "s==='bowl'?`<path d=\"M45 75 C42 71 42 66 42 62 C40 36 54 30 70 30 C86 30 100 36 98 62 C98 66 98 71 95 75 C92 72 90 66 87.5 55.5 C76 59 64 59 52.5 55.5 C50 66 48 72 45 75Z\" fill=\"${c}\"/>`")
# 頭のてっぺんをそった髪（修道士・司祭）
R("/* 板金のよろいの肩と、上着 */","const tons=(c,sk)=>`<ellipse cx=\"70\" cy=\"50\" rx=\"22.5\" ry=\"17\" fill=\"${sk}\"/><path d=\"M59 38 Q68 34 78 37\" stroke=\"#ffffff55\" stroke-width=\"3\" fill=\"none\" stroke-linecap=\"round\"/><path d=\"M45 75 C41 70 41 62 42 56 C43 49 47 45 51 45 C62 51 78 51 89 45 C93 45 97 49 98 56 C99 62 99 70 95 75 C92 72 90 66 87.5 57 C76 61 64 61 52.5 57 C50 66 48 72 45 75Z\" fill=\"${c}\"/>`;\n/* 板金のよろいの肩と、上着 */")
n=0
out=[]
for l in s.split('\n'):
  m=re.search(r'<path d="M44 (68|70) C40 46 48 40 54 42 [^>]*fill="(#[0-9a-f]{6})"/>',l)
  if m:
    sk=re.search(r"kao\('(#[0-9a-f]+)'",l).group(1);l=l.replace(m.group(0),"`+tons('%s','%s')+`"%(m.group(2),sk));n+=1
  out.append(l)
s='\n'.join(out);assert n==6,n
# ぼうし・司教冠の下に、髪を足す
def H(k,c):
  global s
  L=s.split('\n');h=[i for i,l in enumerate(L) if l.startswith(' '+k+":svgP(kao(")];assert len(h)==1,k
  L[h[0]]=re.sub(r"(svgP\(kao\([^)]*\)\+)",lambda m:m.group(1)+"kamiS('%s','bowl')+"%c,L[h[0]],1);s='\n'.join(L)
H('nikki','#6a5a48');H('bureau','#8a8074');H('daisikyo','#8a8278');H('cauchon','#7a7268')
# ---- パテー：森と茂み
R(" const cams={base:[0,1.1,-1.6,.35,1.2,6.3],ri:",''' /* 森（おく）と茂み（手前）。セリフの「森や茂みが多い」に合わせる */
 const MORI=new THREE.Group(),SIGE=new THREE.Group();g.add(MORI,SIGE);for(const [x0,x1,z0,z1,n] of [[-13,-2.2,-13,-9.5,16],[1.4,12,-15,-11,16],[-7,4,-22,-18,16],[-15,15,-27,-23,18]])for(let i=0;i<n;i++)MORI.add(place(zoki(rr(2.1,3.2)),x0+(x1-x0)*(i+.5)/n+rr(-.3,.3),0,rr(z0,z1)));
 for(const [x,z,w] of [[-3.1,-4.2,3],[2.9,-4.8,4],[-.9,-6.6,5],[4.6,-7.4,4],[-5.2,-6.8,4],[1.9,-8.4,4]])for(let i=0;i<w*2;i++){const a=i/(w*2)*6.28,q=mesh(sph(.38,6,5),M(['#4f8a38','#5a9640','#467c34'][i%3]),x+Math.cos(a)*w*.2+rr(-.1,.1),.22+(i%2)*.24,z+Math.sin(a)*.35);q.scale.set(1.1,.9,.9);SIGE.add(q);}
 const cams={base:[0,1.1,-1.6,.35,1.2,6.3],ri:''')
R("vis(HG,k==='sika');vis(sE,e);","vis(HG,k==='sika');vis(MORI,k!=='ri'&&k!=='tal');vis(SIGE,k==='base');vis(sE,e);")
# ---- たおれた人を、地面につける
for a,b in [("place(q,.28,.15,.8,-.45,1.42);q.rotation.order='YXZ';q.rotation.x=-1.25;","place(q,.28,.045,.8,-.45,1.42);q.rotation.order='YXZ';q.rotation.x=-1.55;q.scale.z*=.7;"),
 ("place(q,-.15,.16,1.0,.5,1.4);q.rotation.order='YXZ';q.rotation.x=-1.22;","place(q,-.15,.045,1.0,.5,1.4);q.rotation.order='YXZ';q.rotation.x=-1.55;q.scale.z*=.7;"),
 ("place(q,-.25,.16,.95,.35,1.4);q.rotation.order='YXZ';q.rotation.x=-1.05;","place(q,-.25,.045,.95,.35,1.4);q.rotation.order='YXZ';q.rotation.x=-1.55;q.scale.z*=.7;"),
 ("place(q,-.15,.16,1.0,.5,1.4);q.rotation.order='YXZ';q.rotation.x=-1.24;","place(q,-.15,.045,1.0,.5,1.4);q.rotation.order='YXZ';q.rotation.x=-1.55;q.scale.z*=.7;"),
 ("place(q,-.1,.16,1.0,.45,1.4);q.rotation.order='YXZ';q.rotation.x=-1.15;","place(q,-.1,.045,1.0,.45,1.4);q.rotation.order='YXZ';q.rotation.x=-1.55;q.scale.z*=.7;")]:R(a,b)
R("P.ya.add(mesh(box(.9,.14,.6),M('#a83a3a'),-.5,.07,.05));","P.ya.add(mesh(box(1.0,.03,.8),M('#a83a3a'),-.5,.015,.2));")
open(p,'w').write(s)
