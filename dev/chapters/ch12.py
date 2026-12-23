exec(open('chapters/lib.py').read())
rep("const KN={","const KN={gok:{c:'#e8dcc0',c2:'#8a2a2a',hl:'bare',hr:'#b8b0a4',hs:'bowl',be:1,w:'bare'},gob:{c:'#e8dcc0',c2:'#8a2a2a',hl:'bac',w:'sword'},jdb:{c:'#e8e4da',st:'#dfe4ea',dk:'#a8b0b8',hl:'bare',hr:'#4a3020',hs:'bob',w:'flag',sk:'#efc6a2'},")
rep("const NB={","const NB={latr:{c:'#5a2a4a',f:'#c8a05a',fl:'#f0c84a',hr:'#3a2a20',hs:'bob',hat:'none'},")
rep("const TH=(x,y)=>tr(x,y).e*.42;","const TH=(x,y)=>(BD&&BD.th&&BD.th[MAP[y][x]])||tr(x,y).e*.42;")
rep("await wait(350);reset();S.busy=false;render();await after();\n}\nasync function doSally","if(BD.onStake)BD.onStake(u);await wait(350);reset();S.busy=false;render();await after();\n}\nasync function doSally")
# 地図
bef(" const labels=[",""" R.paris12=grp(route([[4.03,49.25],[3.32,49.38],[3.4,49.05],[2.89,49.24],[2.83,49.42]],bur(),.05),route([[2.83,49.42],[2.6,49.2],[2.36,48.96]],'#ffffff',.045),flagM(2.35,48.8,'en',1.8),flagM(4.4,48.55,'fr',1.8));R.paris12.add(hring(2.35,48.86,'#ff5a3c',.55));
 R.owari12=grp(route([[2.36,48.93],[2.72,48.87],[3.3,48.56],[3.0,48.1],[2.63,47.69]],bur(),.055),flagM(2.2,49.0,'en',1.9),flagM(2.63,47.6,'fr',1.9));R.owari12.add(hring(2.63,47.69,'#ffffff',.5));
""")
bef("L('ドンレミ',5.95,48.46","L('パリ',2.0,48.86,'big',.2,'paris12'),L('サン・ドニ',2.05,49.08,'hl',.2,'paris12'),L('コンピエーニュ',2.7,49.6,'hl',.2,'paris12'),L('ランス',4.05,49.42,'hl',.2,'paris12'),L('パリ',2.25,48.72,'pv',.2,'owari12'),L('ジアン',2.75,47.42,'hl',.2,'owari12'),L('ロワール川',1.9,47.5,'',.2,'owari12'),")
rep("reims:cm(3.45","paris12:cm(3.1,48.72,12,6.6),owari12:cm(2.7,47.85,13,7),reims:cm(3.45")
rep("kawa9:'f22',","kawa9:'f22',paris12:'f22',owari12:'f22',")
# 城の大広間に足す：コンピエーニュの会議
rep("const P=PH(g,['sou','base','ou','futari','roche']);","const P=PH(g,['sou','base','ou','futari','roche','konpi']);put(P.konpi,'c7',-.4,.6,HL-.6,1.44);put(P.konpi,'latr',.6,.75,HR+.45,1.5);put(P.konpi,'arc',1.3,-.3,HR+.5,1.5);put(P.konpi,'n2',-1.35,-.5,HL-.5,1.42);put(P.konpi,'bsh',.35,-1.7,Math.PI+.2,1.42);put(P.konpi,'n3',-.4,-1.9,Math.PI,1.42);")
rep("roche:[0,.95,-.5,.3,.9,5.6],futari","roche:[0,.95,-.5,.3,.9,5.6],konpi:[0,.95,-.5,-.25,.9,5.6],futari")
# 大聖堂の中に足す：サン・ドニの修道院
rep("const P=PH(g,['base','kan','hiza']);const crowd","const P=PH(g,['base','kan','hiza','yoroi']);{put(P.yoroi,'jos',-.4,-4.0,.2,1.4);put(P.yoroi,'p1',1.2,-4.6,HR+.6,1.46);const a=new THREE.Group();cy(a,.17,.13,.42,'#dfe4ea',0,.72,0,0,0,0,10);sp(a,.13,'#dfe4ea',0,1.12,0,1,1.1,1);bx(a,.2,.04,.06,'#3a3e46',0,1.12,.11);for(const s of [-1,1]){sp(a,.1,'#cdd4dc',s*.21,.9,0);cy(a,.05,.045,.34,'#dfe4ea',s*.25,.7,.02,0,0,s*.12,7);cy(a,.065,.05,.42,'#cdd4dc',s*.08,.28,0,0,0,0,7);}bx(a,.06,.9,.03,'#cdd4dc',.52,.5,.0,0,0,.22);bx(a,.24,.05,.05,'#d9b04a',.45,.84,.0,0,0,.22);place(a,.35,.36,-7.5,.0,1.15);P.yoroi.add(a);}const crowd")
rep("hiza:[0,.95,-.6,.3,.95,5.5]};return scRet({g,fog:['#4a4454'","hiza:[0,.95,-.6,.3,.95,5.5],yoroi:[.1,1.05,-5.0,-.25,1.1,5.6]};return scRet({g,fog:['#4a4454'")
# 場面
bef("function scVoid()","""/* パリの城壁の外。base=遠くから hori=堀のふち kizu=日ぐれの傷 yoru=運ばれる asa=なくなった橋 miti=8月の道 nira=杭の前 */
function scParim(){seed=971;const g=new THREE.Group();const sD=sky('#6aa6e0','#f4ecd6','#90a868'),sE=sky('#3c4274','#ea8c58','#5a4a48'),sN=sky('#0a0f20','#26304c','#0c0e14'),sA=sky('#7a9cc8','#ffe0b8','#8a9478');stars(sN);g.add(sD,sE,sN,sA);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#a0b060');
 /* 城壁と町 */const T=new THREE.Group();g.add(T);const wc='#bfb49c';for(let i=0;i<13;i++){if(i===6)continue;T.add(place(jouheki(2.3,3.0,wc),-13.8+i*2.3,0,-12));}for(const x of [-10,-5.8,5.8,10])T.add(place(maruto(3.9,.75,'#4e5870'),x,0,-11.9));for(const s of [-1,1])T.add(place(maruto(4.3,.85,'#4e5870'),s*1.45,0,-11.8));T.add(place(jouheki(1.5,.9,wc),0,2.6,-12));T.add(mesh(box(1.5,2.6,.12),M('#3a281a'),0,1.3,-11.75));for(let i=0;i<5;i++)T.add(mesh(box(.06,2.4,.05),M('#6a4a2c'),-.55+i*.27,1.25,-11.66,false));
 {const n=new THREE.Group(),c='#cfc6b2';for(const s of [-1,1]){bx(n,.8,3.6,.8,c,s*.75,1.8,0);bx(n,.9,.14,.9,'#b8ae98',s*.75,3.62,0);for(const a of [-.18,.18])bx(n,.14,.9,.02,'#4a4438',s*.75+a,2.9,.41);}bx(n,.8,2.5,.7,c,0,1.25,0);cy(n,.32,.32,.04,'#4a5a8a',0,1.8,.37,Math.PI/2,0,0,12);cy(n,.03,.1,1.7,'#6a7080',0,3.4,-1.6);place(n,-3.4,.6,-22,0,1.7);T.add(n);}T.add(place(kyokai(1),4.2,.4,-19,0,2.6));T.add(place(kyokai(),-8,.4,-17,0,2.0));for(let i=0;i<26;i++)T.add(place(mati(i%4),-12.5+i*1.0,.3,-13.9-(i%3)*1.2,0,1.7));
 for(const [x,k] of [[-6.8,'bsh'],[-4.4,'h4'],[-2.9,'ea:draw'],[2.9,'eb:draw'],[4.2,'h3'],[6.9,'bsh'],[.3,'bsh']])T.add(place(soldier(k),x,2.9,-11.85,Math.PI,1.42));T.add(place(hata('bu'),-3.7,3.7,-11.5,0,1.6),place(hata('en'),3.9,3.7,-11.5,0,1.6));
 /* 水の堀と、水のない堀 */{const w=water(46,2.6,'#3a6a86');w.position.set(0,.05,-8.9);T.add(w);T.add(mesh(box(46,.05,.3),M('#7a6a4a'),0,.05,-7.5,false),mesh(box(46,.05,.3),M('#7a6a4a'),0,.05,-10.3,false));T.add(mesh(box(46,.02,1.3),M('#6e5c3c'),0,.012,-4.6,false),mesh(box(46,.03,.3),M('#8a7a50'),0,.02,-3.9,false),mesh(box(46,.03,.3),M('#8a7a50'),0,.02,-5.3,false));}
 const FN=new THREE.Group();g.add(FN);for(let i=0;i<18;i++){const f=new THREE.Group();for(let k=0;k<6;k++)cy(f,.035,.035,1.0,k%2?'#8a6238':'#7a5430',0,Math.sin(k)*.07,Math.cos(k)*.07,0,0,Math.PI/2,5);place(f,-.5+(i%6)*.5+rr(-.1,.1),.12+Math.floor(i/12)*.15,-8.2-(i%3)*.5,rr(-.3,.3));FN.add(f);}
 const O=new THREE.Group();g.add(O);okaRow(O,6,-56,-48,-36,36,'#90a670');for(let i=0;i<26;i++)O.add(place(zoki(rr(1.7,2.5)),(i%2?1:-1)*rr(4.5,16),0,rr(-24,-5)));mugi(O,-6.5,-2,3.4,5);for(let i=0;i<40;i++)O.add(mesh(box(rr(.2,.4),.012,rr(.2,.4)),M('#b8a478'),rr(-1.6,1.6),.006,rr(-16,3),false));
 /* セーヌ川 */const S=new THREE.Group();g.add(S);{const w=water(110,17,'#5a90b0');w.position.set(0,.04,-11);S.add(w);S.add(mesh(box(110,.5,8),M('#8ca464'),0,.05,-23.5));for(let i=0;i<18;i++)S.add(place(zoki(rr(1.5,2.3)),-14+i*1.6,.25,-20.5-rr(0,2)));for(const [z,h] of [[-3.1,.85],[-4.4,.7],[-5.8,.8],[-7.4,.55],[-9,.7]])for(const x of [-.55,.6])S.add(mesh(cyl(.07,.08,h*2,6),M('#6a4c2c'),x+rr(-.08,.08),h*.4,z));for(const [x,z,r] of [[-1.7,-3.4,.7],[1.9,-4.7,-.5],[.2,-6.4,1.2],[-2.6,-6.9,.2]])S.add(mesh(box(1.5,.07,.24),M('#a07c4c'),x,.09,z,false)),S.children[S.children.length-1].rotation.y=r;for(let i=0;i<3;i++)S.add(mesh(box(1.4,.07,.3),M('#94703e'),.03,.5,-2.6-i*.34));}
 const P=PH(g,['base','hori','kizu','yoru','asa','miti','nira','siro']);const rd=(k,q,c,x,z,r,o={},s=1.42)=>{const m=rider(q,c,o);place(m,x,0,z,r,s);P[k].add(m);return m;};
 rd('base','jdr','white',-.5,.4,.3,{deco:1,flag:'jd'});rd('base','alr','chest',.75,.1,-.2,{deco:1});for(const [k,x,z] of [['mil',-1.5,-1.2],['fsh',-.3,-1.7],['fy',.6,-1.8],['mi2',1.6,-1.4]])put(P.base,k,x,z,.05,1.42);
 put(P.hori,'jds',-.35,.5,.25,1.4);{const h=hata('jd');place(h,-.95,0,.05,.1,1.6);P.hori.add(h);}put(P.hori,'gok',.75,.35,-.25,1.5);put(P.hori,'mil',1.5,-1.0,.1,1.42);put(P.hori,'mi2',-1.6,-1.2,-.1,1.42);put(P.hori,'fy',.3,-1.9,.1,1.42);
 {const n=soldier('jds');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,-.15,.16,1.0,.5,1.4);q.rotation.order='YXZ';q.rotation.x=-1.24;P.kizu.add(q);const h=hata('jd');place(h,.9,.08,-.75,.15,1.4);h.rotation.z=1.42;P.kizu.add(h);}put(P.kizu,'gok',.75,.35,HR+.5,1.5);put(P.kizu,'aul',-1.0,.15,HL-.5,1.48);for(const [k,x,z] of [['mil',-.6,-2.6],['mi2',.6,-2.9],['fy:draw',1.5,-2.2]])put(P.kizu,k,x,z,.1,1.42);
 {const n=soldier('jds');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,.7,.62,.68,1.35,1.3);q.rotation.order='YXZ';q.rotation.x=-1.5;P.yoru.add(q);const L=new THREE.Group();for(const s of [-1,1])bx(L,.06,.06,2.1,'#7a5430',s*.27,.55,0);bx(L,.52,.05,1.7,'#c8b48a',0,.56,0);place(L,.1,0,.65,1.35,1);P.yoru.add(L);}put(P.yoru,'mil',1.1,.45,HR+.1,1.42);put(P.yoru,'mi2',-1.0,.75,HR+.1,1.42);put(P.yoru,'gok',.35,-.35,Math.PI,1.5);put(P.yoru,'aul',-.55,-.5,Math.PI-.2,1.48);const TT=[];for(const [x,z] of [[-1.0,-.7],[1.15,-.7]]){const t=torch();place(t,x,1.0,z,0,1.4);P.yoru.add(t);TT.push(t);}glowL(P.yoru,0,1.9,2.2,.75,8,'#ffc898');
 put(P.asa,'jds',-.45,.6,.3,1.4);put(P.asa,'aly',.55,.6,-.25,1.5);put(P.asa,'mil',-1.5,-.5,.1,1.42);put(P.asa,'fsh',1.5,-.4,-.1,1.42);
 rd('miti','jdr','white',-.05,.5,Math.PI-.15,{deco:1,flag:'jd'});rd('miti','duk','black',-.95,-.5,Math.PI-.25,{deco:1});{const h=horse('grey',1);place(h,.95,0,-.45,Math.PI+.2,1.44);const d=soldier('arc');place(d,0,.36,.02,0,.98);h.add(d);P.miti.add(h);}[['w1',-1.7,.3],['h4',1.8,.4],['w2',-1.9,-1.3],['g2',1.9,-1.2],['h3',-1.6,-2.6],['w3',1.6,-2.7],['bo',-1.3,1.0]].forEach(([k,x,z])=>put(P.miti,k,x,z,x<0?HL-.4:HR+.4,k==='bo'?1.15:1.4));
 put(P.siro,'jds',-.45,.8,HL-.45,1.4);put(P.siro,'aly',.45,.75,HR+.45,1.5);put(P.siro,'fsh',-1.45,-.7,HL-.3,1.42);put(P.siro,'kos',1.35,-.4,HR+.5,1.3);{const h=horse('white',1);place(h,-.6,0,-1.7,2.2,1.45);P.siro.add(h);const q=horse('chest',1);place(q,.75,0,-2.0,-2.3,1.45);P.siro.add(q);}P.siro.add(place(tento('#f0e8d4','#23458f'),-2.7,0,-4.4,0,1.7),place(hata('fr'),1.5,0,-3.2,0,1.9));
 rd('nira','jdr','white',-.35,.4,.15,{deco:1,flag:'jd'});rd('nira','alr','chest',.95,-.3,-.05,{deco:1});for(let i=0;i<11;i++)put(P.nira,['ea','esh','ec','eb'][i%4],-3.6+i*.72,-7.6-(i%2)*.8,Math.PI,1.42);for(const x of [-2.9,-1.1,.7,2.5]){const q=kuiRow(4,.44);place(q,x,0,-6.6,Math.PI,1.15);P.nira.add(q);}P.nira.add(place(hata('en'),-1.4,0,-8.8,0,2.0),place(hata('sg'),1.2,0,-8.9,0,2.0));
 const cams={base:[0,1.5,-2.6,-.35,1.15,6.8],hori:[0,1.25,-2.0,-.3,1.25,6.2],kizu:[0,.85,-.8,.3,1.4,5.7],yoru:[0,.9,-.2,-.25,1.1,5.7],asa:[0,1.05,-1.6,.3,1.2,6.0],miti:[0,1.1,-1.0,-.3,1.1,6.2],nira:[0,1.1,-1.8,.35,1.1,6.2],siro:[0,1.0,-.9,.3,1.0,5.8]};
 const o=scRet({g,fog:['#f0ead4',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const e=k==='kizu',n=k==='yoru',a=k==='asa',w=!a&&k!=='miti'&&k!=='nira'&&k!=='siro';vis(sE,e);vis(sN,n);vis(sA,a);vis(sD,!e&&!n&&!a);vis(T,w);vis(O,k==='miti'||k==='nira'||k==='siro');vis(S,a);vis(FN,e||n);sun.intensity=e?.62:n?.22:.85;sun.color.set(e?'#ff9a68':n?'#8a9aff':a?'#ffe0b4':'#fff2d6');hemi.intensity=e?.52:n?.42:.62;const f=e?'#cc8a68':n?'#1c2640':a?'#f4dcbc':'#f0ead4';this.fog=[f,18,80];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){if(P.yoru.visible)TT.forEach((q,i)=>q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i)));}});return o;}
""")
rep("rans:scRans,","rans:scRans,parim:scParim,")
# 立ち絵
bef(" louis:svgP(",""" gokur:svgP(kao('#e0b48c',25,31)+ita('#e8dcc0','#8a2a2a')+kamiS('#b8b0a4','bowl')+mayu(1,3.4,'#8a8278')+me(76,.88)+hana()+siwa+kuti(-1)+hige('#b8b0a4',3)),
 tremo:svgP(kamiU('#3a2a20','bob')+kao('#eabd98',27,31)+kinu('#5a2a4a','#c8a05a')+kamiS('#3a2a20','bob')+mayu(1,3,'#2a1c14')+me(76,.85)+hana()+siwa+kuti(2)),
 nikki:svgP(kao('#e2b48c',24,30)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#4a5a52"/><path d="M44 116 L70 146 L96 116 L90 106 Q70 124 50 106Z" fill="#e8e0cc"/><path d="M42 62 C38 34 54 26 70 26 C88 26 102 34 98 62 C92 50 84 46 70 46 C56 46 48 50 42 62Z" fill="#33403a"/>`+mayu(-2,3,'#6a5a48')+me2('#4a4a3a',76,1)+hana()+siwa+kuti(-2)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',gokur:'ゴークール',tremo:'トレモイユ',nikki:'パリの町の人',")
# 記録
yomi("休戦:きゅうせん 日記:にっき 太もも:ふともも 祭壇:さいだん 解散:かいさん 側近:そっきん")
people(""" gokur:{n:'ゴークール',y:'Raoul de Gaucourt',k:'フランスの老将・オルレアンの守りの隊長',t:'アジャンクールの年にイングランドの捕虜となり、長いあいだ帰れなかった。パリの門の前で、傷を負ったジャンヌを運び出したひとりといわれる。',ch:12,col:BL},
 tremo:{n:'トレモイユ',y:'La Trémoille',k:'シャルル7世の側近',t:'王のいちばん近くで政治を動かした貴族。お金のかかる戦いよりも、ブルゴーニュ公との話し合いをすすめた。',ch:12,col:BL},
 nikki:{n:'パリの町の人',y:'Bourgeois de Paris',k:'日記の書き手',t:'名前はわからない。パリのくらしを長いあいだ日記に書きのこした。シャルルの軍をおそれ、ジャンヌのことも、とても悪く書いている。',ch:12,col:GD}""")
chart(""" {h:700,nodes:{tremo:[70,70],philippe2:[285,70],charles7:[70,240],bedford:[285,240],jeanne:[180,410],alenco2:[70,580],nikki:[285,580]},rels:[
  {a:'tremo',b:'charles7',l:'話し合いをすすめる',ev:'kyusen',t:'戦いをつづけるお金も食べ物もない。ブルゴーニュ公を味方にできれば、とトレモイユは考えた。'},
  {a:'charles7',b:'philippe2',l:'休戦',ev:'kyusen',t:'王は父のかたきと言われながらも、ブルゴーニュ公との仲直りをめざした。だが、公は返事を先へのばした。'},
  {a:'bedford',b:'philippe2',l:'同盟をつなぐ',ev:'kyusen',t:'ベッドフォード公は、ブルゴーニュ公がはなれないように、パリの守りをまかせた。'},
  {a:'charles7',b:'jeanne',l:'考えがずれる',ev:'parimon',t:'戦って取り返したいジャンヌと、話し合いで終わらせたい王。2人の道が、ここから分かれはじめた。'},
  {a:'alenco2',b:'jeanne',l:'さいごの戦友',ev:'wakare',t:'アランソン公は、ノルマンディーへいっしょに行こうとしたが、王のまわりの人たちはゆるさなかった。'},
  {a:'nikki',b:'jeanne',l:'おそれる',ev:'parimon',t:'パリの人にとって、ジャンヌは、町をおそいに来た敵だった。'}]}""")
events(""" {id:'kyusen',ch:12,y:'1429年 8月28日',n:'コンピエーニュの休戦',img:'hiro:konpi',t:'シャルル7世とブルゴーニュ公が、しばらく戦いをやめる約束をした。ただし、パリは外され、公がパリを守ることもみとめられた。'},
 {id:'parimon',ch:12,b:1,y:'1429年 9月8日',n:'パリの門の戦い',img:'parim:hori',t:'ジャンヌたちは、サントノレの門をせめたが、水の堀をこえられなかった。日がしずむころ、ジャンヌは太ももに矢を受けた。'},
 {id:'wakare',ch:12,y:'1429年 9月',n:'軍の解散',img:'rans:yoroi',t:'王はパリをあきらめ、ロワール川へ引きあげて、軍を解散した。ジャンヌは、サン・ドニの修道院に、よろいをささげていった。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH12=[
 {bg:'map:paris12',tag:['1429年 7月〜8月','ランスの西'],t:'戴冠のあと、まわりの町は、つぎつぎに門を開いた。ジャンヌは、このままパリへ向かいたかった。だが、王の軍は、あちらへ行き、こちらへもどり、なかなか進まない。'},
 {bg:'parim:miti',tag:['1429年 8月','クレピの近く'],sp:'onna',t:'ノエル！ ノエル！ 王さまが、来てくださった！'},
 {bg:'parim:miti',sp:'jeanne',t:'なんて、いい人たちなんでしょう。……わたし、死ぬときは、この土地にうめてもらえたら、うれしいな。'},
 {bg:'parim:miti',sp:'daisikyo',right:1,t:'ジャンヌよ。おまえは、どこで死ぬと思っているのかね？'},
 {bg:'parim:miti',sp:'jeanne',t:'神さまの、おのぞみの所で。いつ、どこでなのかは、わたしも、みなさんと同じで、知らないんです。'},
 {bg:'parim:miti',sp:'jeanne',t:'もし、できるなら……もう、よろいをぬいで、ふるさとへ帰りたい。お父さんとお母さんを手伝って、羊の世話をするの。'},
 {bg:'parim:miti',t:'となりで聞いていたデュノワは、20年以上たっても、この言葉をわすれなかった。勝ちつづけていたころのジャンヌが、ふともらした、ほんとうの気持ちだった。'},
 {bg:'parim:nira',tag:['1429年 8月15日','モンテピロワの野'],t:'イングランドの大将ベッドフォード公が、軍をひきいて出てきた。杭のかげで守りをかため、動かない。ジャンヌは、その目の前まで馬を進めた。'},
 {bg:'parim:nira',sp:'jeanne',t:'さあ、出てきなさい！ のぞみなら、ならぶあいだ、待ってあげます！'},
 {bg:'parim:nira',t:'敵は、さそいに乗らない。フランス軍も、もう、杭に向かって突っこんだりはしなかった。まる一日にらみ合い、つぎの朝、敵はパリの方へ帰っていった。'},
 {bg:'hiro:konpi',tag:['1429年 8月','コンピエーニュの城'],pp:['tremo'],sp:'tremo',right:1,t:'陛下。軍をやしなうお金は、もうありません。ブルゴーニュ公さえ味方になれば、パリは、戦わずに手に入りますぞ。'},
 {bg:'hiro:konpi',sp:'charles7',t:'……うむ。血を流さずにすむのなら、それがいちばんよい。公の使者を、ていねいにもてなすのだ。'},
 {bg:'hiro:konpi',t:'王の考えにも、わけがあった。だが、話し合いのあいだに、ベッドフォード公は新しい兵をパリへ入れ、城壁を強くしていたのである。'},
 {bg:'parim:siro',tag:['1429年 8月23日','コンピエーニュ'],sp:'jeanne',t:'優しい公爵さま、兵のしたくをしてください。わたし、もっと近くで、パリを見たいんです。'},
 {bg:'map:paris12',tag:['1429年 8月26日','サン・ドニ'],ev:'kyusen',t:'ジャンヌとアランソン公は、王をのこして先に進み、パリのすぐ北の町サン・ドニに入った。その2日後、王はブルゴーニュ公と休戦をむすぶ。ただし、パリは、そこから外された。'},
 {bg:'paris:toki',tag:['1429年 9月','パリの町の中'],pp:['nikki'],sp:'nikki',t:'シャルルの軍が入ってきたら、町はこわされ、わたしらは、みな殺されるそうだ。あの娘は、人ではない。悪魔だといううわさだぞ。'},
 {bg:'paris:toki',t:'パリは、ブルゴーニュ派の町である。11年前、王太子の味方だった人びとが、ここでたくさん殺された。町の人は、そのしかえしを、心からおそれていた。'},
 {bg:'parim',tag:['1429年 9月8日 朝','パリの城壁の外'],t:'9月8日。フランス軍は、西のサントノレの門へ向かった。この日は、聖母マリアの誕生日を祝う、大切な祭りの日だった。そんな日に戦うことを、よく思わない人も多かった。'},
 {bg:'parim',sp:'alenco2',right:1,t:'わたしは丘のかげにのこり、敵がほかの門から出てくるのを見はる。ジャンヌ、気をつけるんだぞ。'},
 {bg:'parim:hori',tag:['1429年 9月8日 昼すぎ','サントノレの門'],pp:['gokur'],sp:'gokur',right:1,t:'門の前には、堀が2つある。手前は、水のない堀。だが、おくのほうは、水でいっぱいだ。どれほど深いのか、だれも知らん。'},
 {bg:'parim:hori',sp:'jeanne',t:'だいじょうぶ、行ってみましょう！ パリのみなさん！ 天の王のために、日がくれる前に、町をわたしてください！'},
 {bg:'parim:hori',t:'城壁の上から返ってきたのは、きたない悪口と、矢の雨だった。'},
 {work:'fukasa'}
];
const CUT12=[
 {bg:'parim:kizu',tag:['1429年 9月8日 日ぐれ','水の堀のふち'],t:'日がしずむころ、城壁の上の弩から、1本の矢が飛んだ。矢は、ジャンヌの太ももにつきささった。すぐとなりで旗を持っていた兵も、矢にたおれ、二度と立ち上がらなかった。'},
 {bg:'parim:kizu',sp:'jeanne',t:'わたしは、だいじょうぶ！ とまらないで、進んで！ 壁まで行けば、町は、わたしたちのものです！'},
 {bg:'parim:kizu',sp:'gokur',right:1,t:'もう暗い。みんな、昼からずっと戦って、つかれきっている。……引きあげだ。ジャンヌを、ここからつれ出すぞ！'}
];
const POST12=[
 {bg:'parim:yoru',tag:['1429年 9月8日 夜','ラ・シャペル'],ev:'parimon',sp:'jeanne',t:'いやです、もどして！ あの町は、取れたのに……。取れるはずだったのに！'},
 {bg:'parim:yoru',t:'ジャンヌは、いやがりながら運ばれていった。昼から日ぐれまでの戦いで、大勢の兵が傷つき、町は、とうとう落ちなかった。ジャンヌが大きな戦いで負けたのは、これがはじめてだった。'},
 {bg:'parim:asa',tag:['1429年 9月10日 朝','セーヌ川'],t:'それでもジャンヌは、あきらめない。アランソン公が、川に橋をかけさせてあった。べつの側から、もう一度せめるつもりだった。ところが、行ってみると……。'},
 {bg:'parim:asa',sp:'alenco2',right:1,t:'橋が、ない……。夜のうちに、こわされている！ だれの命令だ！'},
 {bg:'parim:asa',bgm:'senate',t:'それは、王の命令だった。シャルル7世は、これ以上の戦いをやめ、話し合いで国を取りもどす道をえらんだのである。'},
 {bg:'rans:yoroi',tag:['1429年 9月13日ごろ','サン・ドニの修道院'],ev:'wakare',bgm:'senate',t:'傷を負った兵は、神への感謝に、よろいをささげるならわしがあった。ジャンヌは、代々の王がねむるこの修道院の祭壇に、自分のよろいを置いていった。'},
 {bg:'rans:yoroi',bgm:'senate',sp:'jeanne',t:'「サン・ドニ」は、フランスの騎士たちの、ときの声ですから。……ここに、置いていきます。'},
 {bg:'map:owari12',tag:['1429年 9月21日','ジアン'],t:'軍は、ロワール川のジアンまで引きあげ、解散した。戴冠の旅に出た、あの町である。アランソン公は妻のもとへ帰り、2人がいっしょに戦うことは、もう二度となかった。'},
 {bg:'map:owari12',hero:'jeanne',t:'パリに、王の軍が入るのは、この7年後。……ジャンヌがその日を見ることは、なかった。冬が、近づいていた。'}
];
""")
# 作業
bef("/* 上から見た野の図 */","""const HO2D=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#a8cfe6"/><path d="M0 6 h10 v-5 h10 v5 h10 v-5 h10 v5 h10 v-5 h10 v5 h10 v-5 h10 v5 h20 V34 H0Z" fill="#bfb49c"/><rect y="34" width="100" height="16" fill="#3a6a86"/><rect y="50" width="100" height="20" fill="#9a8a5a"/>${i}</svg>`;
const YA2D=(d,P)=>`<svg viewBox="0 0 300 150" style="width:100%;display:block;border-radius:10px;margin:6px 0"><rect width="300" height="150" fill="#bfb49c"/><path d="M0 16 H300 M0 32 H300 M30 0 V16 M90 0 V16 M150 0 V16 M210 0 V16 M270 0 V16 M60 16 V32 M120 16 V32 M180 16 V32 M240 16 V32" stroke="#a39878" stroke-width="2"/><rect y="40" width="300" height="42" fill="#33617e"/><path d="M0 48 q15 -5 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0" stroke="#7ab0c8" stroke-width="2" fill="none"/><rect y="82" width="300" height="68" fill="#9a8a5a"/>${d.map((v,i)=>{const x=30+i*60;return P.has(i)?`<g><rect x="${x-3}" y="46" width="6" height="100" fill="#c89a5a"/><path d="M${x-6} 47 L${x} 36 L${x+6} 47Z" fill="#dfe4ea"/><rect x="${x-3}" y="47" width="6" height="${v*16}" fill="#1c3e5a"/><path d="M${x-9} ${47+v*16} h18" stroke="#fff" stroke-width="2.5"/></g>`:`<text x="${x}" y="72" font-size="26" font-weight="700" fill="#fff" text-anchor="middle">？</text>`;}).join('')}</svg>`;
WORKS.fukasa=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">水の堀　${n}/2</div>`;
 await wkAsk(D(1),'水の堀を、どうやってこえる？','水はにごっていて、底が見えない。重いよろいを着た兵が、深い所に落ちれば、うかび上がれない。',[
  {k:'tobi',n:'思いきって、みんなで飛びこむ',svg:HO2D(HT2D(34,40,'#23458f','#b4bcc4',0,.8)+HT2D(62,42,'#c8762e','#b4bcc4',0,.8))},
  {k:'hune',n:'川から大きな船を持ってくる',svg:HO2D('<path d="M22 40 h56 l-9 12 h-38z" fill="#8a5e34"/><path d="M50 40 V14 l16 18 h-16" stroke="#5a3a22" stroke-width="2" fill="#f4ecd8"/>')},
  {k:'ok',n:'槍を水に入れて、さぐってみる',svg:HO2D('<path d="M52 66 L44 40" stroke="#c89a5a" stroke-width="4"/>'+HT2D(58,56,'#e8e4da','#4a3020',0,.75))}],
  {tobi:'深い所に入った者から、しずんでしまう。まず、深さを知らなければ。',hune:'堀は川とちがって、せまい。それに、矢の雨の中を、船を引いて運ぶのはむりだ。'});
 await wkOk(D(1),'はかってみよう！','ジャンヌは、旗のかわりに槍を持ち、堀のふちを歩いて、あちこちに柄をさしこんだと伝えられている。');
 const d=[4,5,3,2,5],P=new Set();const btn=(i,v,t)=>`<button class="opt" data-v="${v}" style="padding:10px 0;font-weight:700">${t}</button>`;
 while(P.size<5){const nx=[0,1,2,3,4].find(i=>!P.has(i));wkSet(`${D(2)}<b class="t">堀の深さを、はかろう</b><p>${P.size?`ぬれた所が長いほど、水は深い。のこり ${5-P.size}か所。`:'下の番号をおすと、その場所に槍を入れて、引きあげる。5か所を、ぜんぶさぐってみよう。'}</p>${YA2D(d,P)}<div class="opts">${d.map((_,i)=>P.has(i)?`<button class="opt" disabled style="padding:10px 0;opacity:.4">${i+1}</button>`:btn(i,i===nx?'ok':'p'+i,i+1)).join('')}</div>`);const v=await wkWait('.opt[data-v]');P.add(v==='ok'?nx:+v[1]);}
 for(let ng='';;){wkSet(`${D(2)}<b class="t">木のたばを、どこに投げこむ？</b><p>${ng||'たばを積んで、足場を作る。たばの数も、時間もかぎられている。いちばん早くうまるのは、どこだろう。'}</p>${YA2D(d,P)}<div class="opts">${d.map((_,i)=>btn(i,i===3?'ok':'n'+i,i+1)).join('')}</div>`);const v=await wkWait('.opt');if(v==='ok')break;wkFx('ブクブク…',false);ng='たばが、水の下へ消えてしまった。ここは深すぎる。もっと、ぬれた所が短い場所は？';}
 await wkOk(D(2),'ここなら、うまる！','「たばを！ もっと、たばを！」 ジャンヌの声に、兵士たちが走りだす。けれども、うめなければならない堀は、長く、頭の上からは、矢と石がふってくる。');W.classList.remove('on');};
""")
# 戦い
bef("function spawnU(o,alt=[])","""/* ---------- 第12章 パリの門：日ぐれまで持ちこたえ、引きあげる ---------- */
const MAPPM=['QQQQQQQQ','RYRYRYRR','PPPPPPPP','oooooooo','PPPPPPPP','PPPPPPPP','FPPPPPPF','FPPPPPPF','PPPPPPPP','PPPPPPPP'];
const enB=(id,x,y,o={})=>enH(id,x,y,Object.assign({ban:'bu',name:'町の守備隊',sk:'bsh',mhp:18},o));
function mkUnitsPM(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),A=(id,x)=>enY(id,x,0,{name:'城壁の上の弓兵',mhp:16,bow:3,def:4,bowT:'矢！'});
 const a=[R({id:'jd',vip:1,noatk:1,name:'ジャンヌ',sk:'jdb',x:3,y:6,mhp:30,atk:0,def:5,mov:4}),R({id:'hero',ld:1,name:'ゴークール',sk:'gob',x:4,y:6,mhp:34,atk:9,def:5,mov:4}),R({id:'au',name:'ドーロン',sk:'auf',x:2,y:7,mhp:28,atk:8,def:5,mov:4}),
  R({id:'k1',name:'フランスの騎士',sk:'fsh',ban:'fr',x:1,y:6,mhp:28,atk:9,def:5,mov:4}),R({id:'k2',name:'フランスの騎士',sk:'fs3',x:6,y:6,mhp:28,atk:9,def:5,mov:4}),R({id:'m1',name:'オルレアンの町の兵',sk:'mil',ban:'or',x:5,y:7,mhp:26,atk:8,def:5,mov:4}),R({id:'g1',name:'弓兵',sk:'fy',x:3,y:8,mhp:20,atk:6,def:3,mov:4,pila:8,sling:true}),
  A('y1',1),A('y2',3),A('y3',5),A('y4',7)];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
const umeN=()=>3-MAP.join('').split('Y').length+1;
async function turnPM(){
 const t=F.turn;S.busy=true;
 if(t===2){await talk([{sp:'gokur',right:1,t:'横の門から、守備隊が打って出てきたぞ！ 堀をうめる者を守れ！'}]);spawnU(enB('e1',0,4),[[0,5],[1,4]]);spawnU(enB('e2',7,4),[[7,5],[6,4]]);}
 if(t===4){spawnU(enB('e3',0,5),[[0,4],[1,5]]);spawnU(enB('e4',7,5),[[7,4],[6,5]]);}
 if(t===5)await talk([{t:'日が、かたむいてきた。もうすぐ、暗くなる。'}]);
 if(t===6){
  await cutIn(CUT12);const n=umeN(),j=U.find(u=>u.id==='jd');F.yoru=1;
  if(j.y>4){for(const [x,y] of [[3,4],[4,4],[2,4],[5,4],[3,3],[4,3],[1,4],[6,4],[2,3],[5,3]])if(!unitAt(x,y)){j.x=x;j.y=y;j.obj.position.copy(wp(x,y));break;}}
  j.hp=Math.min(j.hp,18);j.mov=2;paint(j);
  SC.battle_parimon.g.traverse(o=>{if(!o.isLight)return;o.intensity*=.62;if(o.isDirectionalLight)o.color.set('#ffd0a8');});for(let x=2;x<6;x++)setTile(x,9,'u');
  for(const e of U)if(e.mode==='snipe'&&e.side==='e'){e.bow=2;}
  const L=n>=3?[['f1',0,3],['f2',7,3]]:n>=2?[['f1',0,3],['f2',7,3],['f3',7,6]]:[['f1',0,3],['f2',7,3],['f3',7,6],['f4',0,6]];
  await talk([{t:n>=3?'堀が3か所もうまったのを見て、町の人は、せめこまれるのをおそれている。追っ手は、多くない。':'敵が、暗がりの中を追ってくる！'},{sp:'gokur',right:1,t:'黄色い道まで、ジャンヌをつれて行け！ 敵をよせつけるな！'}]);
  for(const [id,x,y] of L)spawnU(enB(id,x,y),[[x,y+1],[x,y-1],[x?x-1:1,y]]);
 }
 if(t===11)await talk([{t:'敵のたいまつが、ふえてきた。のこりは、あと2ターン！'}]);
 if(t===13){await lose(BD.bLose);return;}
 S.busy=false;render();
}
function decorPM(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='Q'){for(const d of [-.32,.0,.32])ad(mesh(box(.2,.2,.12),M('#cfc4aa')),p.x+d,.98+.08,p.z+.44);for(const v of [.3,.62])ad(mesh(box(.98,.025,.02),M('#988c70'),0,0,0,false),p.x,v,p.z+.51);}
  if(c==='Y'){const q=new THREE.Group();for(const s of [-1,1])cy(q,.02,.02,.5,'#8a6238',s*.36,.2,.42,0,0,0,5);bx(q,.74,.025,.02,'#e8d8a0',0,.36,.42);np(q);place(q,p.x,0,p.z);g.add(q);STK[key(x,y)]=q;}
  if(c==='R'||c==='Y')for(let k=0;k<2;k++)ad(mesh(box(.34,.012,.03),M('#7ab0c8'),0,0,0,false),p.x+rr(-.25,.25),.012,p.z+rr(-.3,.2));
  if(c==='o'){for(let k=0;k<3;k++)ad(mesh(box(.98,.012,.07),M('#5e4e30'),0,0,0,false),p.x,.008,p.z-.3+k*.3);}}
 for(const s of [-1,1])ad(maruto(2.4,.5,'#4e5870'),s*.72,0,-H/2-.3);ad(joumon(1.7),0,0,-H/2-.5,0,1.0);for(const x of [-3.9,3.9])ad(maruto(2.1,.45,'#4e5870'),x,0,-H/2-.2);ad(hata('bu'),-2.4,.9,-H/2-.2,0,1.0);ad(hata('en'),2.4,.9,-H/2-.2,0,1.0);
 for(let i=0;i<16;i++)ad(mati(i%4),-4.4+i*.6,0,-H/2-1.5-(i%3)*.8,0,1.1);ad(kyokai(1),-2.2,0,-H/2-4.6,0,1.7);ad(kyokai(),2.6,0,-H/2-4.2,0,1.4);
 for(const s of [-1,1])for(let i=0;i<6;i++)ad(jouheki(1.6,.95),s*(W/2+.8+i*1.6),0,-H/2+.5);
 for(let i=0;i<34;i++){const s=i%2?1:-1;ad(zoki(rr(1.2,1.9)),s*rr(W/2+.8,W/2+8),0,rr(-H/2+5.5,H/2+3));}
 for(let i=0;i<4;i++)ad(tabaM(),-3.3+i*.35,.08,H/2+.3+(i%2)*.3,rr(-.3,.3));
}
const tabaM=()=>{const f=new THREE.Group();for(let k=0;k<6;k++)cy(f,.03,.03,.7,k%2?'#8a6238':'#7a5430',0,Math.sin(k)*.055,Math.cos(k)*.055,0,0,Math.PI/2,5);return f;};
function umeT(u){for(let x=0;x<W;x++){if(MAP[1][x]!=='g'||(F.um=F.um||new Set()).has(x))continue;F.um.add(x);const p=wp(x,1);for(let i=0;i<4;i++){const m=tabaM();m.traverse(o=>o.userData.noPick=1);place(m,p.x+rr(-.05,.05),1.2,p.z-.33+i*.22,rr(-.1,.1));BT.fx.parent.add(m);tween(.35+i*.08,k=>{m.position.y=1.2-1.17*k*k;});}}}
""")
bef("const DUEL1=[","""const B12=[
 {sp:'jeanne',t:'たばを、浅い所へ！ 3か所あれば、はしごをかけられます！'},
 {sp:'gokur',right:1,t:'日ぐれまでが、勝負だ。矢に気をつけろ。むりだと思ったら、わしが引きあげさせる！'}
];
const FALL12=[
 {t:'ジャンヌたちは、暗い道を、ラ・シャペルの村へのがれた。追っ手は、もう来ない。'},
 {sp:'gokur',right:1,t:'……みな、よく持ちこたえた。'}
];
const RAL12=[{sp:'gokur',right:1,t:'わしは、イングランドに何年もとらわれておった。このくらいで、音を上げるものか。さあ、ふんばれ！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 parimon:{id:'parimon',pside:'フランス軍',name:'パリの門の戦い',era:'1429年9月',par:10,map:MAPPM,pre:B12,units:mkUnitsPM,decor:decorPM,scene:()=>{},onTurn:turnPM,needCapt:true,winH:'引きあげた',gcol:'#98a85c',minR:.22,th:{Q:.98},
  vipAt:'u',onVip:async()=>{},vipLose:'ジャンヌを守れなかった',vipHist:'<b>この時代</b>名の知れた大将がつかまると、軍の元気はいっぺんになくなった。敵は、いつもジャンヌをねらっていた。',fallT:FALL12,stakes:true,wallY:true,stakeN:'堀をうめる',stakeP:'木のたばを投げこんだ！',onStake:umeT,
  bLose:'暗がりで、敵にかこまれてしまった',bHist:'<b>この時代</b>軍が引きあげるときは、いちばんあぶない。うしろから追われると、あわてた兵が、ばらばらになるからだ。',eauraT:'大将のはげまし',rally:true,rallyLabel:'兵をはげます',rallyTalk:RAL12,
  tn:{P:'平地',F:'林',Q:'パリの城壁',R:'水の堀',Y:'浅い所',o:'水のない堀',g:'うめた堀',u:'引きあげる道'},top:{Q:['#b8ac90','#b4a88c'],R:['#33617e','#305c78'],Y:['#5a90a8','#568aa2'],o:['#75653f','#70603b'],u:['#fff08a','#ffec7c']},
  tx:{Q:'通れない。上の弓兵には、うめた堀の上から手がとどく',R:'深くて、わたれない',Y:'通れない。となりから木のたばを投げこむと、うまる',o:'進みにくい・守-1',g:'通れる。目の前の弓兵は、射られなくなる',u:'日ぐれのあと、ジャンヌがここに着くと、引きあげられる'},
  note:'町を取ることはできない戦い。6ターンめに日がくれるまで、ジャンヌ（金の輪）を守って持ちこたえよう。そのあいだに、「浅い所」を3か所ともうめると、日ぐれのあとの追っ手が少なくなる。日がくれたら、下にあらわれる黄色い「引きあげる道」へ、ジャンヌをつれて行けば終わり。13ターンめまでにのがれよう。',
  goal:['6ターンめの日ぐれまで持ちこたえ、ジャンヌを黄色い「引きあげる道」へ','ジャンヌかゴークールが退く／13ターンめまでに引きあげられない'],
  fail:{unrest:{lines:[{bg:'parim:yoru',tag:['','パリの外'],sp:'gokur',right:1,t:'ジャンヌは助け出した。だが、のこった兵が、少なすぎる……。'}],msg:'引きあげることはできたが、兵の多くがもどらなかった。',hist:'じっさいの戦いでは、フランス軍の死者は500人ほど、けが人は1000人ほどともいわれる。'},senate:{lines:[{bg:'parim:yoru',tag:['','パリの外'],sp:'gokur',right:1,t:'引きあげるのに、手間どりすぎた。兵が、ばらばらになってしまった……。'}],msg:'引きあげるのに手間どるうちに、軍はちりぢりになってしまった。',hist:'じっさいには、暗くなると敵は深追いせず、フランス軍は、ラ・シャペルの村まで引きあげた。'}}},
""")
rep("const LOSETIP={","const LOSETIP={parimon:'ジャンヌは、日ぐれまで、水のない堀より下の、矢のとどきにくい所に置いておこう。5ターンめには、ほかの部隊も下の道へもどし始めて、日ぐれのあと、ジャンヌの左右を守りながら下がろう。',")
chapter("next:'つぎの章：パリの門","""{short:'第12章',sub:'第12章',name:'パリの門',year:'1429年 7月〜9月',pre:CH12,battle:'parimon',post:POST12,
  did:'ジャンヌは、パリのサントノレの門をせめたが、水の堀をこえられず、足に矢を受けて引きあげた。王は戦いをやめさせ、軍を解散した。',
  learn:'戦って取り返すか、話し合いで取りもどすか。ジャンヌと王は、同じ国を思いながら、ちがう道をえらんだ。そしてパリの人には、パリの人のおそれがあった。同じできごとも、立つ場所によって、ちがって見えるのである。',
  next:'つぎの章：冬の川（準備中）'}""")
save()
