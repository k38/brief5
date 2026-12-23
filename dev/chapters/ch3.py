exec(open('chapters/lib.py').read())
# 人
rep("const ON={","const ON={jg:{c:'#c8402e',c2:'#b83626',hr:'#3a2618'},rom:{c:'#4a6a8a',ap:1,zu:'#b8c8dc'},hau:{c:'#d8a040',hr:'#a8743a'},men:{c:'#6a9a6a',hr:'#5a3a22'},")
rep("const HT_={","const HT_={jac:{c:'#6a5a48',h:'#48403a',hr:'#5a4632',be:1},")
# 地図
aft("R.domr.add(hring(5.67,48.44,'#ffd25a',.9));","\n R.meuse=grp(pinM(5.66,48.6,'#2f5ab8'),pinM(5.69,48.3,'#f4f0e6'));R.meuse.add(hring(5.67,48.44,'#ffd25a',.3));\n R.neuf=grp(route([[5.67,48.46],[5.72,48.4],[5.7,48.32]],new THREE.MeshPhongMaterial({color:'#7fb2ff',emissive:'#1f4a9a',depthTest:false,transparent:true}),.03));R.neuf.add(hring(5.67,48.48,'#ff5a3c',.25),hring(5.69,48.29,'#ffd25a',.25));")
bef("L('ドンレミ',5.67,48.12,'big',.3,'domr')","L('ドンレミ',5.95,48.46,'big',.2,'meuse|neuf'),L('ヴォークルール',5.9,48.66,'hl',.2,'meuse'),L('ヌシャトー',5.95,48.26,'hl',.2,'meuse|neuf'),L('ムーズ川',5.38,48.72,'',.1,'meuse'),L('ブルゴーニュ派の軍',5.3,48.6,'pv',.2,'neuf'),")
rep("domr:cm(4.0,48.0,21,11),","domr:cm(4.0,48.0,21,11),meuse:cm(5.6,48.35,7.2,4.2),neuf:cm(5.6,48.3,6.2,3.8),")
# 場面：村
rep("PH(g,['base','pest','ko'])","PH(g,['base','pest','ko','uti','kane','yake'])")
bef(" const cams={base:[0,.85,-.5,-.4,.95,5.9],pest:",""" put(P.uti,'jac',.75,.55,HR+.5,1.46);put(P.uti,'rom',-.75,.6,HL-.55,1.38);put(P.uti,'jg',-.05,.85,Math.PI-.15,1.16);put(P.uti,'bo',.15,-.35,Math.PI+.3,1.24);for(const [x,z,r] of [[-1.55,.1,-1],[-1.3,-.7,2.2],[1.5,-.5,1.2]])put(P.uti,hituji(),x,z,r,1.3);{const s=new THREE.Group();cy(s,.016,.02,.62,'#6a4426',0,.31,0);sp(s,.07,'#f4efe2',0,.62,0,1,1.4,1);place(s,-.52,0,.78,0,1.1);P.uti.add(s);}
 const RN=[];for(const [k,x,z,r,c] of [['h1',-.75,.7,HL-.3,1.42],['w1',.3,.95,HL-.5,1.36],['h3',-1.3,-.4,HL-.2,1.42],['w3',.9,-.2,HL-.4,1.36],['bo',-.2,.0,HL-.3,1.16],['p1',.9,-2.2,HL-.6,1.4]])RN.push(put(P.kane,k,x,z,r,c));put(P.kane,usi(),-.2,-1.3,HL-.2,1.35);put(P.kane,hituji(),1.2,.6,HL,1.3);put(P.kane,hituji(),1.4,-.9,HL-.3,1.3);
 for(const [x,z,r] of [[-1.55,-1.0,.3],[1.45,-.9,-.4],[-2.4,-3.0,.1]]){const q=new THREE.Group();for(let i=0;i<7;i++)bx(q,.08,rr(.5,1.0),.08,'#241e1a',rr(-.55,.55),rr(.2,.4),rr(-.35,.35),rr(-.5,.5),0,rr(-.7,.7));bx(q,1.3,.08,.9,'#2e2824',0,.04,0);place(q,x,0,z,r,1.2);P.yake.add(q);}smoke(P.yake,-1.5,.7,-1.0,7,.8);smoke(P.yake,1.5,.7,-1.0,7,.8);
 put(P.yake,'jac',.7,.6,Math.PI+.5,1.46);put(P.yake,'rom',1.15,.15,Math.PI+.4,1.38);put(P.yake,'jg',-.35,.85,Math.PI-.3,1.3);put(P.yake,'hau',-1.0,.35,Math.PI-.5,1.28);
""")
rep("ko:[0,.7,-.2,-.35,.75,5.2]};return scRet({g,fog:['#eef0de',18,100],","ko:[0,.7,-.2,-.35,.75,5.2],uti:[0,.8,-.3,-.35,.85,5.5],kane:[0,.85,-.5,.4,.9,5.9],yake:[0,.85,-.5,.35,.95,5.8]};return scRet({g,fog:['#eef0de',18,100],")
rep("const d=k==='pest';vis(sG,d)","const d=k==='pest'||k==='kane'||k==='yake';vis(sG,d)")
rep("update(t){P.base.children.forEach((m,i)=>{m.rotation.z=Math.sin(t*1.1+i)*.012;});}","update(t){P.base.children.forEach((m,i)=>{m.rotation.z=Math.sin(t*1.1+i)*.012;});if(P.kane.visible)step(RN,t,9,.06);if(P.yake.visible)smokeTick(P.yake,t);}")
bef("function scVoid()","""/* 妖精の木：村はずれの大きなブナ */
function scKi(){seed=741;const g=new THREE.Group();g.add(sky('#6ab0e8','#f6f2dc','#8aa060'));dayL(g);flatGround(g,'#8fbc58');g.add(ground('#8fbc58',90,.25,40));for(let i=0;i<34;i++)g.add(place(zoki(rr(1.6,2.6)),(i%2?1:-1)*rr(4.5,14),0,rr(-24,-4)));okaRow(g,7,-56,-48,-38,38,'#8aa88a');kusa(g,50);
 const T=baked('buna',()=>{const q=new THREE.Group();cy(q,.2,.36,1.7,'#8a7a68',0,.85,0,0,0,.04,9);for(const [x,z,ry,l,rz] of [[.45,0,0,1.1,-.9],[-.45,.05,0,1.1,.95],[.1,.4,0,.9,-.2],[-.1,-.3,0,1,.2]])cy(q,.06,.12,l,'#8a7a68',x,1.75,z,z*1.4,0,rz,6);const cs=['#6aa03e','#5a9038','#7ab048'];for(let i=0;i<20;i++){const a=i*2.4,r=.35+(i%5)*.27;const m=mesh(new THREE.IcosahedronGeometry(1,0),M(cs[i%3]),Math.cos(a)*r,2.15+(i%4)*.26-r*.18,Math.sin(a)*r*.8);const k=.5-(i%3)*.06;m.scale.set(k,k*.7,k);q.add(m);}return q;});place(T,.2,0,-4.2,.3,1.35);g.add(T);
 /* 花かざり */const FL=new THREE.Group();for(const [x0,x1,y,z] of [[-1.35,.15,1.95,-3.1],[.25,1.75,2.0,-3.1]])for(let i=0;i<13;i++){const u=i/12;FL.add(mesh(sph(.05,5,4),M(['#ff8aa0','#ffe27a','#ffffff'][i%3]),x0+(x1-x0)*u,y-Math.sin(Math.PI*u)*.32,z,false));}g.add(FL);for(let i=0;i<50;i++)g.add(mesh(sph(.035,5,4),M(['#ff9ab0','#ffe88a','#ffffff'][i%3]),(i%2?1:-1)*rr(.7,4),.05,rr(-4,1.5),false));
 const a=put(g,'jg',-.42,.75,HL-.6,1.22),b=put(g,'hau',.45,.7,HR+.6,1.2),c=put(g,'men',.05,-.55,Math.PI,1.18),d=put(g,'bo',1.15,-.4,HR+.4,1.1);const w=water(1.3,.8,'#6ab0d0');w.position.set(-1.35,.03,-.9);g.add(w);for(let i=0;i<9;i++){const q=i/9*Math.PI*2;g.add(place(rock(.28,'#a8a498'),-1.35+Math.cos(q)*.7,0,-.9+Math.sin(q)*.46));}
 const cams={base:[0,1.0,-.7,-.35,1.0,6.0]};return scRet({g,fog:['#eef2dc',18,95],cams,update(t){[a,b,c,d].forEach((m,i)=>{m.rotation.z=Math.sin(t*2+i)*.03;});}});}
/* 父の庭：夏の昼。右に教会 */
function scNiwa(){seed=751;const g=new THREE.Group();g.add(sky('#5aa4e8','#fff6dc','#8aa060'));dayL(g,{sc:'#fff0c8',si:.9,sp:[7,9,1]});flatGround(g,'#8cb856');g.add(ground('#8cb856',90,.18,40));g.add(place(ie(2),-1.9,0,-3.0,.45,1.6));g.add(place(kyokai(),2.0,0,-6.0,-.3,1.7));for(let i=0;i<22;i++)g.add(place(zoki(rr(1.5,2.4)),(i%2?1:-1)*rr(5,14),0,rr(-22,-4)));okaRow(g,7,-56,-48,-38,38,'#8aa88a');
 for(let r=0;r<4;r++){g.add(mesh(box(2.6,.09,.34),M('#6a4e34'),.35,.02,-.5-r*.62,false));for(let i=0;i<8;i++){const k=r%2;const m=mesh(k?geo('ic1',()=>new THREE.IcosahedronGeometry(1,0)):cone(.09,.26,6),M(k?'#6ab04a':'#4f9a3e'),-.75+i*.32,.14,-.5-r*.62);if(k)m.scale.set(.12,.1,.12);g.add(m);}}
 for(let i=0;i<9;i++){g.add(mesh(box(.06,.5,.06),M('#8a6a44'),-1.6+i*.5,.25,-3.1));}for(const y of [.2,.4])g.add(mesh(box(4.1,.05,.03),M('#9a7a50'),.4,y,-3.08));
 const J=put(g,'jg',-.2,.75,HL-.45,1.3);{const b=new THREE.Group();cy(b,.13,.1,.12,'#b8904e',0,.06,0);for(let i=0;i<4;i++)sp(b,.045,'#6ab04a',Math.cos(i*1.6)*.05,.14,Math.sin(i*1.6)*.05);place(b,-.62,0,.85,0,1.4);g.add(b);}
 const R=[];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(.35+i*.06,7),new THREE.MeshBasicMaterial({color:'#fff4c0',transparent:true,opacity:.16,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));m.position.set(.9+i*.32,2.6,-2.6-i*.3);m.rotation.z=-.42-i*.03;g.add(m);R.push(m);}
 const cams={base:[.15,.95,-.6,-.35,.85,5.6]};return scRet({g,fog:['#f6f2dc',18,95],cams,update(t){R.forEach((m,i)=>{m.material.opacity=.13+.07*Math.sin(t*.9+i*1.3);});J.rotation.z=Math.sin(t*.8)*.01;}});}
/* 牛や羊をつれて、城壁の町へ（左から右へ） */
function scMichi(){seed=761;const g=new THREE.Group();g.add(sky('#6a94c0','#f2dcc0','#8a9a6a'));dayL(g,{sc:'#ffe0b8',sp:[-6,8,5]});flatGround(g,'#8aae56');g.add(mesh(box(40,.02,1.9),M('#b8a478'),0,.006,.45,false));const w=water(80,1.8,'#5a92b4');w.position.set(0,.03,-3.2);g.add(w);for(let i=0;i<24;i++)g.add(place(zoki(rr(1.4,2.4)),rr(-14,14),0,rr(-9,-4.6)));
 {const T=new THREE.Group();for(let i=0;i<5;i++)T.add(place(jouheki(2,1.5),-4+i*2,0,0));T.add(place(joumon(2.1),0,0,.1));for(const x of [-5,5])T.add(place(maruto(2.4,.5,'#6a5a5a'),x,0,0));T.add(place(kyokai(),-2,0,-2.6,0,1.6));for(let i=0;i<8;i++)T.add(place(mati(i%4),-4.4+i*1.2,.4,-1.8-(i%2),0,1.3));place(T,2.2,0,-15,-.12,1.15);g.add(T);}okaRow(g,6,-56,-50,-36,36,'#8a9a80');
 const W=[];for(const [k,x,z,c] of [['jac',1.2,.0,1.46],['rom',.72,.8,1.38],['jg',-.3,.95,1.28],['hau',-1.55,.35,1.26],['h3',2.0,.8,1.42],['w1',-2.3,.8,1.36],['p1',.2,-.35,1.42]])W.push(put(g,k,x,z,HL,c));const A=[];for(const [x,z] of [[-.35,.35],[.2,.45],[-.75,.4],[-1.2,-.1],[.1,.2],[-1.9,.0]])A.push(put(g,hituji(),x,z,HL+rr(-.2,.2),1.3));for(const [x,z,c] of [[.75,-.55,'#8a5a34'],[1.9,-.45,'#4a3a30'],[-.6,-.75,'#a87a50']])A.push(put(g,usi(c),x,z,HL,1.35));{const q=niguruma();place(q,-2.6,0,-.3,HL,1.2);g.add(q);}
 const cams={base:[0,.85,-.4,.35,.95,5.8]};return scRet({g,fog:['#ecdcc4',16,70],cams,update(t){step(W,t,5,.03);step(A,t,6,.02);}});}
""")
rep("seido:scSeido,","seido:scSeido,ki:scKi,niwa:scNiwa,michi:scMichi,")
# 立ち絵
bef(" louis:svgP(",""" jeannette:svgP(kamiU('#3a2618','long')+kao('#f2cba8',22,28)+humei('#c8402e','#f4efe2')+kamiS('#3a2618')+mayu(1,2.2,'#3a2618')+me2('#4a6a8a',76,1.2)+hana(80)+kuti(2,94)),
 jacques:svgP(kao('#d4a07a',25,31)+humei('#6a5a48')+kamiS('#5a4632','bowl')+mayu(2,3.4,'#4a3826')+me(75,.85)+hana()+siwa+kuti(-1)+hige('#5a4632',3)),
 romee:svgP(`<path d="M32 130 C26 76 36 32 70 30 C104 32 114 76 108 130Z" fill="#b8c8dc"/>`+kao('#eec09a',23,29)+humei('#4a6a8a','#f4efe2')+`<path d="M44 74 C42 44 56 38 70 38 C84 38 98 44 96 74 C92 56 82 50 70 50 C58 50 48 56 44 74Z" fill="#b8c8dc"/>`+`<path d="M50 60 C54 50 62 47 70 47 C78 47 86 50 90 60 C82 54 58 54 50 60Z" fill="#6a4426"/>`+mayu(3,2.2,'#4a3020')+me2('#4a6a8a',76,1)+hana(79)+siwa+kuti(2,95)),
 hauviette:svgP(kamiU('#a8743a','long')+kao('#f4cca6',23,27)+humei('#d8a040','#f4efe2')+kamiS('#a8743a')+mayu(1,2,'#8a5a2a')+me2('#5a7a3a',76,1.2)+hana(80)+kuti(3,94)),
 seijin:mon_(`<circle cx="70" cy="70" r="30" fill="none" stroke="#fff4c0" stroke-width="5"/><path d="M70 22 V50 M70 90 V118 M22 70 H50 M90 70 H118 M36 36 L55 55 M104 36 L85 55 M36 104 L55 85 M104 104 L85 85" stroke="#fff4c0" stroke-width="4"/><circle cx="70" cy="70" r="12" fill="#fff4c0"/>`,'#8a6a2a','#5a7ab0'),
""")
rep("louis:'オルレアン公ルイ',","louis:'オルレアン公ルイ',jeannette:'ジャンヌ',jacques:'父ジャック',romee:'母イザベル',hauviette:'オーヴィエット',")
# 記録
s=s.replace("命令:めいれい'","命令:めいれい 庭:にわ 光:ひかり 天使:てんし 聖人:せいじん 聖女:せいじょ 裁判:さいばん 牛:うし 糸:いと 農家:のうか 友だち:ともだち 妖精:ようせい 木:き 声:こえ/*YOMI*/'")
rep("['位','橋',","['位','庭','光','牛','糸','木','声','橋',")
people(""" jeannette:{n:'ジャンヌ',y:'Jeanne d’Arc',k:'ドンレミ村の農家の娘',t:'1412年ごろに生まれた。村では「ジャネット」とよばれていた。糸つむぎがとくいで、よく教会に通ったと、友だちや村の人が、のちに語っている。',ch:3,col:BL},
 jacques:{n:'父ジャック',y:"Jacques d'Arc",k:'ジャンヌの父・農家',t:'畑と家畜を持ち、村のまとめ役もつとめた。娘が家を出ていくのではないかと、心配していたという。',ch:3,col:BL},
 romee:{n:'母イザベル',y:'Isabelle Romée',k:'ジャンヌの母',t:'ジャンヌに、お祈りや糸つむぎを教えた。のちに、娘の名誉を取りもどすために立ち上がる。',ch:3,col:BL},
 hauviette:{n:'オーヴィエット',y:'Hauviette',k:'ジャンヌのおさななじみ',t:'近所の仲よし。30年近くたってから、ジャンヌの思い出を語った記録がのこっている。',ch:3,col:BL},
 seijin:{n:'声の主たち',y:'こえの ぬし',k:'ジャンヌが語った天使と聖女',t:'ジャンヌは、天使の聖ミカエル、聖女のカトリーヌとマルグリットの声を聞いたと語った。どれも、村の人が教会でなじんでいた名前だった。',ch:3,grp:1}""")
chart(""" {h:690,nodes:{jacques:[70,70],romee:[285,70],jeannette:[180,240],hauviette:[70,420],seijin:[285,420],dauphin:[180,600]},rels:[
  {a:'jacques',b:'romee',l:'夫婦',ev:'domremy',t:'2人には、ジャンヌのほかにも子どもがいた。'},
  {a:'jacques',b:'jeannette',l:'父と娘',ev:'domremy',t:'ジャンヌは父の畑や家畜の世話を手伝った。'},
  {a:'romee',b:'jeannette',l:'母と娘',ev:'domremy',t:'「糸つむぎなら、だれにも負けません」と、ジャンヌはのちに語っている。'},
  {a:'jeannette',b:'hauviette',l:'おさななじみ',ev:'domremy',t:'2人は、いっしょに糸をつむぎ、家のしごとをした仲だった。'},
  {a:'seijin',b:'jeannette',l:'声を聞いたと語る',ev:'koe',t:'13歳ごろからだったという。本人が、のちに裁判で語ったことが、記録にのこっている。'},
  {a:'jeannette',b:'dauphin',l:'助けに行きたい',ev:'koe',t:'声は、王太子を助けるように言ったという。2人は、まだ会ったことがない。'}]}""")
events(""" {id:'domremy',ch:3,y:'1412年ごろ〜',n:'ドンレミ村のジャンヌ',img:'mura:uti',t:'ムーズ川のほとりの小さな村で、農家の娘として育った。まわりにはブルゴーニュ派の土地が多かったが、村の人びとは王太子の味方だった。'},
 {id:'usi1425',ch:3,y:'1425年',n:'ぬすまれた牛',img:'mura:kane',t:'武装した一団が村の家畜をうばっていった。村の領主の女性が、知り合いの貴族に助けをもとめ、牛たちは取りもどされた。'},
 {id:'koe',ch:3,y:'1425年ごろ',n:'ジャンヌが語った「声」',img:'niwa',t:'13歳の夏、父の庭で、はじめて声を聞いたとジャンヌは語った。声が何だったのかについては、信仰の体験、心のはたらきなど、いろいろな考え方がある。'},
 {id:'neuf',ch:3,y:'1428年 7月',n:'ヌシャトーへの避難',img:'michi',t:'ブルゴーニュ派の軍が近づき、村の人びとは、家畜をつれて城壁のある町へにげた。もどってみると、村はひどくあらされ、教会も焼けていた。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH3=[
 {bg:'map:meuse',tag:['1420年代','フランスの東のはずれ'],t:'ムーズ川のほとりに、ドンレミという小さな村がある。すぐ近くの村はブルゴーニュ派、こちらは王太子の味方。戦争は、村と村のあいだにまで線を引いていた。'},
 {bg:'mura:uti',tag:['1420年代','ドンレミの村'],ev:'domremy',pp:['jeannette','jacques','romee'],t:'ジャンヌは、この村の農家の娘。畑を手伝い、羊や牛の番をし、母に教わりながら糸をつむぐ。どこにでもいる、はたらき者の女の子だった。'},
 {bg:'mura:uti',sp:'romee',t:'まあ、きれいにつむげたこと。あなたの糸は、村でいちばんね。'},
 {bg:'mura:uti',sp:'jeannette',right:1,t:'えへへ。糸つむぎと、ぬいものなら、町のおくさんにだって負けないよ！'},
 {bg:'ki',tag:['春','村はずれの森'],pp:['hauviette'],t:'村はずれには、「妖精の木」とよばれる大きなブナの木があった。春になると、子どもたちは枝に花輪をかざり、歌っておどった。'},
 {bg:'ki',sp:'hauviette',t:'ジャネット、また教会へ行くの？ 鐘が鳴ると、いつもお祈りするんだもの。もうちょっと、おどろうよ。'},
 {bg:'ki',sp:'jeannette',right:1,t:'うん、すぐもどるから！ ……ねえ、うちの村の男の子たち、またとなり村とけんかして、血だらけで帰ってきたね。'},
 {bg:'mura:kane',tag:['1425年','ドンレミの村'],ev:'usi1425',t:'子どものけんかだけではなかった。ある日、槍を持った男たちが村に乱入し、牛や羊をみんなつれ去ってしまった。'},
 {bg:'mura:kane',sp:'jacques',t:'家畜がいなければ、畑もたがやせん。冬もこせないぞ……。'},
 {bg:'mura:uti',tag:['1425年','ドンレミの村'],t:'さいわい、領主の女性がすぐに助けをよび、牛たちは取りもどされた。けれども、いつまた来るかわからない。村の人びとは、おびえてくらすようになった。'},
 {bg:'niwa',tag:['1425年ごろの夏','ジャンヌの家の庭'],ev:'koe',pp:['seijin'],t:'ジャンヌが13歳くらいの、夏の昼のことである。本人が、のちにこう語っている。'},
 {bg:'niwa',sp:'jeannette',t:'父の庭にいたときでした。教会の方から、声が聞こえたんです。まぶしい光もさしていました。はじめは、とてもこわかった……。'},
 {bg:'niwa',t:'声は、よい行いをして、教会に通うように言ったという。ジャンヌは、それを天使や聖女の声だと信じた。本当は何だったのか。それは、いまもだれにもわからない。'},
 {bg:'niwa',tag:['それから','ジャンヌの家の庭'],t:'その後も、声は何度も聞こえたという。そして、しだいに、とんでもないことを言うようになった。「フランスの王太子を助けに行きなさい」と。'},
 {bg:'niwa',sp:'jeannette',t:'わたしは、ただの村の娘です。馬にも乗れないし、戦い方だって、何も知りません！'},
 {bg:'mura:uti',tag:['1428年','ドンレミの村'],sp:'jacques',t:'いやな夢を見た。ジャンヌが、兵隊たちといっしょに、遠くへ行ってしまう夢だ。……そんなことは、ぜったいにゆるさんぞ。'},
 {bg:'mura:uti',sp:'jeannette',right:1,t:'（お父さんには、まだ言えない……。）'},
 {bg:'mura:kane',tag:['1428年 7月','ドンレミの村'],t:'カン、カン、カン！ 教会の鐘が、はげしく鳴りひびいた。ブルゴーニュ派の大きな軍が、川ぞいに、村へ近づいてくる！'},
 {work:'nigeru'},
 {bg:'michi',tag:['1428年 7月','ヌシャトーへの道'],ev:'neuf',t:'村の人びとは、牛や羊を追いながら、2時間あまりの道を急いだ。ジャンヌも、父や母といっしょに、群れのうしろを歩いた。'},
 {bg:'map:neuf',tag:['1428年 7月','ヌシャトー'],t:'町の宿にとまり、軍が通りすぎるのを待つ。ジャンヌは、宿のおかみさんのしごとを手伝いながら、数日をすごした。'},
 {bg:'mura:yake',tag:['1428年 7月','ドンレミの村'],bgm:'senate',t:'やがて、村に帰った。畑はふみあらされ、家も、毎日お祈りをした教会も、焼けていた。'},
 {bg:'mura:yake',sp:'hauviette',bgm:'senate',t:'ひどいよ……。わたしたちが、何をしたっていうの？'},
 {bg:'mura:yake',sp:'jeannette',right:1,t:'にげて、もどって、またにげて。このままじゃ、ずっとおわらない。……だれかが、この戦いを、おわらせなくちゃ。'},
 {bg:'map:meuse',tag:['1428年 夏','ドンレミ'],hero:'jeannette',t:'ジャンヌは、16歳くらいになっていた。じつは、このときジャンヌは、もう最初の一歩をふみ出していたのである。めざしたのは、北にある王太子の味方の町、ヴォークルール。'}
];
""")
bef("/* 上から見た野の図 */","""WORKS.nigeru=async function(){
 const W=$('#wk');W.classList.add('on');const D='<div class="wkday">1428年7月　ドンレミの村</div>';
 const MR=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#9cc06a"/>${i}</svg>`;
 const IE=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-9" y="-2" width="18" height="11" fill="#d8c8a4"/><path d="M-12 -2 L0 -13 L12 -2Z" fill="#a88a4a"/></g>`,HJ=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><ellipse rx="7" ry="5" fill="#f4efe2"/><circle cx="7" cy="-1" r="2.8" fill="#3a322c"/><path d="M-3 4 v4 M3 4 v4" stroke="#3a322c" stroke-width="1.6"/></g>`,JN=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-6 8 L-2.6 -6 h5.2 L6 8Z" fill="#c8402e"/><circle cy="-9" r="3.6" fill="#f2cba8"/><path d="M-4 -8 a4 4.4 0 0 1 8 0 l-1 -2 h-6z" fill="#3a2618"/></g>`;
 await wkAsk(D,'どこへにげる？','軍は、もうすぐ村に来る。人数は1000人近く。食べ物や家畜をうばい、家に火をつけることもあるという。',[
  {k:'ie',n:'家の戸をしめて、中にかくれる',svg:MR(IE(50,42,2)+'<path d="M42 50 h16" stroke="#5a3e26" stroke-width="4"/>')},
  {k:'mori',n:'村のすぐ横の、小さな森にかくれる',svg:MR('<circle cx="30" cy="36" r="13" fill="#4a7a3a"/><circle cx="50" cy="30" r="15" fill="#5f9444"/><circle cx="70" cy="38" r="13" fill="#4a7a3a"/>'+HJ(50,56,.9))},
  {k:'ok',n:'10キロほど南の、城壁のある町へ行く',svg:MR('<path d="M10 66 Q30 50 48 48" stroke="#c8b48a" stroke-width="6" fill="none"/><path d="M44 50 V24 h7 v5 h7 v-5 h7 v5 h7 v-5 h7 v5 h7 v-5 h7 v26z" fill="#b8b0a0"/><rect x="63" y="36" width="10" height="14" fill="#4a3020"/>')}],
  {ie:'わらの屋根に火をつけられたら、にげ場がない。',mori:'大勢の人と家畜が、小さな森にはかくれきれない。牛が鳴けば、すぐに見つかってしまう。'});
 await wkOk(D,'町へ急げ！','あつい城壁と門があれば、軍もかんたんには手を出せない。めざすは、南の町ヌシャトー！');
 await wkAsk(D,'牛や羊は、どうする？','群れをつれて行けば、歩くのはおそくなる。でも、もう鐘は鳴っている。いま出れば、まだ間に合いそうだ。',[
  {k:'oku',n:'村に置いて、人だけで走る',svg:MR(HJ(26,46)+HJ(44,52)+JN(82,40)+'<path d="M58 40 h12 M66 36 l5 4 l-5 4" stroke="#fff" stroke-width="2.4" fill="none"/>')},
  {k:'ok',n:'みんなでつれて行く',svg:MR(JN(16,44)+HJ(38,48)+HJ(56,42)+HJ(74,50)+'<path d="M84 34 h10 M90 30 l5 4 l-5 4" stroke="#fff" stroke-width="2.4" fill="none"/>')},
  {k:'han',n:'川のむこうへ、ばらばらに追いはなす',svg:MR('<path d="M0 34 Q50 24 100 36 V46 Q50 34 0 44Z" fill="#5a92b4"/>'+HJ(20,18,.8)+HJ(54,14,.8)+HJ(84,20,.8)+JN(50,60))}],
  {oku:'家畜は、兵士たちがいちばんほしがるもの。みんな取られたら、畑もたがやせず、冬をこせない。',han:'あとで集められないうえに、ほかの村や兵士につれて行かれてしまう。'});
 await wkOk(D,'いっしょに行こう！','家畜は、村の命そのものだ。3年前にうばわれたときの、あの苦しさは、もうたくさんだった。');
 await wkAsk(D,'羊が、立ち止まった！','道のとちゅうで、羊の群れが草を食べはじめた。敵は、すぐうしろ。ジャンヌは、どこに立てばよい？',[
  {k:'mae',n:'前に立って、つのを引っぱる',svg:MR(HJ(24,44)+HJ(38,52)+HJ(42,36)+JN(72,44)+'<path d="M50 40 h12" stroke="#6a4426" stroke-width="2"/>')},
  {k:'naka',n:'群れのまん中に入って、大声を出す',svg:MR(HJ(26,34)+HJ(74,36)+HJ(30,56)+HJ(72,56)+JN(50,44)+'<path d="M40 30 l-5 -5 M60 30 l5 -5 M50 26 v-8" stroke="#fff" stroke-width="2"/>')},
  {k:'ok',n:'群れのうしろに回って、ゆっくり近づく',svg:MR(JN(18,46)+HJ(48,42)+HJ(62,52)+HJ(66,34)+'<path d="M78 44 h14 M87 39 l6 5 l-6 5" stroke="#fff" stroke-width="2.4" fill="none"/>')}],
  {mae:'1ぴきだけ引っぱっても、のこりは動かない。',naka:'羊がおどろいて、四方八方へにげてしまった！'});
 await wkOk(D,'動いた！','羊は、近づいてくる人と反対の方へ動く。だから、羊飼いは群れのうしろを歩くのだ。毎日羊の番をしてきたジャンヌには、おなじみのしごとだった。');
 W.classList.remove('on');
};
""")
chapter("next:'つぎの章：ドンレミの村","""{short:'第3章',sub:'第3章',name:'ドンレミの村',year:'1412年ごろ〜1428年',pre:CH3,battle:null,
  did:'農家の娘ジャンヌは、羊の番や糸つむぎをしながら育った。声を聞いたと信じるようになり、1428年の夏には、村の人びとと家畜をつれて、軍からのがれた。',
  learn:'王や貴族が争うとき、いちばん苦しむのは、畑と家畜でくらす人びとだった。遠い王宮の争いが、小さな村の毎日をこわしていく。ジャンヌの「おわらせなくちゃ」という思いは、そこから生まれた。',
  next:'つぎの章：ヴォークルール（準備中）'}""")
save()
