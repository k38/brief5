exec(open('chapters/lib.py').read())
# 人（jor/jos=男の服のジャンヌ。乗馬／立つ）
rep("const KN={","""const KN={
 jor:{c:'#3c4256',st:'#54483c',dk:'#332a24',hl:'bare',hr:'#3a2618',hs:'bob',w:'flag',sk:'#efc6a2'},jos:{c:'#3c4256',st:'#54483c',dk:'#332a24',hl:'bare',hr:'#3a2618',hs:'bob',w:'bare',sk:'#efc6a2'},
 bau:{c:'#8a6a2a',c2:'#3a3a3e',hl:'bare',hr:'#5a4a3a',hs:'bowl',be:1,w:'bare'},met:{c:'#4a6a4a',st:'#5a5248',dk:'#3a342c',hl:'bare',hr:'#6a4a2a',hs:'bowl',w:'flag'},mes:{c:'#4a6a4a',st:'#5a5248',dk:'#3a342c',hl:'bare',hr:'#6a4a2a',hs:'bowl',w:'bare'},
 pou:{c:'#6a4a5a',st:'#5a5248',dk:'#3a342c',hl:'bare',hr:'#3a2a1e',hs:'bowl',be:1,w:'flag'},pos:{c:'#6a4a5a',st:'#5a5248',dk:'#3a342c',hl:'bare',hr:'#3a2a1e',hs:'bowl',be:1,w:'bare'},
 col:{c:'#2f5a8a',st:'#5a5248',dk:'#3a342c',hl:'bare',hr:'#a8783a',hs:'bowl',w:'flag'},jug:{c:'#6a5a44',st:'#5a5248',dk:'#3a342c',hl:'bac',w:'flag'},""")
rep("const ON={","const ON={roy:{c:'#8a5a3a',ap:1,zu:'#e8d8b0'},")
rep("const HT_={","const HT_={lax:{c:'#5a7a5a',h:'#5a4a38',hood:'#8a6a3a'},")
i=s.index(" jeannette:svgP(");j=s.index("\n",i);l=s[i:j]
s=s[:i]+l.replace("kamiU('#3a2618','long')","kamiU('#5c3c26','long')").replace("kamiS('#3a2618')","kamiS('#5c3c26','bob')")+s[j:]
s=s.replace(" jeanne:svgP("," jeanne:svgP(")
# 地図
bef(" const labels=[",""" R.orl=grp(flagM(1.6,48.55,'en',2.0),flagM(2.35,46.7,'fr',2.0),pinM(...PA,'#c62a24'));R.orl.add(hring(1.9,47.9,'#ffd25a',.7));
 R.tabi=grp(route([[5.66,48.6],[5.17,48.4],[4.79,48.15],[4.2,47.95],[3.57,47.8]],bur(),.055),route([[3.57,47.8],[3.1,47.68],[2.63,47.69],[1.9,47.4],[1.2,47.2],[.7,47.15],[.26,47.17]],bur(),.055));R.tabi.add(hring(5.66,48.6,'#ffffff',.5),hring(3.57,47.8,'#ff5a3c',.5),hring(.24,47.17,'#ffd25a',.6));
""")
bef("L('ドンレミ',5.95,48.46","L('オルレアン',1.9,47.55,'big',.3,'orl'),L('イングランド軍',1.1,48.75,'pv',.3,'orl'),L('王太子の土地',2.0,46.2,'hl',.3,'orl'),L('パリ',2.35,49.12,'hl',.3,'orl|tabi'),L('ロワール川',3.4,46.6,'',.2,'orl|tabi'),L('ヴォークルール',5.2,48.85,'hl',.2,'tabi'),L('オーセール',3.6,48.05,'pv',.2,'tabi'),L('ジアン',2.6,47.42,'',.2,'tabi'),L('シノン',.5,46.88,'big',.2,'tabi'),")
rep("meuse:cm(5.6,48.35,7.2,4.2),","meuse:cm(5.6,48.35,7.2,4.2),orl:cm(2.0,47.2,19,10),tabi:cm(2.9,46.8,32,13.5),")
rep("domr:'two',futatsu:","domr:'two',orl:'f22',tabi:'f22',futatsu:")
# 場面
bef("function scVoid()","""/* ヴォークルールの城の前。haru=春の最初の訪問 fuyu=冬 machi=町の人 kado=夕ぐれの出発 */
function scVau(){seed=771;const g=new THREE.Group();const sH=sky('#6ab0e8','#f4f0dc','#8aa060'),sF=sky('#6a7c94','#dce4ec','#9aa4ac'),sK=sky('#34406e','#f0a070','#6a6a70');g.add(sH,sF,sK);const sun=dayL(g),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#94a86a');const sn=mesh(new THREE.PlaneGeometry(160,160).rotateX(-Math.PI/2),M('#e6edf4'),0,.012,-20,false);sn.receiveShadow=true;g.add(sn);
 g.add(mesh(box(1.6,.02,16),M('#a89a7c'),0,.016,-3.5,false));g.add(place(joumon(2.7),0,0,-7.6,0,1.35));for(const s of [-1,1]){for(let i=0;i<4;i++)g.add(place(jouheki(2,2.0),s*(2.6+i*2),0,-7.8));g.add(place(maruto(3.1,.62,'#5a6078'),s*5.4,0,-7.6));}g.add(place(kyokai(),-2.6,.6,-11.5,0,1.9));g.add(place(mati(1),-3.0,0,-2.9,.7,1.8));g.add(place(mati(2),3.05,0,-3.4,-.7,1.8));g.add(place(mati(0),4.2,0,-1.0,-1.0,1.8));for(let i=0;i<14;i++)g.add(place(pine(rr(1.6,2.4)),(i%2?1:-1)*rr(6.5,13),0,rr(-16,-2)));okaRow(g,6,-56,-48,-36,36,'#98a8a8');
 const P=PH(g,['haru','fuyu','machi','kado']);
 put(P.haru,'jg',-.28,.85,HL-.65,1.3);put(P.haru,'lax',-.95,.4,HL-.4,1.44);put(P.haru,'bau',.62,.65,HR+.5,1.5);put(P.haru,'jug',1.25,-.3,HR+.4,1.44);put(P.haru,'esh',-.2,-1.6,Math.PI,1.42);P.haru.remove(P.haru.children[4]);put(P.haru,'ash',.3,-1.3,Math.PI+.2,1.42);
 put(P.fuyu,'jg',-.4,.85,HL-.55,1.34);put(P.fuyu,'mes',.45,.75,HR+.5,1.46);put(P.fuyu,'pos',1.2,-.1,HR+.4,1.46);put(P.fuyu,'w2',-1.3,-.6,HL-.6,1.36);
 put(P.machi,'jos',-.1,.85,Math.PI-.25,1.36);put(P.machi,'roy',-.85,.5,HL-.35,1.38);put(P.machi,'lax',.7,.55,HR+.5,1.44);for(const [k,x,z,r] of [['h4',-1.35,-.4,HL-.5],['w3',1.35,-.3,HR+.5],['h3',.55,-1.2,Math.PI+.3],['w1',-.5,-1.3,Math.PI-.3]])put(P.machi,k,x,z,r,1.4);{const h=horse('dun',1);place(h,1.05,0,-1.0,2.3,1.35);P.machi.add(h);}
 const K=[];for(const [k,c,x,z] of [['jor','dun',-.15,.35],['met','bay',.85,-.5],['pou','black',-1.0,-.6],['col','chest',.2,-1.5],['jug','grey',1.4,-1.9],['jug','bay',-1.3,-2.1]]){const r=rider(k,c,{deco:k==='jor'});place(r,x,0,z,Math.PI-.3,k==='jor'?1.42:1.4);r.userData.b=rnd()*6;P.kado.add(r);K.push(r);}put(P.kado,'bau',.75,.95,HR+.75,1.48);const T=[];for(const x of [-1.5,1.6]){const t=torch();place(t,x,1.1,-3.2,0,1.5);P.kado.add(t);const l=glowL(P.kado,x,1.4,-2.8,1.3,6);T.push([t,l]);}{const l=new THREE.PointLight('#ffd8b8',.55,9);l.position.set(-.4,2.2,4.4);P.kado.add(l);}
 const sf=petals(g,120,'#ffffff',6),SN=g.children[g.children.length-1];
 const cams={base:[0,.9,-.4,-.35,.95,5.7],haru:[0,.9,-.4,-.35,.95,5.7],fuyu:[0,.9,-.3,.35,.85,5.5],machi:[0,.9,-.4,.3,.95,5.8],kado:[0,.95,-.4,-.3,.85,5.9]};return scRet({g,fog:['#eef0de',18,80],cams,on(v){const k=P[v]?v:'haru';for(const q in P)vis(P[q],q===k);const h=k==='haru',d=k==='kado';vis(sH,h);vis(sF,!h&&!d);vis(sK,d);vis(sn,!h);vis(SN,k==='fuyu');sun.intensity=h?.85:d?.4:.6;sun.color.set(d?'#ff9a68':h?'#fff2d6':'#e8f0ff');hemi.intensity=d?.45:.62;const f=h?'#eef0de':d?'#c89080':'#dce4ec';this.fog=[f,16,70];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){if(SN.visible)sf(t);if(P.kado.visible){K.forEach(r=>gallop(r.userData.h,t*2+r.userData.b,.12));T.forEach(([q,l],i)=>{q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i));l.intensity=1.1+.2*Math.sin(t*9+i);});}}});}
/* 町の家の中：いろりと糸車。base=おかみさんと sisai=司祭がしらべる */
function scHeya(){seed=781;const g=new THREE.Group();g.add(sky('#1a1410','#2c2018','#140e0a'));lights(g,{hs:'#e8d8c0',hg:'#5a4430',hi:.58,sc:'#ffe0b0',si:.55,sp:[-5,7,6],sr:7});flatGround(g,'#7a5c3e');for(let i=0;i<14;i++)g.add(mesh(box(8,.012,.03),M('#5e452e'),0,.006,3-i*.5,false));g.add(mesh(box(8,3.4,.2),M('#d8c6a0'),0,1.7,-2.6));for(const x of [-2,-.7,.7,2])g.add(mesh(box(.14,3.4,.08),M('#5a3e26'),x,1.7,-2.47));for(const y of [.9,2.3])g.add(mesh(box(8,.12,.08),M('#5a3e26'),0,y,-2.46));for(const s of [-1,1])g.add(mesh(box(.2,3.4,7),M('#cdb98f'),s*2.4,1.7,0));for(let i=0;i<5;i++)g.add(mesh(box(5,.16,.16),M('#4a3220'),0,2.9,-2+i*1.1));
 g.add(mesh(box(1.3,1.5,.5),M('#8a8274'),1.25,.75,-2.3));g.add(mesh(box(.9,.8,.1),M('#1c1614'),1.25,.45,-2.02));const f=fire(.62);f.position.set(1.25,.12,-1.95);g.add(f);const L=glowL(g,1.2,.8,-1.4,1.7,7);const w=mesh(box(.6,.6,.04),BM('#dce8f4'),-1.3,1.6,-2.45,false);g.add(w);g.add(mesh(box(.04,.6,.06),M('#5a3e26'),-1.3,1.6,-2.43));g.add(mesh(box(.6,.04,.06),M('#5a3e26'),-1.3,1.6,-2.43));
 const it=(P,x,z,r)=>{const q=new THREE.Group();const t=mesh(new THREE.TorusGeometry(.26,.022,5,18),M('#6a4426'),0,.42,0);q.add(t);for(let i=0;i<4;i++)bx(q,.018,.5,.018,'#6a4426',0,.42,0,0,0,i*Math.PI/4);bx(q,.7,.04,.14,'#8a6238',.1,.16,0);for(const u of [-.2,.4])bx(q,.03,.18,.03,'#6a4426',u,.08,0);bx(q,.03,.4,.03,'#6a4426',.42,.34,0);sp(q,.07,'#f4efe2',.42,.58,0,1,1.4,1);place(q,x,0,z,r,1.25);P.add(q);};
 const P=PH(g,['base','sisai']);it(P.base,-.15,.2,.2);it(P.sisai,-1.35,-1.1,.5);put(P.base,'jg',-.65,.75,HL-.5,1.34);put(P.base,'roy',.6,.6,HR+.55,1.38);put(P.sisai,'jg',-.4,.85,HL-.35,1.34);put(P.sisai,'p1',.42,.75,HR+.35,1.46);put(P.sisai,'bau',1.05,-.2,HR+.5,1.48);put(P.sisai,'roy',-1.15,-.2,HL-.6,1.38);
 const cams={base:[0,.85,-.4,-.3,.8,5.3],sisai:[0,.85,-.3,.3,.8,5.3]};return scRet({g,fog:['#2a2018',10,30],cams,on(v){const s=v==='sisai';vis(P.sisai,s);vis(P.base,!s);},update(t){f.scale.y=.62*(1.1+.25*Math.sin(t*9));L.intensity=1.6+.2*Math.sin(t*8);}});}
/* 夜の旅。base=川ぞいを進む yasumi=たき火なしの休み */
function scTabi(){seed=791;const g=new THREE.Group();const sN=sky('#0c1226','#2a3a5c','#0c1016');stars(sN);g.add(sN);moonM(g,-12,24,-70,3);lights(g,{hs:'#8aa0d0',hg:'#34403c',hi:.8,sc:'#c0ccff',si:.8,sp:[-6,9,-2],sr:9});flatGround(g,'#3c4a3c');{const l=new THREE.PointLight('#dce4ff',1.0,10);l.position.set(-.3,2.4,4.6);g.add(l);}const w=water(90,3.4,'#3a5474');w.position.set(0,.03,-3.6);g.add(w);g.add(mesh(box(40,.02,1.6),M('#57584a'),0,.006,.2,false));WD=['#26382e','#2c4032'];for(let i=0;i<40;i++)g.add(place(rnd()<.4?pine(rr(1.7,2.6)):zoki(rr(1.6,2.6)),rr(-14,14),0,rr(-14,-5.8)));WD=WD_N;for(let i=0;i<6;i++)g.add(place(rock(rr(.5,1),'#5a6068'),rr(-5,5),0,rr(-1.9,-1.2)));
 const P=PH(g,['base','yasumi']);const K=[];for(const [k,c,x,z] of [['col','chest',1.55,.1],['jor','dun',.15,.4],['met','bay',-1.15,.15],['pou','black',.85,-.95],['jug','grey',-.55,-1.05],['jug','bay',-2.3,-.6]]){const r=rider(k,c,{});place(r,x,0,z,HL,1.42);r.userData.b=rnd()*6;P.base.add(r);K.push(r);}
 put(P.yasumi,'jos',-.35,.8,HL-.5,1.38);put(P.yasumi,'mes',.5,.75,HR+.5,1.46);put(P.yasumi,'pos',1.2,-.1,HR+.5,1.46);for(const [c,x,z,r] of [['dun',-1.1,-.9,2.2],['bay',.3,-1.5,3.6]]){const h=horse(c);place(h,x,0,z,r,1.4);P.yasumi.add(h);}
 const cams={base:[0,.95,-.5,-.4,.95,5.9],yasumi:[0,.85,-.3,-.3,.8,5.4]};return scRet({g,fog:['#1c2840',10,46],cams,on(v){const y=v==='yasumi';vis(P.yasumi,y);vis(P.base,!y);},update(t){if(P.base.visible)K.forEach(r=>gallop(r.userData.h,t*4.5+r.userData.b,.4));}});}
""")
rep("michi:scMichi,","michi:scMichi,vau:scVau,heya:scHeya,tabi:scTabi,")
# 立ち絵
bef(" louis:svgP(",""" jeanne_o:svgP(kamiU('#5c3c26','bob')+kao('#f2cba8',22,28)+humei('#3c4256','#5a4a3a')+kamiS('#5c3c26','bob')+mayu(1,2.2,'#4a2f1c')+me2('#4a6a8a',76,1.2)+hana(80)+kuti(1,94)),
 laxart:svgP(kao('#daa680',24,30)+humei('#5a7a5a','#8a6a3a')+`<path d="M40 80 C34 40 52 26 70 26 C88 26 106 40 100 80 L96 70 C94 54 84 48 70 48 C56 48 46 54 44 70Z" fill="#8a6a3a"/><path d="M38 78 C36 100 44 116 54 118 L50 98 L44 76Z M102 78 C104 100 96 116 86 118 L90 98 L96 76Z" fill="#7a5c30"/>`+mayu(3,3,'#6a4a2a')+me(76,1)+hana()+kuti(0)),
 baudri:svgP(kao('#dba67e',27,31)+ita('#8a6a2a','#3a3a3e')+kamiS('#5a4a3a','bowl')+mayu(-2,3.6,'#4a3a2a')+me(75,.85)+hana()+siwa+kuti(2)+hige('#5a4a3a',3)),
 royer:svgP(`<path d="M32 130 C26 76 36 32 70 30 C104 32 114 76 108 130Z" fill="#e8d8b0"/>`+kao('#ecbc94',24,29)+humei('#8a5a3a','#f0e8d8')+`<path d="M44 74 C42 44 56 38 70 38 C84 38 98 44 96 74 C92 56 82 50 70 50 C58 50 48 56 44 74Z" fill="#e8d8b0"/><path d="M50 60 C54 50 62 47 70 47 C78 47 86 50 90 60 C82 54 58 54 50 60Z" fill="#8a5a34"/>`+mayu(1,2.4,'#7a4a2a')+me(76,1.05)+hana(79)+kuti(3,95)),
 metz:svgP(kamiU('#6a4a2a','')+kao('#e4b48c',24,30)+humei('#4a6a4a','#8a7a5a')+kamiS('#6a4a2a','bowl')+mayu(1,3,'#4a3420')+me2('#4a6a4a',75,1.05)+hana()+kuti(2)),
 poul:svgP(kao('#dcaa82',25,31)+humei('#6a4a5a','#8a7a6a')+kamiS('#3a2a1e','bowl')+mayu(1,3.2,'#2a1c12')+me(75,.9)+hana()+siwa+kuti(0)+hige('#3a2a1e',2)),
 sisai:svgP(kao('#e2b48e',24,31)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#2e2a2c"/><path d="M54 113 Q70 126 86 113 L86 106 Q70 116 54 106Z" fill="#f4efe2"/><path d="M58 122 V170 M82 122 V170" stroke="#d9b04a" stroke-width="5"/>`+`<path d="M44 68 C40 46 48 40 54 42 C60 48 80 48 86 42 C92 40 100 46 96 68 C94 58 90 56 86 56 C76 60 64 60 54 56 C50 56 46 58 44 68Z" fill="#6a5a4a"/>`+mayu(0,2.8,'#5a4a3a')+me(75,.8)+hana()+siwa+kuti(-1)),
""")
rep("jeannette:'ジャンヌ',","jeannette:'ジャンヌ',jeanne_o:'ジャンヌ',laxart:'ラクサール',baudri:'ボードリクール',royer:'おかみさん',metz:'ジャン・ド・メス',poul:'ベルトラン',sisai:'司祭',")
# 記録
yomi("守備隊:しゅびたい 隊長:たいちょう 親せき:しんせき 司祭:しさい 悪魔:あくま 馬:うま 剣:けん 旅:たび 服:ふく 宿:やど 案内:あんない")
rep("['位','庭',","['位','馬','剣','旅','服','宿','庭',")
people(""" laxart:{n:'ラクサール',y:'Durand Laxart',k:'ジャンヌの親せき',t:'ジャンヌは「おじさん」とよんでいたが、じっさいは、いとこの夫だったという。ジャンヌをヴォークルールへつれて行き、のちには馬を買うお金も出した。',ch:4,col:BL},
 baudri:{n:'ボードリクール',y:'Robert de Baudricourt',k:'ヴォークルールの守備隊長',t:'まわりが敵ばかりの中で、王太子の町を守りつづけた軍人。はじめはジャンヌを相手にしなかったが、3度めにようやくみとめた。',ch:4,col:BL},
 royer:{n:'おかみさん',y:'Catherine Le Royer',k:'ジャンヌをとめた家の人',t:'名前はカトリーヌ・ル・ロワイエ。ジャンヌは数週間この家にとまり、いっしょに糸をつむいだ。',ch:4,col:BL},
 metz:{n:'ジャン・ド・メス',y:'Jean de Metz',k:'守備隊の騎士見習い',t:'町でジャンヌの話を聞き、王太子の所までつれて行くと約束した。のちに、旅のようすをくわしく語っている。',ch:4,col:BL},
 poul:{n:'ベルトラン',y:'Bertrand de Poulengy',k:'ジャン・ド・メスの仲間',t:'ジャンヌが最初に来た日も、その場にいた。ジャン・ド・メスとともに、旅を守った。',ch:4,col:BL}""")
chart(""" {h:730,nodes:{laxart:[70,70],baudri:[285,70],jeannette:[180,240],royer:[70,410],metz:[285,410],dauphin:[180,640],poul:[285,565]},rels:[
  {a:'laxart',b:'jeannette',l:'親せき',ev:'vau1',t:'ジャンヌのたのみを聞き、ヴォークルールまでつれて行った。'},
  {a:'jeannette',b:'baudri',l:'3度たのむ',ev:'vau2',t:'2度ことわられても、ジャンヌはあきらめなかった。'},
  {a:'royer',b:'jeannette',l:'家にとめる',ev:'vau2',t:'「まじめで、よくはたらく子だった」と、のちに語っている。'},
  {a:'jeannette',b:'metz',l:'守って旅をする',ev:'kadode',t:'ジャン・ド・メスは、手と手を合わせて、王太子の所へつれて行くと約束したという。'},
  {a:'metz',b:'poul',l:'仲間',ev:'kadode',t:'2人は、旅の費用も出し合った。'},
  {a:'jeannette',b:'dauphin',m:.44,l:'会いに行く',ev:'kadode',t:'王太子のいるシノンの城まで、およそ600キロ。'}]}""")
events(""" {id:'vau1',ch:4,y:'1428年 5月',n:'最初のヴォークルール',img:'vau:haru',t:'ジャンヌは親せきのラクサールとともに守備隊長をたずね、王太子の所へ送ってほしいとたのんだ。隊長は相手にせず、家へ帰すように言った。'},
 {id:'vau2',ch:4,y:'1429年 1〜2月',n:'あきらめないジャンヌ',img:'vau:fuyu',t:'ジャンヌはふたたび町へ行き、数週間とどまった。町の人や守備隊の中に、味方が少しずつふえていった。'},
 {id:'otoko',ch:4,y:'1429年 2月',n:'男の服を着る',img:'vau:machi',t:'旅の安全のため、ジャンヌは男の服を着て、髪も短くした。これはのちに、裁判で大きな問題にされることになる。'},
 {id:'kadode',ch:4,y:'1429年 2月下旬',n:'シノンへの旅',img:'tabi',t:'ジャンヌと6人の男たちは、敵の土地を11日間で通りぬけた。出発の日は、2月13日とも、22日ごろともいわれる。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH4=[
 {bg:'map:meuse',tag:['1428年 5月','ムーズ川のほとり'],t:'話は、村からにげる2か月前にもどる。ジャンヌは、村を出て、親せきのラクサールの家へ行っていた。そして、だれにも言えなかったことを、うち明けたのである。'},
 {bg:'vau:haru',tag:['1428年 5月','ヴォークルールの城'],pp:['laxart'],sp:'laxart',t:'ジャンヌ、本気なのか。隊長さまに「王太子の所へ行かせてくれ」なんて……。わらわれるだけだぞ。'},
 {bg:'vau:haru',sp:'jeannette',right:1,t:'お願い、おじさん。わたしが行かなくちゃいけないの。'},
 {bg:'vau:haru',ev:'vau1',pp:['baudri'],trio:['baudri'],t:'ヴォークルールは、このあたりにのこった、王太子の数少ない味方の町だ。守備隊長のボードリクールは、戦いにあけくれてきた、荒っぽい軍人だった。'},
 {bg:'vau:haru',sp:'jeannette',t:'神さまのお使いで来ました。わたしを、王太子さまの所へ送ってください。フランスを助けに行くんです。'},
 {bg:'vau:haru',sp:'baudri',right:1,t:'わっはっは！ おい、この娘に平手打ちでもくれてやって、父親の所へつれて帰れ！'},
 {bg:'vau:haru',t:'ジャンヌは、村へ帰るしかなかった。軍に追われ、焼けた村を見たのは、そのすぐあとのことである。'},
 {bg:'map:orl',tag:['1428年 秋','オルレアン'],t:'その秋、フランスに、さらに悪い知らせがかけめぐった。イングランド軍が、ロワール川の町オルレアンをかこんだのだ。ここをやぶられたら、王太子の土地へ、一気に攻めこまれてしまう。'},
 {bg:'vau:fuyu',tag:['1429年 1月','ヴォークルールの町'],t:'雪のふる1月。ジャンヌは、またヴォークルールの町に立っていた。父と母には、本当のことを言えないまま、村を出てきた。'},
 {bg:'heya',tag:['1429年 1月','町のある家'],ev:'vau2',pp:['royer'],t:'隊長は、やはりジャンヌを相手にしない。それでもジャンヌは帰らなかった。知り合いの家にとめてもらい、糸をつむぎながら、待ちつづけた。'},
 {bg:'heya',sp:'royer',right:1,t:'この子は、よくはたらくし、毎日、教会へも行く。うそをつくような子じゃないよ。町の人も、みんなうわさしてる。'},
 {bg:'vau:fuyu',tag:['1429年 1月','ヴォークルールの町'],pp:['metz','poul'],sp:'metz',right:1,t:'娘さん、ここで何をしているんだ？ 王太子は国を追われ、おれたちはイングランド人にされてしまう。もう、どうにもならんさ。'},
 {bg:'vau:fuyu',sp:'jeannette',t:'いいえ、わたしが行きます。足がすりへって、ひざで歩くことになっても！ ……本当は、お母さんのそばで糸をつむいでいたい。でも、行かなくちゃ。'},
 {bg:'vau:fuyu',sp:'metz',right:1,t:'……わかった。おれが、あなたを王太子の所へつれて行く。それで、いつ出発したい？'},
 {bg:'vau:fuyu',sp:'jeannette',t:'あしたより、きょう。あとでより、いま！'},
 {bg:'heya:sisai',tag:['1429年 2月','町のある家'],t:'ボードリクールも、気になりはじめた。そこで、司祭をつれてやって来て、ジャンヌに悪魔がついていないかを調べさせた。そんなことを、本気で心配する時代だった。'},
 {bg:'heya:sisai',sp:'baudri',right:1,t:'悪魔ではない、か。……オルレアンはもうあぶない。ほかに打つ手もない。だめでもともとだ、王太子に会わせてみるか。'},
 {work:'sitaku'},
 {bg:'vau:machi',tag:['1429年 2月','ヴォークルールの町'],ev:'otoko',pp:['jeanne_o'],t:'町の人びとが、お金を出し合って、黒っぽい上着、ズボン、長ぐつをそろえてくれた。ラクサールは、馬を買ってくれた。ジャンヌは、長い髪もばっさり切った。'},
 {bg:'vau:machi',sp:'royer',t:'よくにあうよ。……でも、道は敵だらけだ。こわくはないのかい？'},
 {bg:'vau:machi',sp:'jeanne_o',right:1,t:'こわくありません。わたしは、このために生まれてきたんですから。'},
 {bg:'vau:kado',tag:['1429年 2月下旬 夕方','ヴォークルールの城'],ev:'kadode',t:'夕ぐれの門の前に、7人が馬をならべた。ジャンヌ、ジャン・ド・メス、ベルトラン、道を知る王の使者、そして3人のおとも。ボードリクールは、一本の剣をジャンヌにわたした。'},
 {bg:'vau:kado',sp:'baudri',right:1,t:'行け！ あとは、なるようになれ！'},
 {bg:'map:tabi',tag:['1429年 2月下旬','ヴォークルールからシノンへ'],t:'王太子のいるシノンの城まで、およそ600キロ。しかも、道のりの前半は、ブルゴーニュ派の土地のまん中だ。'},
 {work:'tabiji'},
 {bg:'tabi',tag:['1429年 2月下旬','敵の土地の夜道'],t:'つめたい川をわたり、林の中でねむり、7人は西へ急いだ。だれかに出会うたびに、息をひそめて通りすぎる。'},
 {bg:'tabi:yasumi',tag:['旅のとちゅう','オーセールの近く'],sp:'metz',right:1,t:'オーセールの大きな教会へ行きたい？ 敵の町だぞ。見つかったら、どうする！'},
 {bg:'tabi:yasumi',sp:'jeanne_o',t:'お祈りができれば、きっとうまくいきます。だいじょうぶ、神さまが道をあけてくださるから。'},
 {bg:'tabi:yasumi',sp:'poul',right:1,t:'……はじめは、おれたちも半分うたがっていた。だが、この子は一度も弱音をはかない。見ていると、こちらまで勇気が出てくるんだ。'},
 {bg:'map:tabi',tag:['1429年 3月はじめごろ','シノン'],hero:'jeanne_o',t:'ジャンヌは、本当に敵の町でミサに出て、だれにも気づかれずにもどってきた。そして出発から11日め。7人の前に、シノンの大きな城が見えてきた。'}
];
""")
bef("/* 上から見た野の図 */","""/* 人の小さい絵：c=服 k=かみ */
const HT2D=(x,y,c,k,dr,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})">${dr?`<path d="M-9 22 L-4 -2 h8 L9 22Z" fill="${c}"/>`:`<path d="M-5 -2 h10 l1 13 h-12z" fill="${c}"/><path d="M-5 11 h4 v11 h-4z M1 11 h4 v11 h-4z" fill="#3a322c"/>`}<circle cy="-8" r="5.4" fill="#f2cba8"/><path d="M-6 -7 a6 6.4 0 0 1 12 0 ${dr?'v9 h-2.4 v-8 h-7.2 v8 h-2.4z':'v2 l-1.6 -3.4 h-8.8 l-1.6 3.4z'}" fill="${k}"/></g>`;
const YO2D=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#c8d4dc"/><rect y="56" width="100" height="14" fill="#e8eef2"/>${i}</svg>`;
WORKS.sitaku=async function(){const W=$('#wk');W.classList.add('on');const D='<div class="wkday">旅のしたく</div>';
 await wkAsk(D,'どんなすがたで行く？','11日もかけて、敵の土地を馬で通りぬける。とちゅうには、兵士もどろぼうもいる。野宿もしなければならない。',[
  {k:'aka',n:'いつもの赤い服のまま行く',svg:YO2D(HT2D(50,34,'#c8402e','#3a2618',1,1.2))},
  {k:'yoroi',n:'ぴかぴかのよろいと旗で、堂々と行く',svg:YO2D(HT2D(46,34,'#c4ccd4','#b4bcc4',0,1.2)+'<path d="M68 60 V8 M68 9 h20 v14 h-20z" stroke="#5a3a22" stroke-width="2" fill="#f6f3ea"/>')},
  {k:'ok',n:'男の人の服を着て、髪も短くする',svg:YO2D(HT2D(50,34,'#3c4256','#3a2618',0,1.2))}],
  {aka:'長いスカートでは、馬にうまく乗れない。それに、若い娘がいると知れたら、あぶない目にあうかもしれない。',yoroi:'「ここに敵がいます」と、教えて歩くようなものだ。'});
 await wkOk(D,'これなら目立たない！','馬に乗りやすく、遠くから見れば、ただの若い使用人に見える。身を守るための知恵だった。');W.classList.remove('on');};
WORKS.tabiji=async function(){const W=$('#wk');W.classList.add('on');const D='<div class="wkday">シノンへの旅</div>';const Y2=(n,i)=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="${n?'#1c2840':'#a8cfe6'}"/><rect y="46" width="100" height="24" fill="${n?'#34443a':'#8aa858'}"/>${i}</svg>`;
 await wkAsk(D,'いつ、どこを通る？','大きな町や街道には、ブルゴーニュ派の兵がいる。こちらは、たった7人だ。',[
  {k:'hiru',n:'明るい昼に、大きな街道をまっすぐ',svg:Y2(0,'<circle cx="82" cy="14" r="8" fill="#ffe27a"/><path d="M40 70 L48 46 h6 L66 70Z" fill="#d8c8a0"/>'+KS2D(60,60,.9))},
  {k:'ok',n:'おもに夜、町をさけて裏道を',svg:Y2(1,'<path d="M84 8 a9 9 0 1 0 6 15 a8 8 0 0 1 -6 -15z" fill="#f4ecc8"/><circle cx="22" cy="42" r="12" fill="#26382e"/><circle cx="42" cy="40" r="10" fill="#2c4032"/>'+KS2D(70,60,.9))},
  {k:'kari',n:'村ごとに立ちよって、道をたずねる',svg:Y2(0,'<rect x="18" y="32" width="22" height="16" fill="#d8c8a4"/><path d="M14 33 L29 20 L44 33Z" fill="#a88a4a"/><text x="54" y="34" font-size="18" fill="#c8281e">？</text>'+KS2D(74,60,.8))}],
  {hiru:'街道には見はりがいる。すぐに止められ、つかまってしまうだろう。',kari:'たくさんの人に顔を見せれば、うわさは馬より速く広まる。'});
 await wkOk(D,'夜にまぎれて！','昼は林や教会で休み、暗くなったら馬を出す。王の使者は、こういう裏道をよく知っていた。');
 await wkAsk(D,'川が、行く手をふさぐ！','冬の雨で、川の水がふえている。橋はあるが、敵の兵が火をたいて見はっている。',[
  {k:'hasi',n:'いっせいに、橋をかけぬける',svg:Y2(1,'<rect y="46" width="100" height="24" fill="#3a5474"/><rect y="42" width="100" height="6" fill="#7a5c3a"/><path d="M70 42 q6 -16 12 0z" fill="#ff9a3c"/>'+KS2D(30,42,.8))},
  {k:'ok',n:'上流へ回って、浅い所をさがす',svg:Y2(1,'<path d="M0 50 h100 v14 h-100z" fill="#3a5474"/><path d="M30 57 h40" stroke="#8ab0d0" stroke-width="3" stroke-dasharray="4 4"/>'+KS2D(50,58,.9))},
  {k:'matu',n:'水がへるまで、何日も待つ',svg:Y2(1,'<path d="M0 50 h100 v14 h-100z" fill="#3a5474"/>'+HT2D(30,32,'#3c4256','#3a2618',0,.8)+'<text x="52" y="34" font-size="16" fill="#fff">zzz</text>')}],
  {hasi:'見はりに知らせられたら、国じゅうの兵が追ってくる。',matu:'食べ物がへり、見つかるおそれもふえる。オルレアンにも、時間がない。'});
 await wkOk(D,'わたれた！','馬の腹まで水につかりながら、向こう岸へ。体はこおりつくほど冷えたが、追ってくる者はいなかった。');W.classList.remove('on');};
""")
chapter("next:'つぎの章：ヴォークルール","""{short:'第4章',sub:'第4章',name:'ヴォークルール',year:'1428年 5月〜1429年 3月ごろ',pre:CH4,battle:null,
  did:'ジャンヌは、守備隊長に何度ことわられてもあきらめず、町の人を味方につけた。男の服を着て、6人の仲間と敵の土地をぬけ、王太子のいるシノンへたどり着いた。',
  learn:'ジャンヌには、身分もお金も、兵もなかった。それでも道が開けたのは、そばで見ていたふつうの人たちが、この子なら信じられると思い、少しずつ力をかしたからだった。',
  next:'つぎの章：シノンの城（準備中）'}""")
save()
