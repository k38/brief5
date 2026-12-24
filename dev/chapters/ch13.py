exec(open('chapters/lib.py').read())
rep("const KN={","const KN={al3:{c:'#b8281e',c2:'#23458f',hl:'bare',hr:'#5a3a24',hs:'bowl',w:'bare'},")
rep("['位','豆',","['位','冬','雪','豆',")
yomi("傭兵:ようへい 硝石:しょうせき 火薬:かやく 冬:ふゆ 雪:ゆき 署名:しょめい 子孫:しそん 復活祭:ふっかつさい")
rep("const ON={","const ON={marg:{c:'#4a6a4a',ap:1,zu:'#f4efe2'},")
# 地図
bef(" const labels=[",""" R.fuyu13=grp(route([[2.63,47.69],[2.4,47.08],[3.12,46.79],[3.33,46.56],[3.12,46.95],[3.02,47.18]],bur(),.05));R.fuyu13.add(hring(3.12,46.79,'#ffd25a',.4),hring(3.02,47.18,'#ff5a3c',.45),hring(2.4,47.08,'#ffffff',.4));
 R.haru13=grp(route([[2.38,47.77],[2.66,48.54],[2.71,48.87],[2.83,49.42]],'#ffffff',.05),flagM(2.2,48.86,'en',1.8),flagM(4.3,49.6,'bu',2.0),flagM(4.03,49.25,'fr',1.8));R.haru13.add(hring(2.83,49.42,'#ff5a3c',.55),hring(2.66,48.54,'#ffd25a',.4));
""")
bef("L('ドンレミ',5.95,48.46","L('ブールジュ',2.05,46.98,'hl',.2,'fuyu13'),L('サン・ピエール',3.55,46.72,'hl',.2,'fuyu13'),L('ラ・シャリテ',3.4,47.22,'big',.2,'fuyu13'),L('ムーラン',3.55,46.45,'hl',.2,'fuyu13'),L('ジアン',2.75,47.82,'hl',.2,'fuyu13'),L('ロワール川',3.35,47.5,'',.2,'fuyu13'),L('シュリー',2.1,47.7,'hl',.2,'haru13'),L('ムラン',2.95,48.48,'hl',.2,'haru13'),L('パリ',1.95,48.75,'pv',.2,'haru13'),L('コンピエーニュ',2.7,49.62,'big',.2,'haru13'),L('ランス',4.3,49.08,'hl',.2,'haru13'),L('ブルゴーニュ公の軍',4.1,49.85,'pv',.2,'haru13'),")
rep("paris12:cm(","fuyu13:cm(2.85,46.55,12,6.6),haru13:cm(3.0,48.1,17,9),paris12:cm(")
rep("kawa9:'f22',","kawa9:'f22',fuyu13:'f22',haru13:'f22',")
# 家の中：ブールジュのおかみさん／手紙
rep("const P=PH(g,['base','sisai','yado']);","const P=PH(g,['base','sisai','yado','burj','tega']);put(P.burj,'jos',-.42,.8,HL-.45,1.38);put(P.burj,'marg',.42,.75,HR+.5,1.4);put(P.burj,'w1',1.15,.05,HR+.5,1.36);put(P.burj,'w2',.5,-.8,Math.PI+.2,1.36);put(P.burj,'g2',-1.2,-.4,HL-.5,1.36);it(P.burj,-1.3,-1.3,.6);{const t=new THREE.Group();bx(t,1.25,.06,.6,'#6a4426',0,.62,0);for(const a of [-1,1])for(const b of [-1,1])bx(t,.06,.62,.06,'#5a3a22',a*.55,.31,b*.23);bx(t,.4,.012,.28,'#fbf6e4',.12,.658,.02,0,-.1);for(let i=0;i<5;i++)bx(t,.28,.006,.012,'#4a4438',.12,.668,-.07+i*.045,0,-.1);cy(t,.045,.055,.08,'#2a2a34',.46,.69,-.1);cy(t,.03,.035,.16,'#f4ecd8',-.42,.73,-.05);sp(t,.022,'#ffd070',-.42,.84,-.05,1,1.7,1);place(t,.1,0,.35,0,1.05);P.tega.add(t);const q=glowL(P.tega,-.3,1.3,.6,.7,4);}put(P.tega,'jds',-.5,-.35,Math.PI-.35,1.4);put(P.tega,'p2',.55,-.35,Math.PI+.3,1.46);put(P.tega,'aul',1.3,-1.0,HR+.5,1.48);")
rep(",yado:[0,.85,-.3,-.3,.8,5.3]};return scRet({g,fog:['#2a2018'",",yado:[0,.85,-.3,-.3,.8,5.3],burj:[0,.85,-.3,.3,.8,5.3],tega:[0,.85,-.2,-.25,1.25,5.2]};return scRet({g,fog:['#2a2018'")
# 大広間：貴族になる
rep("'roche','konpi']);","'roche','konpi','kizo']);put(P.kizo,'c7',.42,.65,HR+.45,1.44);{const j=put(P.kizo,'jds',-.45,.8,HL-.4,1.38,-.17);j.rotation.order='YXZ';j.rotation.x=-.2;}put(P.kizo,'h3',-1.3,-.2,HL-.5,1.42);put(P.kizo,'h4',-.85,-1.1,HL-.6,1.42);put(P.kizo,'latr',1.3,-.4,HR+.5,1.48);put(P.kizo,'n2',.5,-1.7,Math.PI+.2,1.42);")
rep("konpi:[0,.95,-.5,-.25,.9,5.6],","konpi:[0,.95,-.5,-.25,.9,5.6],kizo:[0,.95,-.5,.3,.9,5.6],")
# 場面
bef("function scVoid()","""/* 冬の戦い。base=堀のふちに5人 nori=木のたばの橋 cha=雪のラ・シャリテ sari=のこした大砲 deru=春の出発 mura=ムランの堀 */
function scFuyu(){seed=981;const g=new THREE.Group();const sA=sky('#7a98b8','#f0dcc0','#8a8a6a'),sW=sky('#76889c','#d8e0e8','#9aa4ac'),sH=sky('#6ab0e8','#f6f2dc','#8ab06a'),sE=sky('#5a70a8','#ffd08a','#8a8060');g.add(sA,sW,sH,sE);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#98a05a');const SP=mesh(new THREE.PlaneGeometry(160,160).rotateX(-Math.PI/2),M('#e6edf4'),0,.012,-20,false);SP.receiveShadow=true;g.add(SP);okaRow(g,7,-58,-50,-38,38,'#98a48a');
 /* 小さな町と堀 */const T=new THREE.Group();g.add(T);const wc='#b8a888';for(let i=0;i<9;i++){if(i===4)continue;T.add(place(jouheki(2.3,2.3,wc),-9.2+i*2.3,0,-9));}for(const x of [-6.9,6.9])T.add(place(maruto(3.0,.65,'#6a5040'),x,0,-8.9));T.add(place(joumon(2.4),0,0,-9,0,1.15));T.add(place(kyokai(1),3.0,.2,-14,0,2.0));for(let i=0;i<13;i++)T.add(place(mati(i%4),-7.5+i*1.25,.1,-11-(i%2)*1.2,0,1.5));T.add(mesh(box(40,.02,2.1),M('#5a4a32'),0,.016,-6.2,false));{const w=water(40,1.5,'#4a6a78');w.position.set(0,.045,-6.2);T.add(w);}
 const DF=new THREE.Group();T.add(DF);for(const [x,k] of [[-3.6,'bsh'],[-1.9,'h4'],[2.0,'bsh'],[3.7,'h3']])DF.add(place(soldier(k),x,2.2,-8.85,Math.PI,1.42));DF.add(place(hata('bu'),-2.7,2.9,-8.6,0,1.4));
 const FN=new THREE.Group();g.add(FN);for(let i=0;i<15;i++){const f=new THREE.Group();for(let k=0;k<6;k++)cy(f,.035,.035,1.1,k%2?'#8a6238':'#7a5430',0,Math.sin(k)*.07,Math.cos(k)*.07,0,0,Math.PI/2,5);place(f,-.1+rr(-.12,.12),.12+(i%2)*.06,-5.3-i*.13,rr(-.15,.15));FN.add(f);}
 WD=WD_A;const AK=new THREE.Group(),MI=new THREE.Group();for(let i=0;i<14;i++)AK.add(place(zoki(rr(1.6,2.4)),(i%2?1:-1)*rr(4.2,13),0,rr(-6,-1)));AK.add(place(zoki(2.1),-2.3,0,-4.2),place(zoki(1.9),2.7,0,-3.9));WD=WD_N;for(let i=0;i<14;i++)MI.add(place(zoki(rr(1.6,2.4)),(i%2?1:-1)*rr(4.2,13),0,rr(-20,-1)));g.add(AK,MI);
 /* 雪のラ・シャリテ */const C=new THREE.Group();g.add(C);{const w=water(110,8,'#5a7484');w.position.set(0,.05,-9);C.add(w);C.add(mesh(box(110,.5,12),M('#dfe7ee'),0,.02,-19));for(let i=0;i<11;i++)C.add(place(jouheki(2.3,2.8,'#a8a290'),-11.5+i*2.3,.25,-14.2));for(const x of [-9,-3.4,3.4,9])C.add(place(maruto(4.0,.75,'#dfe7ee'),x,.25,-14.1));for(let i=0;i<15;i++){const h=place(mati(i%4),-9+i*1.3,.9,-16.2-(i%3)*1.2,0,1.6);C.add(h);}C.add(place(kyokai(1),1.2,1.0,-20,0,3.0));for(const x of [-6,-4.2,-2.4,-.6]){C.add(mesh(box(.5,1.0,1.0),M('#9a9484'),x-3,.4,-9));}C.add(mesh(box(9,.18,1.0),M('#a8a290'),-7.5,1.0,-9));}
 for(let i=0;i<12;i++)C.add(place(pine(rr(1.6,2.4)),(i%2?1:-1)*rr(4.4,12),0,rr(-4.5,0)));for(let i=0;i<9;i++){const m=mesh(sph(rr(.2,.45),7,5),M('#f2f6fa'),(i%2?1:-1)*rr(1.8,4.5),.02,rr(-4,1.5));m.scale.y=.45;C.add(m);}
 const P=PH(g,['base','nori','cha','sari','deru','mura']);
 put(P.base,'jds',-.35,-.1,HL-.75,1.4);{const h=hata('jd');place(h,-.95,0,-.7,.12,1.55);P.base.add(h);const a=rider('auk','bay',{deco:1});place(a,.75,0,.35,HR+.55,1.42);P.base.add(a);}for(const [k,x,z] of [['fsh',-1.35,-1.7],['mil',.1,-2.4],['fy',1.2,-2.1],['mi2',-.4,-3.3]])put(P.base,k,x,z,.05,1.42);
 {const h=hata('jd');place(h,-.75,0,-1.0,.12,1.55);P.nori.add(h);put(P.nori,'jds',-.4,.2,.15,1.4);}for(const [k,x,z,y] of [['mil',.05,-6.0,.22],['fsh',-.15,-7.3,.1],['mi2',.3,-4.2,0],['fs3',-.7,-3.4,0],['mil',1.0,-2.6,0],['fsh',.75,-.4,0],['fy',1.6,-1.4,0],['mi2',-1.5,-1.9,0]])put(P.nori,k,x,z,.05,1.42,y);
 put(P.cha,'jds',-.35,.7,.3,1.4);put(P.cha,'al3',.7,.45,HR+.6,1.5);put(P.cha,'mil',-1.35,-.3,HL-.3,1.42);{const q=kagari(1.0);place(q,.35,0,-1.6);P.cha.add(q);const c=taihou();place(c,-1.0,0,-2.6,.1,1.4);P.cha.add(c);}for(const [k,x,z,r] of [['mi2',1.2,-1.7,HR],['fy',-.3,-2.2,Math.PI-.3],['fsh',.9,-2.6,Math.PI+.3]])put(P.cha,k,x,z,r,1.42);for(const x of [-2.7,2.8])P.cha.add(place(tento('#eef2f6','#5a6a8a'),x,0,-3.4,0,1.7));
 {const c=taihou();place(c,.55,.0,-.9,.5,1.6);P.sari.add(c);for(const [x,y,z,r] of [[.5,.42,-1.0,.22],[.9,.1,-.4,.28],[.1,.08,-.5,.26]]){const m=mesh(sph(r,7,5),M('#f4f8fb'),x,y,z);m.scale.y=.5;P.sari.add(m);}const c2=taihou();place(c2,2.0,0,-2.6,-.3,1.5);P.sari.add(c2);const r=rider('jdr','white',{});place(r,-.75,0,.3,HL+.2,1.42);P.sari.add(r);for(const [k,x,z] of [['mil',-1.7,-1.1],['fy',-.6,-1.9],['mi2',.6,-2.8]]){const m=put(P.sari,k,x,z,HL+.1,1.42);m.rotation.order='YXZ';m.rotation.x=-.12;}}
 const K=[];for(const [k,c,x,z,o] of [['jdr','white',-.25,.45,{deco:1,flag:'jd'}],['auk','bay',.85,-.4,{}],['fkn','chest',-1.2,-.7,{}],['fk2','grey',.15,-1.6,{}],['fk3','dun',1.4,-2.0,{}]]){const r=rider(k,c,o);place(r,x,0,z,Math.PI-.3,1.42);r.userData.b=rnd()*6;P.deru.add(r);K.push(r);}P.deru.add(place(maruto(4.2,1.0,'#4e5870'),-2.4,0,-14),place(maruto(4.2,1.0,'#4e5870'),2.4,0,-14),place(jouheki(4.2,3.0,'#d0c6ae'),0,0,-14));
 {const j=put(P.mura,'jds',-.15,.45,.25,1.4);const h=hata('jd');place(h,.75,0,-.35,.1,1.5);P.mura.add(h);const w=horse('white',1);place(w,-1.35,0,-1.3,2.2,1.45);P.mura.add(w);}const PT=petals(g,50,'#ffe9a8',3),PM=g.children[g.children.length-1];const SF=petals(g,130,'#ffffff',6),SN=g.children[g.children.length-1];
 const cams={base:[0,1.05,-1.4,-.3,1.1,6.1],nori:[0,1.2,-2.6,.3,1.25,6.5],cha:[0,1.15,-1.8,.3,1.15,6.2],sari:[0,.95,-1.0,-.3,1.1,5.9],deru:[0,1.05,-1.2,.3,1.05,6.1],mura:[0,1.05,-1.8,-.3,1.2,6.0]};
 return scRet({g,fog:['#ead8c0',18,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const w=k==='cha'||k==='sari',h=k==='deru',e=k==='mura',a=!w&&!h&&!e;vis(sW,w);vis(sH,h);vis(sE,e);vis(sA,a);vis(SP,w);vis(SN,w);vis(C,w);vis(T,a||e);vis(DF,a);vis(FN,k==='nori');vis(AK,a);vis(MI,h||e);vis(PM,e);sun.intensity=w?.55:e?.75:.85;sun.color.set(w?'#e8f0ff':e?'#ffd098':'#fff0d4');hemi.intensity=w?.66:.62;const f=w?'#d4dde6':h?'#f0f0de':e?'#f4d8a8':'#ead8c0';this.fog=[f,w?12:18,w?50:75];if(scene.fog&&cur===this){scene.fog.color.set(f);scene.fog.near=this.fog[1];scene.fog.far=this.fog[2];}},update(t){if(SN.visible)SF(t);if(PM.visible)PT(t*.4);if(P.deru.visible)K.forEach(r=>gallop(r.userData.h,t*4+r.userData.b,.3));}});}
""")
rep("parim:scParim,","parim:scParim,fuyu:scFuyu,")
# 立ち絵
bef(" louis:svgP(",""" marg:svgP(`<path d="M32 150 C28 90 36 34 70 32 C104 34 112 90 108 150Z" fill="#f4efe2"/>`+kao('#eec09a',23,29)+humei('#4a6a4a','#e8dcc0')+`<path d="M44 66 C42 42 56 34 70 34 C84 34 98 42 96 66 C90 50 80 46 70 46 C60 46 50 50 44 66Z" fill="#f4efe2"/>`+mayu(1,2.4,'#7a6a58')+me2('#5a4a3a',76,1)+hana()+siwa+kuti(3)),
 grese:svgP(kao('#d8a47a',26,31)+ita('#5a5a4a','#8a2a2a')+kamiS('#4a4038','bowl')+mayu(-2,3.6,'#2a221c')+me(76,.88)+hana()+siwa+kuti(1)+hige('#4a4038',3)),
 albre2:svgP(kao('#eabd98',23,30)+ita('#b8281e','#23458f')+kamiS('#5a3a24','bowl')+mayu(0,2.8,'#3a2618')+me(75,.98)+hana()+kuti(0)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',marg:'マルグリット',grese:'グレサール',albre2:'若いダルブレ',")
# 記録
people(""" marg:{n:'マルグリット',y:'Marguerite La Touroulde',k:'ブールジュの家のおかみさん',t:'ジャンヌをしばらく家にとめ、いっしょに食事をし、教会へも通った。のちの裁判のやり直しで、ふだんのジャンヌのようすを語った。',ch:13,col:GD},
 albre2:{n:'若いダルブレ',y:"Charles II d'Albret",k:'冬の戦いの大将',t:'アジャンクールで命を落とした大元帥ダルブレの息子。ジャンヌといっしょに、ロワール川の上流の町をせめた。',ch:13,col:BL},
 grese:{n:'グレサール',y:'Perrinet Gressart',k:'傭兵の隊長',t:'お金でやとわれて戦う兵の隊長。ブルゴーニュの側に立ち、1423年からラ・シャリテの町をおさえていた。守りのうまい、手ごわい相手だった。',ch:13,col:RD}""")
chart(""" {h:700,nodes:{marg:[70,70],aulon:[285,70],jeanne:[180,240],charles7:[70,410],albre2:[285,410],grese:[285,580]},rels:[
  {a:'marg',b:'jeanne',l:'家にとめる',ev:'burju',t:'マルグリットの家で、ジャンヌは、ふつうの娘のように、おしゃべりをして笑った。'},
  {a:'aulon',b:'jeanne',l:'引けと、うったえる',ev:'sanpi',t:'5人たらずで堀のふちに立つジャンヌを見て、傷ついたドーロンは、馬でかけつけた。'},
  {a:'charles7',b:'jeanne',l:'貴族にする',ev:'kizoku',t:'王は、ジャンヌと家族を貴族にした。けれども、新しい軍は、あたえなかった。'},
  {a:'albre2',b:'jeanne',l:'ともにせめる',ev:'sanpi',t:'14年前にアジャンクールで死んだ、大元帥の息子だった。'},
  {a:'albre2',b:'grese',l:'戦う',ev:'charite',t:'雪の中の1か月。グレサールは、町を守りぬいた。'}]}""")
events(""" {id:'burju',ch:13,y:'1429年 秋',n:'ブールジュの家',img:'heya:burj',t:'軍が解散したあと、ジャンヌはブールジュの町で、マルグリットの家にとまった。馬と槍はうまかったが、ほかのことでは、ごくふつうの娘だったという。'},
 {id:'sanpi',ch:13,y:'1429年 11月4日ごろ',n:'サン・ピエールの町',img:'fuyu',t:'サン・ピエール・ル・ムーティエの町。一度は失敗した攻撃を、ジャンヌがやり直させ、町を取った。ジャンヌがせめ落とした、さいごの町になった。'},
 {id:'riom',ch:13,y:'1429年 11月9日',n:'リオンの町への手紙',img:'heya:tega',t:'火薬や矢を送ってほしいとたのんだ手紙。ジャンヌが自分の手で「Jehanne」と書いた、いちばん古い署名がのこっている。'},
 {id:'charite',ch:13,y:'1429年 11月24日〜12月',n:'ラ・シャリテの失敗',img:'fuyu:cha',t:'雪と、足りない食べ物に苦しみ、およそ1か月で町のかこみをといた。'},
 {id:'kizoku',ch:13,y:'1429年 12月',n:'貴族になる',img:'hiro:kizo',t:'シャルル7世が、ジャンヌと、その両親、兄弟、子孫までを貴族にした。兄弟は「デュ・リス（ゆりの）」と名のるようになる。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH13=[
 {bg:'map:fuyu13',tag:['1429年 秋','ロワール川の南'],t:'軍は解散し、仲間は、ちりぢりになった。ジャンヌは、王の宮廷の人びとにつれられて、ブールジュの町へうつる。何もしない毎日が、はじまった。'},
 {bg:'heya:burj',tag:['1429年 秋','ブールジュの家'],ev:'burju',pp:['marg'],sp:'marg',right:1,t:'ジャンヌ、町の女の人たちが、祈りのじゅずを持ってきたよ。あんたにさわってもらうと、ご利益があるんだって！'},
 {bg:'heya:burj',sp:'jeanne_o',t:'あはは！ おかみさんが、さわってあげて。おかみさんの手だって、わたしの手だって、おんなじですよ！'},
 {bg:'heya:burj',t:'人は、ジャンヌを聖女とあがめ、あるいは魔女とおそれた。けれども、家でいっしょにくらしたマルグリットが見たのは、よく笑い、よく祈る、ひとりの娘だった。'},
 {bg:'map:fuyu13',tag:['1429年 10月','ブールジュ'],pp:['grese','albre2'],t:'やがて王の側近たちは、ジャンヌに、パリとはまるで反対の仕事をあたえた。川の上流の町を、傭兵の隊長グレサールから取り返すのだ。大将は、アジャンクールで死んだ大元帥の息子、若いダルブレである。'},
 {bg:'fuyu',tag:['1429年 11月はじめ','サン・ピエールの町'],t:'さいしょの町サン・ピエールは、小さいが、深い堀に守られていた。攻撃は失敗。軍は、いっせいに引きあげる。かかとに傷を受けたドーロンは、つえにすがりながら、おどろいて目をこらした。'},
 {bg:'fuyu',t:'堀のふちに、まだ、ジャンヌが立っている。まわりにいる兵は、たった4、5人。ドーロンは、痛む足で馬に飛びのり、かけつけた。'},
 {bg:'fuyu',ev:'sanpi',sp:'aulon',right:1,t:'ひとりで、何をしている！ なぜ、みんなといっしょに引かないんだ！'},
 {bg:'fuyu',sp:'jeanne',t:'ひとりじゃありません。ここには、まだ5万の味方がいます。町を取るまで、わたしは、ここを動きません！'},
 {bg:'fuyu',t:'ジャンヌは、かぶとをぬいで、そう答えた。ドーロンには、やはり4、5人しか見えなかった。彼女に何が見えていたのか、それは、だれにもわからない。'},
 {bg:'fuyu',sp:'jeanne',t:'みんな、木のたばを！ 橋を作るんです！'},
 {bg:'fuyu:nori',t:'その声に、引いていた兵士たちが、もどってきた。堀はみるみるうまり、軍はその上をわたって、町へなだれこんだ。パリではできなかったことが、ここでは、できたのである。'},
 {bg:'heya:tega',tag:['1429年 11月9日','ムーランの町'],sp:'aulon',right:1,t:'つぎの町ラ・シャリテは、ずっと大きくて、守りもかたい。だが、火薬も矢も、サン・ピエールで使いはたしてしまった。王のそばの人たちからは、お金がとどかない。'},
 {bg:'heya:tega',sp:'jeanne',t:'もうすぐ、冬が来てしまう。……なんとかして、集めなくちゃ。'},
 {work:'syomei'},
 {bg:'heya:tega',ev:'riom',sp:'jeanne',t:'書けた！ ねえ、見てください。これ、わたしの名前ですよね！'},
 {bg:'heya:tega',t:'字を習ったことのないジャンヌは、手紙を書くとき、言葉を人に書き取ってもらった。けれどもこの日は、名前だけを、自分の手で書いた。ふるえる線の「Jehanne」は、いまもリオンの町にのこっている。'},
 {bg:'heya:tega',t:'クレルモンの町からは、硝石といおう、矢が届いた。ジャンヌのためにと、剣とおのもそえてあった。だが、リオンの町が約束した品物は、戦いにまにあわなかった。'},
 {bg:'fuyu:cha',tag:['1429年 12月','ラ・シャリテの町'],t:'11月の終わり、軍はラ・シャリテをかこんだ。町の中には、食べ物がたっぷりある。うえてこごえたのは、かこんでいるほうだった。'},
 {bg:'fuyu:cha',sp:'murabito',nm:'兵士',right:1,t:'パンは、もうない。大砲の火薬も、これでおしまいだ。指がこごえて、弓も引けねえよ。'},
 {bg:'fuyu:cha',sp:'jeanne',t:'町の人たちが、せっかく送ってくれたのに……。あきらめたく、ない。'},
 {bg:'fuyu:sari',ev:'charite',t:'およそ1か月。軍は、とうとう町をあきらめた。重い大砲は、雪の中にのこしていくしかなかった。パリにつづく、2度めの負けである。'},
 {bg:'hiro:kizo',tag:['1429年 12月','王の城'],ev:'kizoku',sp:'charles7',right:1,t:'ジャンヌよ。そなたと、そなたの父母、兄弟、そして子孫までを、貴族の身分とする。これまでのはたらきへの、わたしの感謝である。'},
 {bg:'hiro:kizo',sp:'jeanne',t:'ありがとうございます、陛下。……でも、わたしがお願いしたいのは、兵士です。まだ、戦いは終わっていません。'},
 {bg:'hiro:kizo',t:'農家の娘が、貴族になった。身分の決まったこの時代には、夢のような出世である。けれども王は、新しい軍のことは、何も言わなかった。'},
 {bg:'heya:tega',tag:['1430年 3月','シュリーの城'],t:'冬のあいだに、ブルゴーニュ公は軍をととのえていた。休戦が終われば、また、せめてくる。戴冠の町ランスからも、「町がねらわれている」と、おびえた知らせがとどいた。'},
 {bg:'heya:tega',sp:'jeanne',t:'手紙を書いてください。「門をしめて、待っていてください。もし敵が来ても、わたしが、すぐに行きます」と！'},
 {bg:'fuyu:deru',tag:['1430年 3月の終わり','シュリーの城'],t:'だが、王は動かない。ある日、ジャンヌは、少しの仲間だけをつれて城を出た。王には、わかれのあいさつもしなかったという。'},
 {bg:'fuyu:mura',tag:['1430年 4月','ムランの町'],t:'復活祭のころ。ジャンヌは、ムランの町の堀のふちにいた。のちの裁判で、彼女は、この場所で声を聞いたと語っている。'},
 {bg:'fuyu:mura',sp:'jeanne_o',nm:'ジャンヌ（のちの言葉）',t:'「聖ヨハネの祭りの前に、おまえはとらえられる。そうならなければならない。なげかずに、うけ入れなさい。神さまが、助けてくださる」。……声は、そう言いました。'},
 {bg:'fuyu:mura',sp:'jeanne_o',nm:'ジャンヌ（のちの言葉）',t:'それは、いつなのですか？ 何度もたずねました。でも、教えてはくれませんでした。もし、その時を知っていたら、わたしは行かなかったでしょう。'},
 {bg:'map:haru13',tag:['1430年 春','ムランの町'],hero:'jeanne',t:'聖ヨハネの祭りは、6月24日。あと、2か月あまりである。……それでも、ジャンヌは北へ向かった。コンピエーニュの町が、敵にかこまれようとしていた。'}
];
""")
bef("/* 上から見た野の図 */","""const TE2D=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#7a5c3e"/><path d="M0 14 H100 M0 34 H100 M0 54 H100" stroke="#6a4e32" stroke-width="1.6"/>${i}</svg>`;
const TEG='<path d="M26 10 h48 v50 h-48z" fill="#fbf6e4"/><path d="M33 20 h34 M33 27 h34 M33 34 h34 M33 41 h22" stroke="#6a5a48" stroke-width="2"/><circle cx="62" cy="52" r="5" fill="#b8281e"/>';
WORKS.syomei=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">冬のしたく　${n}/4</div>`;
 await wkAsk(D(1),'足りない物を、どうやって集める？','王のそばの人たちは、「お金がない」と言うばかり。いそがなければ、雪がふりはじめる。',[
  {k:'mura',n:'近くの村から、力ずくで取る',svg:TE2D('<path d="M22 60 V36 l22 -16 l22 16 V60Z" fill="#d8c6a0"/><path d="M18 38 l26 -20 l26 20z" fill="#a8803c"/><path d="M84 60 V20 M78 26 h12" stroke="#c4ccd4" stroke-width="4"/>')},
  {k:'ok',n:'味方の町に、手紙でたのむ',svg:TE2D(TEG)},
  {k:'matu',n:'王のお金が届くまで、春まで待つ',svg:TE2D('<text x="50" y="46" font-size="26" fill="#f4ecd8" text-anchor="middle">zzz</text>')}],
  {mura:'村の人には、何のかかわりもない。軍に物をうばわれるつらさは、ドンレミで、身にしみて知っているはずだ。',matu:'そのあいだに、敵も兵を集める。やっと集まった兵士たちも、家へ帰ってしまうだろう。'});
 await wkOk(D(1),'手紙を書こう！','ダルブレも、同じ日に手紙を出すことになった。近くの大きな町、クレルモンとリオンへ。');
 const I=[['kaya','火薬','<path d="M34 24 h32 l6 34 h-44z" fill="#8a5e34"/><path d="M31 34 h38 M29 46 h42" stroke="#5a3a22" stroke-width="3"/><path d="M36 24 q14 -10 28 0z" fill="#2a2a2e"/>',1],['taka','狩りのたか','<path d="M50 14 q12 4 10 20 l6 20 l-16 -6 l-14 8 l4 -24 q-2 -14 10 -18z" fill="#8a6a4a"/><circle cx="52" cy="22" r="2" fill="#111"/><path d="M58 22 l7 3 l-7 2z" fill="#e0a82a"/>',0],['syo','硝石といおう','<path d="M16 56 q4 -24 18 -24 q14 0 18 24z" fill="#f4f4f0"/><path d="M48 56 q4 -24 18 -24 q14 0 18 24z" fill="#e8c83a"/>',1],['ya','矢と弩','<path d="M20 52 L78 18 M20 60 L82 26" stroke="#c89a5a" stroke-width="3"/><path d="M78 18 l-10 1 l5 8z M82 26 l-10 1 l5 8z" fill="#c4ccd4"/><path d="M30 14 q24 10 20 40" stroke="#5a3a22" stroke-width="4" fill="none"/>',1],['kin','金のかざり','<path d="M24 50 l-4 -26 l16 12 l14 -20 l14 20 l16 -12 l-4 26z" fill="#f0c84a"/><circle cx="50" cy="42" r="4" fill="#c8281e"/>',0],['fue','楽器と歌い手','<path d="M58 14 L66 10 V44 M66 10" stroke="#f4ecd8" stroke-width="3"/><ellipse cx="42" cy="46" rx="14" ry="12" fill="#a8703c"/><path d="M50 38 L70 14" stroke="#7a4a2a" stroke-width="5"/>',0]];
 const got=new Set();const NG={taka:'たかは、貴族の遊びの道具。城壁は、くずせない。',kin:'かざりは、戦いの役に立たない。それに、町の人にもお金をかけさせてしまう。',fue:'陣はにぎやかになるけれど、食べる口もふえてしまう。'};
 while(got.size<3){const nx=I.find(q=>q[3]&&!got.has(q[0]))[0];const c=q=>got.has(q[0])?`<button class="opt" disabled style="opacity:.45">${TE2D(q[2])}${q[1]}　◯</button>`:`<button class="opt" data-v="${q[0]===nx?'ok':q[0]}">${TE2D(q[2])}${q[1]}</button>`;
  wkSet(`${D(2)}<b class="t">手紙で、何をたのむ？</b><p>高い城壁の町を、せめるための物を3つ、えらぼう。　${got.size}/3</p><div class="opts">${I.slice(0,3).map(c).join('')}</div><div class="opts" style="margin-top:7px">${I.slice(3).map(c).join('')}</div>`);let v=await wkWait('.opt[data-v]');if(v==='ok')v=nx;if(NG[v]){wkFx('むむ…',false);wkSet(`${D(2)}<p class="ng">${NG[v]}</p><button class="wkgo" data-v="1">考え直す</button>`);await wkWait('button');}else got.add(v);}
 await wkOk(D(2),'これがほしい！','火薬は、硝石といおうに、木の炭をまぜて作る。材料が届けば、陣の中でも、新しい火薬を作ることができた。');
 await wkAsk(D(3),'どんな言葉で、たのむ？','町の人だって、くらしは楽ではない。それでも、「送ろう」と思ってもらいたい。',[
  {k:'odo',n:'「送らなければ、町を焼く」と、おどす',svg:TE2D(TEG+'<path d="M72 60 q-10 -14 4 -28 q0 12 10 14 q6 8 -4 16z" fill="#ff8a2a"/>')},
  {k:'uso',n:'「もう勝った」と、うそをつく',svg:TE2D(TEG+'<path d="M80 50 V22 h14 l-4 6 l4 6 h-14" stroke="#5a3a22" stroke-width="2" fill="#23458f"/>')},
  {k:'ok',n:'わけを話し、王と町のほまれにうったえる',svg:TE2D(TEG+'<path d="M80 30 l3 7 h7 l-6 5 l2 8 l-6 -5 l-6 5 l2 -8 l-6 -5 h7z" fill="#f0c84a"/>')}],
  {odo:'味方の町を敵にしてしまう。1429年の春、イングランドにあてた手紙とは、相手がちがう。',uso:'勝ったのなら、火薬はいらないはず。うそは、すぐにわかってしまう。'});
 await wkOk(D(3),'親愛なる、よき友だちへ','手紙には、わけがきちんと書かれている。前の町で火薬を使いはたしたこと。長びかせたくないこと。「なまけていた」と、あとで言われないように、とも。');
 const N='Jehanne',L=[3,0,5,1,6,2,4];let p=0,ng='';const used=new Set();
 while(p<7){const nx=L.find(i=>!used.has(i)&&N[i]===N[p]);wkSet(`${D(4)}<b class="t">自分の手で、名前を書こう</b><p>${ng||'手本は「Jehanne」。むかしのつづりの「ジャンヌ」である。左の字から、じゅんばんにえらぼう。'}</p><div style="background:#fbf6e4;border-radius:10px;padding:10px 0 12px;margin:6px 0;text-align:center;color:#3a2a1c;font:italic 34px Georgia,serif;letter-spacing:5px">${[...N].map((c,i)=>i<p?`<span style="display:inline-block;transform:rotate(${[-7,5,-4,6,-6,4,-3][i]}deg)">${c}</span>`:`<span style="opacity:.16">${c}</span>`).join('')}</div><div class="opts">${L.map(i=>used.has(i)?'<button class="opt" disabled style="opacity:.25;padding:10px 0">　</button>':`<button class="opt" data-v="${i===nx?'ok':'n'+i}" style="padding:10px 0;font:italic 22px Georgia,serif">${N[i]}</button>`).join('')}</div>`);const v=await wkWait('.opt[data-v]');const i=v==='ok'?nx:+v[1];if(N[i]===N[p]){used.add(i);p++;ng='';}else ng='手本を、よく見て。つぎの字は、うすく見えている。';}
 await wkOk(D(4),'書けた！','「J」は、まるで数字の7のよう。まがったり、ふるえたり。それでも、まちがいなく、自分で書いた名前だった。');W.classList.remove('on');};
""")
chapter("next:'つぎの章：冬の川","""{short:'第13章',sub:'第13章',name:'冬の川',year:'1429年 秋〜1430年 春',pre:CH13,battle:null,
  did:'ジャンヌは、小さな町サン・ピエールを取ったが、火薬も食べ物も足りず、雪のラ・シャリテではやぶれた。貴族の身分をもらったあと、春に、王のもとをはなれた。',
  learn:'戦いを決めるのは、勇気だけではない。火薬、食べ物、お金。それを集め、運ぶ人がいて、はじめて軍は動く。ジャンヌの手紙は、それを必死に集めようとした、本物のしるしである。',
  next:'つぎの章：コンピエーニュ（準備中）'}""")
save()
