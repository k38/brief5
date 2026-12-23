exec(open('chapters/lib.py').read())
# 人（dun/dus=デュノワ、eca=イングランドの隊長、mil/mi2=オルレアンの町の兵）
rep("const KN={","""const KN={
 dun:{c:'#2f6ad0',fl:'#f0c84a',hl:'bare',hr:'#5a3a22',hs:'bowl',w:'flag'},dus:{c:'#2f6ad0',fl:'#f0c84a',hl:'bare',hr:'#5a3a22',hs:'bowl',w:'bare'},duk:{c:'#2f6ad0',fl:'#f0c84a',hl:'bac',w:'sword'},
 eca:{c:'#b8281e',c2:'#23458f',hl:'bare',hr:'#8a6a3a',hs:'bowl',be:1,w:'bare'},mil:{c:'#4a7a9a',st:'#8a8478',dk:'#5a5248',hl:'bac',w:'axe'},mi2:{c:'#b88a3a',st:'#8a8478',dk:'#5a5248',hl:'bac',w:'axe'},jdr:{c:'#e8e4da',st:'#dfe4ea',dk:'#a8b0b8',hl:'bare',hr:'#4a3020',hs:'bob',w:'flag',sk:'#efc6a2'},""")
rep("const AR={","const AR={fy:{c:'#4a7a9a',h:'#5a4a3a',hl:'cap'},")
# 荷車の部隊（戦闘用）
rep("function niguruma(){return baked('nigu',()=>{","function niguruma(mt){return baked('nigu',()=>{")
i=s.index("function niguruma(mt)");j=s.index("\n",i);l=s[i:j];assert l.endswith("return g;});}");s=s[:i]+l[:-3]+",mt);}"+s[j:]
rep("if(u.cart){const c=gissha(mt);c.scale.setScalar(.74);c.position.z=.32;c.rotation.y=-.35;st.add(c);}","if(u.cart){const c=niguruma(mt),h=horse('dun',0,mt);c.scale.setScalar(.78);c.position.set(.02,0,.2);h.scale.setScalar(1.0);h.position.set(-.14,0,-.5);const q=new THREE.Group();q.add(c,h);q.rotation.y=-.42;st.add(q);}")
rep("<path d=\"M22 14 Q38 4 54 14 V36 H22Z\" fill=\"#7a8a3a\"/><path d=\"M19 16 Q38 3 57 16\" stroke=\"#1c1410\" stroke-width=\"4\" fill=\"none\"/>","<circle cx=\"30\" cy=\"23\" r=\"7\" fill=\"#d8c8a0\"/><circle cx=\"44\" cy=\"22\" r=\"8\" fill=\"#c8b48a\"/><path d=\"M22 27 H56 V37 H22Z\" fill=\"#8a6238\"/>")
rep("if(u.vip)tags.push(","if(u.noatk&&!u.vip)tags.push('旗を持ち、戦わない');if(u.vip)tags.push(")
# 地図
bef(" const labels=[",""" R.siege=grp(flagM(2.05,48.35,'en',2.0),flagM(2.5,46.9,'fr',1.8));R.siege.add(hring(1.9,47.9,'#ffd25a',.7));
 R.minami=grp(route([[1.33,47.59],[1.55,47.6],[1.9,47.72],[2.2,47.8]],bur(),.055),flagM(1.7,48.45,'en',2.0));R.minami.add(hring(1.33,47.59,'#ffffff',.5),hring(1.9,47.9,'#ff5a3c',.6));
""")
bef("L('ドンレミ',5.95,48.46","L('オルレアン',2.0,47.6,'big',.3,'siege'),L('オルレアン',1.95,48.12,'big',.3,'minami'),L('パリ',2.35,49.12,'hl',.3,'siege'),L('ロワール川',3.0,47.2,'',.2,'siege'),L('イングランド軍',1.2,48.55,'pv',.3,'siege|minami'),L('ブロワ',1.1,47.4,'hl',.2,'minami'),")
rep("loire:cm(","siege:cm(2.0,47.4,15,8),minami:cm(1.75,47.25,10,5.4),loire:cm(")
rep("orl:'f22',loire:'f22',","orl:'f22',siege:'f22',minami:'f22',loire:'f22',")
# 場面
bef("function scVoid()","""/* オルレアンの町の通り。base=食べ物がない町 nisin=知らせ yoru=ジャンヌが入る夜 */
function scOrle(){seed=851;const g=new THREE.Group();const sD=sky('#8a9ab0','#dcd8cc','#8a8478'),sN=sky('#0a0f20','#2a3450','#0c0e14');stars(sN);g.add(sD,sN);const sun=dayL(g,{sc:'#f4ecdc'}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#9a9282');for(let i=0;i<90;i++)g.add(mesh(box(rr(.2,.42),.012,rr(.16,.3)),M(i%2?'#8a8272':'#a8a08e'),rr(-2,2),.005,rr(-14,3),false));
 for(const x of [-1,1])for(let i=0;i<9;i++)g.add(place(mati((i*3+(x>0?2:0))%4),x*(2.75+(i%3)*.08),0,1.4-i*1.75,-x*Math.PI/2,rr(1.75,2.0)));g.add(place(joumon(2.6),0,0,-15.5,0,1.5));for(const s of [-1,1])g.add(place(jouheki(4,2.4),s*3.6,0,-15.6));g.add(place(kyokai(1),-3.4,0,-12.5,.3,2.2));
 const P=PH(g,['base','nisin','yoru']);const T=[];
 put(P.base,'w2',-.55,.8,HL-.55,1.38);put(P.base,'h3',.5,.7,HR+.5,1.44);put(P.base,'bo',-1.1,.0,HL-.5,1.2);put(P.base,'w1',1.15,-.7,HR+.4,1.38);put(P.base,'mil',-.35,-1.7,Math.PI,1.42);{const c=niguruma();place(c,1.0,0,-2.6,.6,1.3);P.base.add(c);c.scale.multiplyScalar(.95);for(const [x,z] of [[-.9,-1.5],[-1.25,-1.8]]){const k=new THREE.Group();cy(k,.16,.16,.34,'#7a5434',0,.17,0,0,0,0,9);cy(k,.165,.165,.03,'#3a3a3e',0,.26,0,0,0,0,9);place(k,x,0,z);P.base.add(k);}}
 put(P.nisin,'dus',-.4,.8,HL-.55,1.5);put(P.nisin,'mi2',.5,.75,HR+.5,1.44);put(P.nisin,'mil',1.2,-.2,HR+.4,1.42);put(P.nisin,'h4',-1.2,-.3,HL-.5,1.42);
 const r1=rider('jdr','white',{deco:1,flag:'jd'});place(r1,-.05,0,.1,Math.PI-.25,1.44);P.yoru.add(r1);const r2=rider('dun','black',{deco:1});place(r2,.95,0,-1.1,Math.PI-.1,1.44);P.yoru.add(r2);const CR=['w1','h4','w2','h3','w3','g2','h1','bo'];[[-.95,.35],[-1.2,-.5],[-1.0,-1.3],[-1.35,-2.0],[1.15,.35],[1.5,-.4],[1.6,-1.5],[-.6,-2.5],[1.3,-2.6],[.2,-3.0],[-1.3,-3.1],[.75,-3.6]].forEach(([x,z],i)=>put(P.yoru,CR[i%8],x,z,(x<0?HL-.25:HR+.25),CR[i%8]==='bo'?1.18:1.38));
 for(const [x,y,z] of [[-1.32,1.0,.15],[1.42,1.0,.2],[-1.2,1.05,-1.7],[1.45,1.05,-2.0],[-.4,1.05,-2.9]]){const t=torch();place(t,x,y,z,0,1.25);P.yoru.add(t);const l=z>-2.5?glowL(P.yoru,x*.8,y+.35,z+.25,.95,6,'#ffb070'):null;T.push([t,l]);}{const l=new THREE.PointLight('#ffe4c4',.75,9);l.position.set(0,2.4,4.4);P.yoru.add(l);}
 const cams={base:[0,.95,-.6,-.3,1.0,5.8],nisin:[0,.95,-.4,.3,.9,5.5],yoru:[0,1.1,-.8,-.3,1.0,6.1]};return scRet({g,fog:['#d4d0c4',10,46],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru';vis(sN,n);vis(sD,!n);sun.intensity=n?.16:.6;sun.color.set(n?'#8a9aff':'#f4ecdc');hemi.intensity=n?.4:.62;const f=n?'#1c2438':'#d4d0c4';this.fog=[f,10,46];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){if(P.yoru.visible){gallop(r1.userData.h,t*3,.2);gallop(r2.userData.h,t*3+2,.2);T.forEach(([q,l],i)=>{q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i));if(l)l.intensity=.9+.14*Math.sin(t*9+i);});}}});}
/* 橋と、とりでトゥレル。base=取られたとりで yobu=橋の上からよびかける */
function scTorel(){seed=861;const g=new THREE.Group();const sD=sky('#6a94c0','#f0e4cc','#7a8a7a');g.add(sD);dayL(g,{sp:[-6,9,5]});const w=water(120,70,'#4a7c98');w.position.set(0,-.9,-16);g.add(w);
 const br=(z0,z1)=>{for(let z=z0;z>z1;z-=.7){g.add(mesh(box(2.7,.22,.68),M('#b4aa94'),0,-.11,z-.34));for(const s of [-1,1])g.add(mesh(box(.2,.5,.68),M(Math.round(z*10)%2?'#a89e88':'#aea48e'),s*1.35,.2,z-.34));}for(let z=z0-1;z>z1;z-=2.6)g.add(mesh(box(3.3,1.7,.8),M('#9a907c'),0,-.95,z));};br(4,-3.0);br(-5.6,-10.5);
 /* こわされたアーチ */for(const [x,z,r] of [[-.8,-3.1,.3],[.5,-3.15,-.2],[.9,-5.4,.4],[-.4,-5.45,.1]])g.add(mesh(box(.5,.24,.4),M('#a0967f'),x,-.18,z));for(let i=0;i<6;i++){const m=mesh(box(.1,.08,1.5),M('#6a4c30'),-1+i*.4,-.05,-3.0-(i%2)*.25);m.rotation.x=(i%2)*.14;g.add(m);}
 const F=new THREE.Group();for(const s of [-1,1])F.add(place(maruto(3.6,.95,'#5a5f74'),s*1.75,-.4,0));F.add(place(jouheki(2.4,2.7,'#aaa28e'),0,0,0));bx(F,1.1,1.4,.1,'#2e241c',0,.7,.25);for(let i=0;i<4;i++)bx(F,.04,1.4,.03,'#5a4a3a',-.4+i*.27,.7,.31);for(const [x,y,z] of [[-1.75,4.0,.2],[1.75,4.0,.2]])F.add(place(hata('en'),x+.2,y-.9,z+.8,0,1.5));place(F,0,0,-11.2);g.add(F);const bank=mesh(box(70,1.6,14),M('#8a9a5c'),0,-1.0,-21);g.add(bank);for(let i=0;i<18;i++)g.add(place(zoki(rr(1.5,2.4)),(i%2?1:-1)*rr(5,17),-.2,rr(-22,-16)));for(let i=0;i<5;i++)g.add(place(tento('#e8e0cc','#8a3a30'),(i-2)*2.4+(i>1?3:-3),-.2,-15.5,0,1.1));
 const P=PH(g,['base','yobu']);put(P.base,'eca',-.35,.75,HL-.6,1.5);put(P.base,'esh',.5,.65,HR+.5,1.44);put(P.base,'ea',1.1,-.3,HR+.4,1.42);put(P.base,'ec',-1.0,-.3,HL-.5,1.42);
 put(P.yobu,'jds',-.35,.55,.25,1.4);put(P.yobu,'aul',.55,.8,.0,1.48);{const h=hata('jd');place(h,-.75,0,.35,.15,1.5);P.yobu.add(h);}for(const [x,k] of [[-1.05,'ea'],[0,'esh'],[1.0,'eb']])put(P.yobu,k,x*.8,-10.5,Math.PI,1.42,2.45);
 const cams={base:[0,1.05,-1.2,-.3,1.0,6.0],yobu:[0,1.25,-1.6,.35,1.2,6.2]};return scRet({g,fog:['#e4dccc',18,70],cams,on(v){const y=v==='yobu';vis(P.yobu,y);vis(P.base,!y);},update(){}});}
/* 雪のこる野原の、荷車のかこみ（ニシンの戦い） */
function scNisin(){seed=871;const g=new THREE.Group();g.add(sky('#8a9cb4','#e4e0d4','#8a8a80'));dayL(g,{sc:'#f0ece0'});flatGround(g,'#a8a07c');okaRow(g,6,-52,-44,-34,34,'#98988a');for(let i=0;i<26;i++)g.add(place(pine(rr(1.4,2.2)),(i%2?1:-1)*rr(6,16),0,rr(-22,-8)));
 for(let i=0;i<9;i++){const a=-1.2+i*.3,c=niguruma();place(c,Math.sin(a)*4.2,0,-5.6+Math.cos(a)*2.4-1.6,a+Math.PI/2,1.35);g.add(c);}const taru=(x,z,y=0,rz=0)=>{const k=new THREE.Group();cy(k,.17,.17,.4,'#8a6038',0,.2,0,0,0,0,10);cy(k,.19,.19,.16,'#8a6038',0,.2,0,0,0,0,10);for(const h of [.07,.33])cy(k,.178,.178,.03,'#3a3a3e',0,h,0,0,0,0,10);place(k,x,y,z);k.rotation.z=rz;g.add(k);};
 for(const [x,z] of [[-.95,-.6],[-.55,-.85],[-1.25,-1.1],[.95,-.9],[1.3,-.6]])taru(x,z);taru(-.8,-.85,.4);taru(.55,.15,.17,1.5);for(let i=0;i<16;i++){const f=new THREE.Group();sp(f,.05,i%2?'#a8b8c4':'#8a9cac',0,0,0,2.0,.5,.8);bx(f,.05,.012,.09,'#7a8c9c',.11,0,0);place(f,.05+rr(-.35,.35),.03,.35+rr(-.3,.35),rnd()*6);g.add(f);}
 for(const [k,x,z,r] of [['ea',-1.3,-2.6,Math.PI],['ec',-.4,-2.9,Math.PI],['eb',.5,-2.8,Math.PI],['esh',1.3,-2.6,Math.PI]])put(g,k,x,z,r,1.42);g.add(place(hata('sg'),.1,0,-3.3,0,1.8));const cams={base:[0,.75,-1.0,-.35,1.3,5.8]};return scRet({g,fog:['#dcd8cc',14,60],cams,update(){}});}
/* ロワール川の岸。kou=軍が進む base=むこうに町 fune=舟が帆を上げる wataru=川上へ */
function scKawa(){seed=881;const g=new THREE.Group();const sD=sky('#6aa6de','#f6eed8','#88a068');g.add(sD);dayL(g,{sp:[-5,9,7]});flatGround(g,'#8fb460');const w=water(120,10,'#4f8ab4');w.position.set(0,.03,-9);g.add(w);g.add(mesh(box(60,.02,1.7),M('#b8a884'),0,.012,-.2,false));const bk=mesh(box(80,.5,14),M('#86a45c'),0,0,-21);g.add(bk);
 /* むこう岸の町 */const T=new THREE.Group();for(let i=0;i<9;i++)T.add(place(jouheki(2,1.5),-8+i*2,0,0));for(let i=0;i<6;i++)T.add(place(maruto(2.4,.5,i%2?'#5a6a8a':'#6a5a5a'),-8+i*3.2,0,.2));T.add(place(kyokai(1),1.0,0,-2.6,0,2.2));T.add(place(kyokai(),-4,0,-2.4,0,1.7));for(let i=0;i<13;i++)T.add(place(mati(i%4),-7+i*1.15,.2,-1.4-(i%3)*.8,0,1.35));place(T,-.4,.25,-16.2);g.add(T);for(let i=0;i<16;i++)g.add(place(zoki(rr(1.5,2.3)),(i%2?1:-1)*rr(4.4,14),i%3?0:.2,i%3?rr(-3.6,-2):rr(-20,-17)));kusa(g,50);
 const FN=[];const fn=(P,x,z,r,c)=>{const b=kogu();place(b,x,-.1,z,r,c);P.add(b);FN.push(b);return b;};const P=PH(g,['kou','base','fune']);
 const K=[];const rd=(k,c,x,z,o={})=>{const r=rider(k,c,o);place(r,x,0,z,HL-.45,1.42);r.userData.b=rnd()*6;P.kou.add(r);K.push(r);};rd('jdr','white',.15,.45,{deco:1,flag:'jd'});rd('auf','bay',-1.15,.1);put(P.kou,'aug',1.2,.55,HL,1.44);put(P.kou,'p2',1.45,-.25,HL,1.42);for(const x of [.6,-.9]){const c=niguruma();place(c,x,0,-1.25,HL,1.3);P.kou.add(c);}P.kou.add(place(usi(),-.1,0,-1.5,HL,1.25));P.kou.add(place(usi('#d8c8a8'),1.6,0,-1.5,HL,1.2));for(const [x,z] of [[-1.7,-1.0],[-1.5,-1.6],[-2,-1.4]])P.kou.add(place(hituji(),x,0,z,HL,1.3));
 put(P.base,'jds',-.45,.85,HL-.4,1.4);put(P.base,'dus',.45,.8,HR+.4,1.5);put(P.base,'aul',-1.2,-.1,HL-.5,1.46);put(P.base,'mil',1.2,-.2,HR+.5,1.42);{const c=niguruma();place(c,1.3,0,-1.5,.7,1.2);P.base.add(c);}
 fn(P.base,-1.5,-6.2,1.3,1.1);fn(P.fune,.9,-5.2,HL+.15,1.35);fn(P.fune,-1.7,-6.8,HL+.05,1.25);fn(P.fune,3.0,-7.4,HL+.1,1.25);put(P.fune,'jds',-.4,.85,-.35,1.4);put(P.fune,'dus',.45,.8,.3,1.5);put(P.fune,'h3',1.15,-.4,.2,1.42);const HF=hata('jd');place(HF,-.8,0,.55,Math.PI+.15,1.5);HF.rotation.y=.1;P.fune.add(HF);
 const cams={base:[0,1.0,-.9,-.3,1.0,5.8],kou:[0,1.0,-.9,.35,1.05,6.1],fune:[0,1.1,-1.4,.3,1.1,6.0]};return scRet({g,fog:['#eef0dc',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(T,k!=='kou');},update(t){FN.forEach((b,i)=>{b.rotation.z=Math.sin(t*1.3+i)*.03;b.position.y=-.1+Math.sin(t*1.1+i*2)*.02;});if(P.kou.visible)K.forEach(r=>gallop(r.userData.h,t*4+r.userData.b,.35));}});}
""")
rep("tabi:scTabi,","tabi:scTabi,orle:scOrle,torel:scTorel,nisin:scNisin,kawa:scKawa,")
# 立ち絵
bef(" louis:svgP(",""" dunois:svgP(kao('#e4b48e',24,30)+ita('#2f6ad0','',YURI(56,146,.8)+YURI(84,146,.8))+kamiS('#5a3a22','bowl')+mayu(1,3,'#3f2816')+me2('#4a6a7a',75,1)+hana()+kuti(1)),
 glasd:svgP(kao('#dba884',26,32)+ita('#8a3a2a')+kamiS('#4a3226','bowl')+mayu(-3,3.6,'#3a261a')+me(75,.85)+hana()+siwa+kuti(-3)+hige('#4a3226',3)),
 suffolk:svgP(kao('#e4b894',25,31)+ita('#b8281e','#23458f')+kamiS('#8a6a3a','bowl')+mayu(2,3.2,'#6a4e28')+me(75,.9)+hana()+siwa+kuti(1)+hige('#8a6a3a',2)),
""")
rep("aulon:'ドーロン',","aulon:'ドーロン',dunois:'デュノワ',suffolk:'サフォーク伯',glasd:'グラスデール',")
# 記録
yomi("荷車:にぐるま 川上:かわかみ 岸:きし 舟:ふね 帆:ほ 風:かぜ 塩づけ:しおづけ 総大将:そうだいしょう 降参:こうさん 援軍:えんぐん")
rep("['位','城',","['位','岸','舟','帆','風','城',")
people(""" dunois:{n:'デュノワ',y:'Jean de Dunois',k:'オルレアンを守る大将',t:'捕虜になったオルレアン公の、母のちがう弟。兄のいない町を、26歳くらいの若さで守っていた。このころは「オルレアンの私生児」とよばれ、のちにデュノワ伯となる。',ch:6,col:BL},
 suffolk:{n:'サフォーク伯',y:'William, Earl of Suffolk',k:'イングランド軍の大将',t:'包囲のはじめに総大将ソールズベリー伯がなくなったあと、タルボットたちとともに、包囲をつづけた。',ch:6,col:RD},
 glasd:{n:'グラスデール',y:'William Glasdale',k:'トゥレルを守る隊長',t:'橋のとりでトゥレルをまかされた、イングランドの騎士。ジャンヌのよびかけに、はげしい言葉で言い返した。',ch:6,col:RD}""")
chart(""" {h:700,nodes:{philippe2:[285,70],orleans:[70,240],bedford:[285,240],dunois:[70,410],suffolk:[285,410],jeanne:[70,580],glasd:[285,580]},rels:[
  {a:'orleans',b:'dunois',l:'兄と弟',ev:'houi',t:'兄は、アジャンクールで捕虜になってから14年、イングランドにとらわれたまま。町は、弟が守っていた。'},
  {a:'dunois',b:'suffolk',l:'戦う',ev:'houi',t:'デュノワは町の中から、サフォーク伯は、町をかこむとりでから、にらみ合った。'},
  {a:'bedford',b:'suffolk',l:'フランスをまかせる',ev:'houi',t:'ベッドフォード公は、パリからオルレアンの軍を支えていた。'},
  {a:'jeanne',b:'dunois',l:'出会う',ev:'hairu',t:'はじめは言い合いになった。けれどもデュノワは、このあと、ジャンヌをもっとも信じる仲間のひとりになる。'},
  {a:'suffolk',b:'glasd',l:'橋をまかせる',ev:'houi',t:'橋のとりでトゥレルは、グラスデールが守ることになった。'},
  {a:'jeanne',b:'glasd',l:'降参をよびかける',ev:'hairu',t:'ジャンヌは橋の上から、国へ帰るようによびかけた。答えは、ひどい悪口だった。'},
  {a:'bedford',b:'philippe2',l:'意見が分かれる',ev:'nisin',t:'オルレアンをブルゴーニュ公にあずける話を、ベッドフォード公はことわった。フィリップは、兵を引きあげさせたという。'}]}""")
events(""" {id:'houi',ch:6,y:'1428年 10月12日',n:'オルレアンの包囲',img:'torel',t:'イングランド軍がオルレアンの町をせめ、川にかかる橋の南のとりでトゥレルを取った。町のまわりに、つぎつぎにとりでがきずかれた。'},
 {id:'nisin',ch:6,y:'1429年 2月12日',n:'ニシンの戦い',img:'nisin',t:'オルレアンの軍が、イングランド軍の食べ物の荷をおそったが、荷車のかこみと長弓にやぶれた。荷の中に塩づけのニシンが多かったので、この名がついた。'},
 {id:'hairu',ch:6,y:'1429年 4月29日',n:'オルレアンに入る',b:1,img:'orle:yoru',t:'食べ物の荷が町にとどき、ジャンヌは夜、デュノワとならんで町へ入った。包囲が始まってから、およそ半年がたっていた。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH6=[
 {bg:'map:siege',tag:['1428年 10月','オルレアン'],t:'話を、半年前にもどそう。ロワール川の北の岸にあるオルレアンは、王太子の土地を守る、いちばん大切な町。その前に、イングランド軍がすがたを見せた。'},
 {bg:'torel',tag:['1428年 10月','とりで　トゥレル'],ev:'houi',pp:['suffolk'],t:'町の南には、川をわたる長い橋がある。イングランド軍は、橋のはしに立つとりで、トゥレルをうばった。町の人は橋の一部をこわして、敵を食い止めた。'},
 {bg:'torel',sp:'suffolk',t:'総大将が大砲の弾にたおれた。だが、包囲はやめぬ。まわりにとりでをきずき、食べ物の道をふさぐのだ。町は、いずれ自分から門を開く。'},
 {bg:'orle:nisin',tag:['1428年 冬','オルレアンの町'],pp:['dunois'],t:'町を守る大将は、デュノワ。イングランドに捕虜になっている、オルレアン公の弟である。'},
 {bg:'orle:nisin',sp:'dunois',t:'兄上は、もう13年も帰れない。せめてこの町だけは、わたしが守りぬく。'},
 {bg:'nisin',tag:['1429年 2月12日','町の北の野原'],ev:'nisin',t:'デュノワたちは、敵の食べ物の荷をねらって、町から打って出た。ところが、敵は荷車をならべて壁をつくり、長弓でまちかまえていた。荷の中身は、塩づけのニシンだった。'},
 {bg:'nisin',bgm:'senate',t:'フランス軍は、大敗した。デュノワも、足に傷を負って町へもどる。'},
 {bg:'orle',tag:['1429年 春','オルレアンの町'],sp:'onna',t:'パンが、また小さくなったよ。このままじゃ、子どもたちに食べさせるものがなくなってしまう。'},
 {bg:'orle',t:'町の人は、敵の味方であるブルゴーニュ公に、町をあずけることまで考えた。けれども、イングランド側がことわる。望みは、消えかけていた。'},
 {bg:'orle',sp:'murabito',right:1,t:'なあ、聞いたか？ ロレーヌから来た娘が、この町を救うと言っているらしい。神さまのお使いだとか……。'},
 {bg:'kawa:kou',tag:['1429年 4月27日','ブロワの町を出る'],t:'そのころジャンヌは、食べ物を運ぶ軍とともに、ブロワを出発していた。荷車には麦、うしろには牛や羊。神父たちが歌をうたいながら、先頭を歩いた。'},
 {bg:'kawa:kou',sp:'jeanne',t:'きたない言葉は禁止です。人のものを、ぬすむのもだめ。お祈りをして、きれいな心で戦いましょう！'},
 {bg:'map:minami',tag:['1429年 4月','ブロワからオルレアンへ'],t:'ジャンヌは、敵のいる北の岸を、まっすぐ進むつもりだった。ところが大将たちは、だまって、川の南の岸を進んでいた。'},
 {bg:'kawa',tag:['1429年 4月29日','ロワール川の南の岸'],sp:'jeanne',t:'町が、川のむこうにある……！ どうして、こちらの岸を通ったんですか！'},
 {bg:'kawa',sp:'dunois',right:1,t:'わたしが決めた。経験のある大将たちも、同じ考えだ。北の岸には、敵の強いとりでが、いくつもならんでいる。'},
 {bg:'kawa',sp:'jeanne',t:'わたしをだましたつもりでしょうけど、だまされたのは、あなたたちのほうです。わたしがたよっているのは、もっと、たしかな知恵なんですから。'},
 {work:'watasu'},
 {bg:'kawa',tag:['1429年 4月29日','ロワール川の南の岸'],sp:'dunois',right:1,t:'川上の村シェシーに、舟を集める手はずだ。だが、風が悪い。むかい風では、帆をはっても、舟は川をのぼれない。'},
 {bg:'kawa',sp:'jeanne',t:'少しだけ、待ってください。きっと、風は変わります。'},
 {bg:'kawa:fune',t:'すると、本当に風の向きが変わった。舟は帆をいっぱいにふくらませ、川をのぼっていく。'},
 {bg:'kawa:fune',sp:'dunois',right:1,t:'……このときから、わたしは、あの娘に望みをかけるようになった。'},
 {bg:'kawa:fune',t:'デュノワは、25年以上たってから、この日のことをそう話している。'},
 {bg:'kawa:fune',tag:['1429年 4月29日','川をわたって'],t:'のこる問題は、ひとつ。北の岸の道のとちゅうに、敵のとりで、サン・ルーがある。デュノワは、町の兵に合図を送った。荷が通るあいだ、とりでの敵を引きつけてもらうのだ。'}
];
const POST6=[
 {bg:'orle:yoru',tag:['1429年 4月29日 夜','オルレアンの町'],ev:'hairu',t:'夜8時ごろ、ジャンヌはデュノワとならんで、町の門をくぐった。通りは、たいまつを手にした人で、うめつくされていた。'},
 {bg:'orle:yoru',sp:'onna',t:'来てくれた……本当に来てくれたよ！ ひと目見せて！ 馬にさわらせておくれ！'},
 {bg:'orle:yoru',t:'人が多すぎて、だれかのたいまつの火が、小さな旗にもえうつった。ジャンヌは、くるりと馬を回して近づき、あっというまに火を消してしまったという。'},
 {bg:'orle:yoru',sp:'dunois',right:1,t:'まだ、敵はひとりもへっていない。それなのに、町の人の顔が、まるでちがう。もう助かったような顔をしている……。'},
 {bg:'torel:yobu',tag:['1429年 4月30日','橋の上'],t:'つぎの日の夕方。ジャンヌは、こわれた橋のはしまで行って、トゥレルのイングランド兵に、大声でよびかけた。'},
 {bg:'torel:yobu',sp:'jeanne',t:'神さまの名において言います！ 降参して、国へ帰りなさい！ そうすれば、だれも死なずにすむんです！'},
 {bg:'torel:yobu',sp:'glasd',pp:['glasd'],right:1,t:'だまれ、牛飼い娘！ つかまえたら、火あぶりにしてやるからな！'},
 {bg:'torel:yobu',t:'戦わずに終わらせたいという願いは、とどかなかった。軍の多くは、舟が足りずに川をわたれず、いったんブロワへもどっている。町は、その軍が来る日を待った。'}
];
""")
bef("/* 上から見た野の図 */","""/* 上から見た川と町：北が上 */
const KW2D=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#9ab868"/><path d="M0 34 Q30 40 55 36 T100 30 V44 Q80 46 55 50 T0 48Z" fill="#4f8ab4"/><path d="M36 14 h26 v20 h-26z" fill="#d8c8a0" stroke="#6a5a44" stroke-width="2.4"/><path d="M41 18 h5 v5 h-5z M50 18 h6 v5 h-6z M43 26 h6 v4 h-6z M53 26 h5 v4 h-5z" fill="#b8523a"/><path d="M46 34 h5 v17 h-5z" fill="#a89a80"/><circle cx="48.5" cy="53" r="4" fill="#c8281e"/><circle cx="74" cy="26" r="3.4" fill="#c8281e"/><circle cx="28" cy="20" r="3.4" fill="#c8281e"/><circle cx="34" cy="8" r="3.4" fill="#c8281e"/>${i}</svg>`;
WORKS.watasu=async function(){const W=$('#wk');W.classList.add('on');const D='<div class="wkday">オルレアンへの道</div>',Y='#ffe27a';
 await wkAsk(D,'食べ物を、どうやって町へ入れる？','町は川の北。わたしたちは、川の南にいる。赤い丸は、イングランド軍のとりで。荷車は、数えきれないほどある。',[
  {k:'hasi',n:'橋をわたって、まっすぐ町へ',svg:KW2D(`<path d="M30 62 Q42 64 48 58" stroke="${Y}" stroke-width="3" fill="none"/><path d="M48 58 V36" stroke="${Y}" stroke-width="3" stroke-dasharray="4 3"/>`)},
  {k:'ok',n:'川上まで行き、舟でわたって東の門へ',svg:KW2D(`<path d="M30 60 H90 V40 M90 40 V20 Q80 14 64 22" stroke="${Y}" stroke-width="3" fill="none"/><path d="M85 38 h11 l-2 4 h-7z" fill="#6a4426"/>`)},
  {k:'kawa',n:'町の前で、荷車ごと川へ入る',svg:KW2D(`<path d="M62 62 V38" stroke="${Y}" stroke-width="3" fill="none"/><path d="M56 44 q3 -3 6 0 t6 0 M56 48 q3 -3 6 0 t6 0" stroke="#fff" stroke-width="1.6" fill="none"/>`)}],
  {hasi:'橋の入り口には、敵のとりでトゥレルがある。そのうえ、橋はとちゅうでこわれている。',kawa:'ロワール川は広く、春は水も多い。荷車も牛も、流されてしまう。'});
 await wkOk(D,'それしかない！','川上なら、敵のとりでは東に1つだけ。包囲のあみには、まだ、すきまがあった。');W.classList.remove('on');};
""")
# 戦い
bef("function spawnU(o,alt=[])","""/* ---------- 第6章 オルレアンへ：荷車を守って町へ ---------- */
const MAPOR=['RQQuuQQQ','RPPPPPPP','RPPPPPFP','RPPPPPQQ','RPPPPPQQ','RFPPPPPP','RPPPPPPF','RRPPFPPP','RRPPPPPP','RRPPPPPF'];
const enH=(id,x,y,o={})=>bu(Object.assign({side:'e',ban:'sg',id,name:'イングランドの重い歩兵',sk:'esh',x,y,mhp:18,atk:8,def:4,mov:4},o));
const enY=(id,x,y,o={})=>bu(Object.assign({side:'e',ban:null,id,name:'イングランドの長弓兵',sk:['ea','eb','ec'][id.charCodeAt(1)%3],x,y,mhp:14,atk:6,def:3,mov:3,mode:'snipe',rng:3,bow:4,bowT:'長弓！'},o));
function mkUnitsOR(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o));
 const a=[R({id:'hero',ld:1,noatk:1,name:'ジャンヌ',sk:'jdr',cav:1,col:'white',deco:1,ban:'jd',x:3,y:7,mhp:26,atk:0,def:5,mov:5}),
  R({id:'cart',vip:1,noatk:1,cart:1,name:'食べ物の荷車',sk:'mil',x:3,y:9,mhp:30,atk:0,def:3,mov:2}),
  R({id:'du',name:'デュノワ',sk:'duk',cav:1,col:'black',deco:1,ban:'or',x:4,y:6,mhp:28,atk:9,def:5,mov:5}),
  R({id:'k1',name:'フランスの騎士',sk:'fkn',cav:1,col:'bay',x:5,y:7,mhp:22,atk:8,def:5,mov:5}),R({id:'k2',name:'フランスの騎士',sk:'fk3',cav:1,col:'chest',x:2,y:7,mhp:22,atk:8,def:5,mov:5}),
  R({id:'g1',name:'弓兵',sk:'fy',x:4,y:8,mhp:18,atk:6,def:3,mov:4,pila:6,sling:true}),R({id:'g2',name:'荷を守る歩兵',sk:'mil',ban:'fr',x:2,y:8,mhp:22,atk:7,def:5,mov:4}),
  enH('e1',4,4),enH('e2',5,3),enH('e3',5,6,{mode:'hold'}),enY('y1',5,4),enY('y2',4,2)];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnOR(){
 const t=F.turn,E=(u,alt)=>spawnU(u,alt||[[u.x-1,u.y],[u.x,u.y+1],[u.x-1,u.y+1],[u.x-2,u.y]]);S.busy=true;
 if(t===3){await talk(T6A);const m=(id,sk,x)=>spawnU(bu({side:'r',id,name:'オルレアンの町の兵',sk,ban:id==='m1'?'or':null,x,y:1,mhp:20,atk:7,def:4,mov:4}),[[x-1,1],[x+1,1],[x+2,1],[x,2]]);m('m1','mil',3);m('m2','mi2',4);}
 if(t===4){await talk(T6B);E(enH('f1',6,5));E(enH('f2',7,5));}
 if(t===6)E(enH('h1',6,2));
 S.busy=false;render();
}
function decorOR(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 const w=water(26,40,'#3f7ea8');w.position.set(-W/2-12.1,.02,0);np(w);g.add(w);
 /* 町の城壁と東の門 */for(const x of [-2.5,2.0,3.5])ad(jouheki(1.6,1.5),x,0,-H/2+.55);ad(joumon(1.9),0,0,-H/2+.2,0,1.12);ad(maruto(2.1,.42,'#5a6a8a'),-1.75,0,-H/2+.5);ad(maruto(2.1,.42,'#5a6a8a'),1.7,0,-H/2+.5);ad(maruto(2.3,.5,'#6a5a5a'),4.4,0,-H/2+.4);for(let i=0;i<12;i++)ad(mati(i%4),-3.4+i*.72,0,-H/2-1.5-(i%3)*.8,0,1.1);ad(kyokai(1),1.6,0,-H/2-4.2,0,1.6);ad(hata('or'),-.95,1.0,-H/2+.75,0,1.0);
 /* とりで サン・ルー */{const p=wp(6,3),q=wp(7,4),cx=(p.x+q.x)/2,cz=(p.z+q.z)/2;ad(mesh(box(1.86,.5,1.86),M('#8a7650'),0,.25,0),cx,0,cz);for(const [x,z,r] of [[0,-.86,0],[0,.86,0],[-.86,0,Math.PI/2],[.86,0,Math.PI/2]]){const f=new THREE.Group();for(let i=0;i<9;i++){cy(f,.075,.085,.72,i%2?'#7a5a36':'#6a4c2c',-.8+i*.2,.36,0,0,0,0,6);const t=mesh(cone(.078,.16,6),M('#8a6a42'),-.8+i*.2,.8,0);f.add(t);}ad(f,cx+x,.3,cz+z,r);}ad(kyokai(),cx+.15,.45,cz+.1,0,.62);ad(hata('en'),cx-.6,.5,cz+.45,0,1.25);ad(hata('sg'),cx+.35,.5,cz+.6,0,1.1);}
 for(let i=0;i<46;i++)ad(rnd()<.25?pine(rr(1.2,1.7)):zoki(rr(1.2,1.9)),rr(W/2+.7,W/2+8),0,rr(-H/2-2,H/2+4));for(let i=0;i<10;i++)ad(zoki(rr(1.2,1.7)),rr(-W/2+2,W/2),0,rr(H/2+1.2,H/2+4));
 ad(kogu(),-W/2-1.2,-.1,2.6,.15,.95);ad(kogu(),-W/2-2.4,-.1,.2,.05,.95);ad(kogu(),-W/2+.6,-.1,H/2-.9,.6,.8);
}
""")
bef("const DUEL1=[","""const B6=[
 {t:'荷車の列が、川ぞいの道を動きだした。右手の丘に、とりでサン・ルー。イングランドの兵が、気づいて出てくる！'},
 {sp:'dunois',right:1,t:'敵をたおすのは、あとでいい。荷車を町の門まで通せば、わたしたちの勝ちだ！'},
 {sp:'jeanne',t:'わたしは、旗を持って走ります。みんな、旗についてきて！'}
];
const T6A=[
 {t:'そのとき、町の門が開いた。オルレアンの町の兵が、とりでに向かって打って出る！'},
 {sp:'murabito',t:'食べ物を通せ！ やつらを、とりでから出すな！'}
];
const T6B=[{sp:'suffolk',right:1,t:'町の兵は、おとりか。ねらいは、あの荷車だ。道をふさげ！'}];
const FALL6=[
 {t:'荷車が、門をくぐった。町の中から、わあっと声が上がる。'},
 {sp:'dunois',right:1,t:'敵は、とりでへ引きあげた。みな、よくやった！'}
];
const RAL6=[{sp:'jeanne',t:'こわがらないで！ 町の人が待っています。さあ、前へ！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 orle:{id:'orle',pside:'フランス軍',name:'オルレアンへの道',era:'1429年4月',par:8,map:MAPOR,pre:B6,units:mkUnitsOR,decor:decorOR,onTurn:turnOR,needCapt:true,winH:'とどけた！',gcol:'#86a858',
  vipAt:'u',onVip:async()=>{},vipLose:'食べ物の荷車を守れなかった',vipHist:'<b>この時代</b>城壁の高い町は、力ずくでは、なかなか落とせない。だから、かこんで食べ物の道をふさぎ、相手がうえて降参するのを待った。守る側にとって、食べ物は兵士と同じくらい大切だった。',fallT:FALL6,eauraT:'大将のはげまし',rally:true,rallyLabel:'旗をかかげる',rallyTalk:RAL6,
  tn:{P:'野原',F:'林',R:'ロワール川',Q:'城壁・とりで',u:'町の門'},top:{Q:['#a89a7c','#a49678']},
  note:'黄色い輪の「食べ物の荷車」を、いちばん上の「町の門」まで進めればよい。敵をすべてたおす必要はない。荷車は1ターンに2マスしか進めず、戦えない。長弓兵は、3マス先まで射てくるが、となりに味方がいると射られない。ジャンヌは旗を持ち、戦わない。となりの味方は攻撃が強くなり、1回だけ、となりの味方の戦意を回復できる。',
  goal:['「食べ物の荷車」（黄色い輪）を、町の門まで進める','荷車がやられる／ジャンヌ（金の輪）が退く'],
  fail:{unrest:{lines:[{bg:'kawa',tag:['','ロワール川の岸'],sp:'dunois',right:1,t:'荷はとどいた。だが、兵を失いすぎた……。これでは、つぎの戦いができない。'}],msg:'荷はとどいたものの、のこった兵はわずかだった。これでは、町を守りきれない。',hist:'じっさいには、町の兵がとりでサン・ルーの敵を引きつけているあいだに、荷は、ほとんど戦わずに町へ入った。'},senate:{lines:[{bg:'kawa',tag:['','ロワール川の岸'],sp:'dunois',right:1,t:'時間がかかりすぎた。西のとりでから、敵の大軍が来る！'}],msg:'道のとちゅうで手間どるあいだに、西のとりでから、敵の援軍が着いてしまった。',hist:'じっさいには、荷は4月29日のうちに町へとどいている。'}}},
""")
rep("const LOSETIP={","const LOSETIP={orle:'荷車だけを先に行かせないこと。デュノワと騎士で道の敵をかこみ、長弓兵には、早くとなりまで近づこう。荷車は、敵からはなれた川ぞい（左がわ）を通すと安全だ。',")
chapter("next:'つぎの章：オルレアンへ","""{short:'第6章',sub:'第6章',name:'オルレアンへ',year:'1428年 10月〜1429年 4月',pre:CH6,battle:'orle',post:POST6,
  did:'ジャンヌたちは、川上で舟に荷をのせ、敵のとりでの前を通って、うえに苦しむオルレアンの町へ食べ物をとどけた。',
  learn:'包囲された町が本当におそれるのは、敵の剣よりも、食べ物と望みがなくなること。荷車がとどけたのは麦や肉だったが、町の人は「助けが来た」という気持ちで、もう一度立ち上がる力を取りもどした。',
  next:'つぎの章：サン・ルーのとりで（準備中）'}""")
save()
