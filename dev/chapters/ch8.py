exec(open('chapters/lib.py').read())
rep("const KN={","""const KN={
 lah:{c:'#2e2a32',c2:'#b8862a',hl:'bare',hr:'#2a201a',hs:'bowl',be:1,w:'lance'},las:{c:'#2e2a32',c2:'#b8862a',hl:'bare',hr:'#2a201a',hs:'bowl',be:1,w:'bare'},lak:{c:'#2e2a32',c2:'#b8862a',hl:'bac',hr:'#2a201a',be:1,w:'lance'},jdl:{c:'#e8e4da',st:'#dfe4ea',dk:'#a8b0b8',hl:'bare',hr:'#4a3020',hs:'bob',w:'lance',sk:'#efc6a2'},gla:{c:'#8a3a2a',hl:'bac',hr:'#4a3226',be:1,w:'axe'},""")
# 地図
bef(" const labels=[",""" R.toku=grp(flagM(2.1,47.0,'fr',1.8),route([[1.9,47.88],[1.62,47.84],[1.38,47.72]],red,.055));R.toku.add(hring(1.9,47.9,'#ffd25a',.7));
""")
bef("L('ドンレミ',5.95,48.46","L('オルレアン',2.1,47.62,'big',.3,'toku'),L('イングランド軍',1.3,48.05,'pv',.3,'toku'),")
rep("siege:cm(","toku:cm(1.8,47.3,11,6),siege:cm(")
rep("orl:'f22',siege:'f22',","orl:'f22',toku:'f22',siege:'f22',")
# 橋の場面を足す：watasu=板をわたす moe=燃えるはね橋 kaeru=橋を歩いて帰る
rep("const P=PH(g,['base','yobu','ya']);put(P.ya","const sE=sky('#3a4270','#e88a5a','#5a5050'),sN2=sky('#0a0f20','#2a3450','#0c0e14');g.add(sE,sN2);const ITA=new THREE.Group();g.add(ITA);for(const [x,c] of [[-.45,'#a88050'],[-.1,'#94703e'],[.3,'#b08a58']])ITA.add(mesh(box(.28,.07,3.4),M(c),x,.06,-4.3));for(const x of [-.75,.6]){ITA.add(mesh(box(.06,.06,3.3),M('#6a4a2a'),x,.1,-4.3));}for(let i=0;i<6;i++)ITA.add(mesh(box(1.4,.05,.06),M('#6a4a2a'),-.08,.12,-5.7+i*.55));const HI=new THREE.Group();g.add(HI);const FS=[];for(const [x,y,z,s] of [[-.7,.0,-9.6,1.5],[.3,.1,-9.9,1.8],[1.0,.0,-9.3,1.3],[-.2,1.5,-10.9,1.3]]){const f=fire(s);f.position.set(x,y,z);HI.add(f);FS.push([f,s]);}const HL_=glowL(HI,0,1.2,-8.6,2.4,11);smoke(HI,.2,1.6,-10.4,12,1.6);const P=PH(g,['base','yobu','ya','watasu','moe','kaeru']);put(P.watasu,'h3',-.75,.35,.5,1.44);put(P.watasu,'kaj',.65,.55,-.4,1.46);put(P.watasu,'mil',-.1,-1.2,.05,1.42);put(P.watasu,'h4',1.0,-1.0,-.2,1.42);put(P.moe,'mi2',-.55,.6,.2,1.44);put(P.moe,'h4',.5,.8,-.15,1.44);put(P.moe,'w2',1.15,.3,-.3,1.38);put(P.kaeru,'jds',-.3,.55,Math.PI-.2,1.4);put(P.kaeru,'dus',.45,.2,Math.PI+.15,1.5);put(P.kaeru,'aul',-1.0,-.7,Math.PI-.2,1.46);put(P.kaeru,'mil',.85,-1.3,Math.PI,1.42);{const h=hata('jd');place(h,-.72,0,.35,.1,1.5);P.kaeru.add(h);}const KT=[];for(const [x,z] of [[-1.35,.3],[1.35,.1],[-1.35,-2.2],[1.35,-2.2]]){const t=torch();place(t,x,.75,z,0,1.3);P.kaeru.add(t);KT.push(t);}glowL(P.kaeru,.3,1.2,1.6,.95,8,'#ffb878');put(P.ya")
rep("ya:[0,1.25,-1.6,-.35,1.2,6.2]};let t0=0;return scRet({g,fog:['#e4dccc',18,70],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);t0=-1;},update(t){if(!P.ya.visible)return;",
"ya:[0,1.25,-1.6,-.35,1.2,6.2],watasu:[0,1.0,-1.8,.35,1.5,6.0],moe:[0,1.25,-1.8,-.3,1.2,6.2],kaeru:[0,1.05,-.9,-.3,1.0,5.8]};const sunT=g.children.find(o=>o.isDirectionalLight),heT=g.children.find(o=>o.isHemisphereLight);let t0=0;return scRet({g,fog:['#e4dccc',18,70],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);t0=-1;const e=k==='watasu'||k==='moe',n=k==='kaeru';vis(ITA,k==='moe'||n);vis(HI,k==='moe');vis(sE,e);vis(sN2,n);vis(sD,!e&&!n);if(sunT){sunT.intensity=e?.5:n?.18:.85;sunT.color.set(e?'#ff9a68':n?'#8a9aff':'#fff2d6');}if(heT)heT.intensity=e?.5:n?.38:.62;const f=e?'#c08468':n?'#1c2438':'#e4dccc';this.fog=[f,18,70];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){if(P.moe.visible){smokeTick(HI,t);FS.forEach(([q,s],i)=>q.scale.y=s*(1.1+.28*Math.sin(t*9+i*2)));HL_.intensity=2.3+.3*Math.sin(t*8);}if(P.kaeru.visible)KT.forEach((q,i)=>q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i)));if(!P.ya.visible)return;")
# 町の通りに、昼の祝い
rep("const P=PH(g,['base','nisin','yoru']);","const P=PH(g,['base','nisin','yoru','iwai']);put(P.iwai,'jds',-.3,.8,Math.PI-.25,1.4);put(P.iwai,'dus',.5,.55,Math.PI+.25,1.5);put(P.iwai,'bi',.05,-.9,Math.PI,1.46);put(P.iwai,'p1',-.7,-1.5,Math.PI,1.44);put(P.iwai,'p2',.8,-1.6,Math.PI,1.44);{const h=hata('jd');place(h,-.78,0,.55,.05,1.55);P.iwai.add(h);}[['w1',-1.25,-.2],['h4',1.3,-.2],['g2',-1.5,-1.4],['h3',1.6,-1.2],['w3',-1.3,-2.6],['bo',1.25,-2.4],['w2',.2,-2.8],['h1',-.6,-3.2],['h3',.9,-3.4]].forEach(([k,x,z])=>put(P.iwai,k,x,z,x<0?HL-.4:HR+.4,k==='bo'?1.18:1.38));for(const [c,x,z] of [['fr',-1.7,-2.0],['or',1.1,-3.0],['#f0c84a',-1.4,-4.2]])P.iwai.add(place(hata(c),x,0,z,.1,1.8));")
rep("nisin:[0,.95,-.4,.3,.9,5.5],yoru:","nisin:[0,.95,-.4,.3,.9,5.5],iwai:[0,1.1,-.7,.3,1.0,6.0],yoru:")
rep("sun.intensity=n?.16:.6;sun.color.set(n?'#8a9aff':'#f4ecdc');hemi.intensity=n?.4:.62;const f=n?'#1c2438':'#d4d0c4'","const iw=k==='iwai';sun.intensity=n?.16:iw?.95:.6;sun.color.set(n?'#8a9aff':iw?'#fff0d0':'#f4ecdc');hemi.intensity=n?.4:iw?.78:.62;const f=n?'#1c2438':iw?'#f0e6cc':'#d4d0c4'")
# 新しい場面
bef("function scVoid()","""/* 川の南。base=舟の橋 hiki=引く味方と、ふり返る2人 yoru=とりでの前の夜 ya=矢の傷 budou=ぶどう畑の祈り hata=旗が壁へ */
function scMinami(){seed=911;const g=new THREE.Group();const sD=sky('#6aa4dc','#f2e8d2','#88a064'),sE=sky('#3e4676','#ec945e','#6a5e50'),sN=sky('#0a0f20','#26304c','#0c0e14');stars(sN);g.add(sD,sE,sN);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#92aa60');
 /* 南から見たトゥレル */const F=new THREE.Group();g.add(F);const wt=water(110,16,'#4a7c98');wt.position.set(0,.02,-20);F.add(wt);const FT=new THREE.Group();for(const s of [-1,1])FT.add(place(maruto(4.0,1.0,'#5a5f74'),s*1.9,0,0));FT.add(place(jouheki(2.6,3.0,'#aaa28e'),0,0,0));bx(FT,1.1,1.5,.1,'#2e241c',0,.75,.25);const EF=[];for(const s of [-1,1]){const f=place(hata('en'),s*1.9+.2,3.3,.9,0,1.5);FT.add(f);EF.push(f);}place(FT,0,0,-13.5);F.add(FT);for(let i=0;i<31;i++){const p=new THREE.Group();cy(p,.17,.19,1.6,i%2?'#7a5a36':'#6a4c2c',0,.8,0,0,0,0,7);const t=mesh(cone(.175,.34,7),M('#8a6a42'),0,1.77,0);p.add(t);F.add(place(p,-5.2+i*.35,.35,-8.6));}F.add(mesh(box(12,.7,1.6),M('#8a7650'),0,.2,-9.0));F.add(mesh(box(12,.02,1.3),M('#5a4a30'),0,.015,-7.0,false));
 /* 川の岸と舟の橋 */const B=new THREE.Group();g.add(B);{const w=water(110,15,'#4f8ab4');w.position.set(0,.03,-9.6);B.add(w);const b1=kogu(),b2=kogu();place(b1,-.75,-.12,-4.6,0,1.25);place(b2,.85,-.12,-6.6,0,1.25);B.add(b1,b2);for(let i=0;i<13;i++)B.add(mesh(box(1.3,.07,.34),M(i%2?'#a88050':'#94703e'),.05,.62-(i<2?.3-i*.15:0),-2.2-i*.42));B.add(mesh(box(60,.6,9),M('#86a45c'),0,0,-13));for(let i=0;i<14;i++)B.add(place(zoki(rr(1.5,2.3)),-9+i*1.4,.25,-11-rr(0,2)));for(let i=0;i<9;i++)B.add(place(mati(i%4),-6+i*1.5,.25,-16,0,1.6));}
 /* ぶどう畑 */const V=new THREE.Group();g.add(V);for(let r=0;r<7;r++)for(let i=0;i<13;i++){const x=(r-3)*1.25+(r>=3?.55:-.55),z=1.4-i*.95;const q=new THREE.Group();cy(q,.025,.03,.75,'#6a4a2a',0,.37,0);sp(q,.2,i%2?'#5f9440':'#6aa04a',0,.62,0,1.15,.75,1.3);sp(q,.13,'#7ab050',.1,.8,.08);if(i%3===0)sp(q,.05,'#5a3a78',-.14,.5,.1,1,1.4,1);place(q,x,0,z,rnd()*3);V.add(q);}okaRow(V,6,-50,-42,-32,32,'#7a8a5a');for(let i=0;i<10;i++)V.add(place(zoki(rr(1.6,2.4)),(i%2?1:-1)*rr(3,12),0,rr(-19,-13)));
 for(let i=0;i<18;i++)g.add(place(zoki(rr(1.5,2.4)),(i%2?1:-1)*rr(6.5,14),0,rr(-7,0)));
 const P=PH(g,['base','hiki','yoru','ya','budou','hata']);const T=[],K=[];
 put(P.base,'jds',-.4,.85,HL-.5,1.4);put(P.base,'las',.5,.75,HR+.5,1.52);put(P.base,'mil',.05,-2.7,Math.PI,1.4,.5);put(P.base,'mi2',.1,-3.9,Math.PI,1.4,.62);put(P.base,'mil',-1.2,-.6,HL-.4,1.42);put(P.base,'dus',1.25,-.4,HR+.4,1.48);
 {const a=rider('jdl','white',{deco:1}),b=rider('lah','black',{deco:1});place(a,-.42,0,.35,.25,1.42);place(b,.7,0,.15,-.1,1.46);P.hiki.add(a,b);K.push(a,b);for(const [k,x,z] of [['esh',-.9,-4.6],['esh',.1,-5.0],['ea',1.0,-4.7],['esh',-.3,-5.8],['ec',.7,-5.9]])put(P.hiki,k,x,z,Math.PI,1.42);put(P.hiki,'mil',-1.35,-.4,Math.PI-.3,1.42);put(P.hiki,'mi2',1.6,-1.2,Math.PI+.2,1.42);P.hiki.add(place(hata('sg'),.6,0,-5.4,0,1.8));}
 {const f=kagari(1.2);place(f,.05,0,-.5,0,1);P.yoru.add(f);T.push(f);glowL(P.yoru,0,1.0,.2,2.0,8);}put(P.yoru,'jds',-.5,.7,HL-.6,1.4);put(P.yoru,'dus',.55,.65,HR+.6,1.5);put(P.yoru,'aug',-1.2,-.4,HL-.5,1.44);put(P.yoru,'las',1.2,-.5,HR+.5,1.5);put(P.yoru,'mil',-.5,-1.7,Math.PI-.3,1.42);put(P.yoru,'mi2',.6,-1.8,Math.PI+.3,1.42);
 {const n=soldier('jds');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,-.15,.16,1.0,.5,1.4);q.rotation.order='YXZ';q.rotation.x=-1.22;P.ya.add(q);P.ya.add(mesh(box(.9,.14,.6),M('#a83a3a'),-.5,.07,.05));}put(P.ya,'aug',.65,.2,HR+.5,1.44);put(P.ya,'aul',-1.15,-.1,HL-.5,1.48);put(P.ya,'mil',.2,-1.3,Math.PI,1.42);for(const [k,x,z] of [['mi2',-.8,-3.8],['mil',.3,-4.2],['fy:draw',1.1,-3.8]])put(P.ya,k,x,z,.1,1.42);
 {const j=put(P.budou,'jds',0,.6,.25,1.4);j.rotation.order='YXZ';j.rotation.x=-.2;const h=rider;const hs=horse('white',1);place(hs,.35,0,-3.4,2.4,1.4);P.budou.add(hs);}
 put(P.hata,'jds',-.35,.6,.25,1.4);{const h=hata('jd');place(h,.0,.0,.1,.1,1.6);h.rotation.z=-.1;P.hata.add(h);}for(const [k,x,z] of [['mil',-1.1,-1.2],['mi2',.8,-1.3],['fsh',.1,-2.6],['fs3',-.8,-3.4],['mil',1.0,-3.7],['las',1.2,.3]])put(P.hata,k,x,z,.05,1.42);for(const x of [-1.6,.9]){const L=new THREE.Group();for(const u of [-.16,.16])bx(L,.05,2.6,.05,'#8a6238',u,1.3,0);for(let i=0;i<8;i++)bx(L,.32,.04,.04,'#8a6238',0,.2+i*.3,0);place(L,x,.0,-7.4);L.rotation.x=-.3;P.hata.add(L);}
 const cams={base:[0,1.0,-1.4,-.3,1.1,6.0],hiki:[0,1.1,-1.6,.35,1.1,6.2],yoru:[0,1.05,-1.0,-.3,.95,5.8],ya:[0,.75,-1.0,.3,1.4,5.6],budou:[0,1.0,-1.6,-.4,1.2,6.0],hata:[0,1.2,-1.8,.3,1.1,6.2]};return scRet({g,fog:['#ece4d0',18,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const e=k==='budou'||k==='hata',n=k==='yoru';vis(B,k==='base');vis(V,k==='budou');vis(F,k!=='base'&&k!=='budou');vis(sE,e);vis(sN,n);vis(sD,!e&&!n);sun.intensity=e?.6:n?.2:.85;sun.color.set(e?'#ffa070':n?'#8a9aff':'#fff2d6');hemi.intensity=e?.52:n?.36:.62;const f=e?'#d09a78':n?'#1a2236':'#ece4d0';this.fog=[f,18,75];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){if(P.hiki.visible)K.forEach((r,i)=>gallop(r.userData.h,t*7+i*2,.7));}});}
/* 5月8日の朝。base=向かい合う2つの軍 saru=引きあげるイングランド軍 */
function scNiti(){seed=921;const g=new THREE.Group();g.add(sky('#7ab4e6','#fbeed4','#8aa468'));dayL(g,{sp:[-6,8,5]});flatGround(g,'#98b464');okaRow(g,7,-58,-48,-38,38,'#8aa878');for(let i=0;i<30;i++)g.add(place(zoki(rr(1.6,2.5)),(i%2?1:-1)*rr(7,17),0,rr(-24,-8)));kusa(g,60);
 const P=PH(g,['base','saru']);for(let i=0;i<22;i++){const x=-5+(i%11)*1.0,z=-9.5-Math.floor(i/11)*1.1;put(P.base,['esh','ea','esh','ec'][i%4],x,z,Math.PI,1.42);}for(const [b,x] of [['en',-2.4],['sg',.2],['en',2.6]])P.base.add(place(hata(b),x,0,-11.2,0,2.0));
 for(let i=0;i<18;i++){const x=-3+(i%6)*1.05+(Math.floor(i/6)%2)*.4,z=-7.5-Math.floor(i/6)*1.5;put(P.saru,['esh','ea','ec'][i%3],x,z,.2,1.42);}for(const [b,x,z] of [['en',-1.5,-9],['sg',1.6,-10.5]])P.saru.add(place(hata(b),x,0,z,.2,2.0));{const c=niguruma();place(c,2.6,0,-7.2,.2,1.35);P.saru.add(c);}
 for(const k of ['base','saru']){const r=rider('jdr','white',{deco:1,flag:'jd'});place(r,-.4,0,.3,.35,1.42);P[k].add(r);const r2=rider('dun','black',{deco:1});place(r2,.75,0,.1,-.15,1.46);P[k].add(r2);for(const [q,x,z] of [['mil',-1.5,-.3],['fsh',1.7,-.5]])put(P[k],q,x,z,.05,1.42);}
 const cams={base:[0,1.1,-1.8,.35,1.15,6.3],saru:[0,1.1,-1.8,.35,1.15,6.3]};return scRet({g,fog:['#f2ead4',18,80],cams,on(v){const s=v==='saru';vis(P.saru,s);vis(P.base,!s);},update(){}});}
""")
rep("bou:scBou,","bou:scBou,minami:scMinami,niti:scNiti,")
# 立ち絵
bef(" louis:svgP(",""" lahire:svgP(kao('#d4a078',26,32)+ita('#2e2a32','#b8862a')+kamiS('#2a201a','bowl')+mayu(-3,4,'#1e1612')+me(75,.95)+hana()+siwa+kuti(3)+hige('#2a201a',3)+'<path d="M50 80 l7 9" stroke="#a86a4a" stroke-width="2"/>'),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',lahire:'ラ・イール',")
i=s.index(" jeanne:svgP(");j=s.index("\n",i);l=s[i:j]
c=l.replace(" jeanne:"," jeanne_c:").replace("mayu(1,","mayu(5,").replace("kuti(2,94)","kuti(-4,96)+'<path d=\"M57 82 q-2 6 -1 10 M84 82 q2 6 1 10\" stroke=\"#8ac4e8\" stroke-width=\"3\" fill=\"none\" stroke-linecap=\"round\"/>'");assert c.count('8ac4e8')==1
s=s[:j]+"\n"+c+s[j:]
rep("jeannette:'ジャンヌ',","jeannette:'ジャンヌ',jeanne_c:'ジャンヌ',")
for t in ['イングランドの人たちも、たくさん死にました']:
    a="sp:'jeanne',bgm:'senate',t:'"+t;chk(a);s=s.replace(a,a.replace("'jeanne'","'jeanne_c'"))
# 記録
yomi("修道院:しゅうどういん 大工:だいく 雨どい:あまどい 会議:かいぎ 荒武者:あらむしゃ 行列:ぎょうれつ")
people(""" lahire:{n:'ラ・イール',y:'La Hire',k:'フランスの荒武者',t:'「ラ・イール」は、いかりを意味するあだ名だという。口は悪いが、勇ましく、ジャンヌとともに何度も戦った。トランプのハートのジャックのモデルとも伝えられる。',ch:8,col:BL}""")
chart(""" {h:560,nodes:{lahire:[70,70],dunois:[285,70],jeanne:[180,240],pasq:[70,410],glasd:[285,410]},rels:[
  {a:'lahire',b:'jeanne',l:'ともに戦う',ev:'augus',t:'味方が引きはじめたとき、2人はまっ先に向きを変え、敵に立ち向かった。'},
  {a:'dunois',b:'jeanne',l:'意見がぶつかる',ev:'tourel',t:'日ぐれに引きあげようとしたデュノワを、ジャンヌが止めた。デュノワは待つことにした。'},
  {a:'jeanne',b:'pasq',l:'そばにいてほしい',ev:'augus',t:'戦いの前の夜、ジャンヌは、自分から血が流れると言って、そばをはなれないようたのんだ。'},
  {a:'jeanne',b:'glasd',l:'降参をよびかける',ev:'tourel',t:'悪口を言われた相手だったが、ジャンヌは、その死をなげいて泣いた。'}]}""")
events(""" {id:'augus',ch:8,b:1,y:'1429年 5月6日',n:'オーギュスタンのとりで',img:'minami:hiki',t:'川の南にある、修道院をかためたとりでを取った。イングランド軍は、橋のとりでトゥレルにとじこめられた。'},
 {id:'tourel',ch:8,b:1,y:'1429年 5月7日',n:'トゥレルの戦い',img:'torel:moe',t:'朝から夕方までの、はげしい戦い。ジャンヌは矢で大けがをしたが、戦場にもどった。町の側からも、こわれた橋に板をわたして攻めた。'},
 {id:'kaihou',ch:8,y:'1429年 5月8日',n:'包囲がとける',img:'niti:saru',t:'イングランド軍は包囲をやめて引きあげた。オルレアンでは、いまも毎年5月8日ごろに、この日を記念する祭りが開かれている。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH8=[
 {bg:'bou:mati',tag:['1429年 5月5日','ジャンヌのとまる家'],sp:'dunois',right:1,t:'つぎは川の南だ。橋のとりでトゥレルの前に、修道院をかためたとりで、オーギュスタンがある。まず、そこを取らなければならない。'},
 {bg:'minami',tag:['1429年 5月6日 朝','ロワール川の島'],t:'5月6日の朝。兵士たちは、舟で川の中の島へわたり、そこから、2せきの舟をつないだ橋で、南の岸へ上がった。'},
 {bg:'minami',pp:['lahire'],sp:'lahire',right:1,t:'ラ・イールだ！ くそっ……いや、しまった。きたない言葉は禁止だったな。では、「わしのつえにかけて」、敵をたたきのめしてやる！'},
 {bg:'minami',sp:'jeanne',t:'ふふ、つえなら、ゆるしてあげます。'},
 {bg:'minami:hiki',tag:['1429年 5月6日','オーギュスタンの前'],t:'ところが、とりでの守りはかたかった。大将たちは引きあげを決め、味方は舟の橋へもどりはじめる。それを見た敵が、わっと追いかけてきた。'},
 {bg:'minami:hiki',ev:'augus',t:'そのとき、2騎だけが向きを変えた。ジャンヌと、ラ・イールである。'},
 {bg:'minami:hiki',sp:'jeanne',t:'神さまの名において、進め！ 思いきって、前へ！'}
];
const CUT8A=[
 {bg:'minami:yoru',tag:['1429年 5月6日 夜','トゥレルの前'],bgm:'senate',t:'オーギュスタンは落ちた。兵士たちは、そのまま、とりでの前で夜を明かす。町の人が舟で、パンとぶどう酒を運んできてくれた。'},
 {bg:'minami:yoru',bgm:'senate',sp:'dunois',right:1,t:'大将たちの会議で決まった。町には、もう食べ物がある。あすは攻めずに、王太子さまの援軍を待とう。'},
 {bg:'minami:yoru',bgm:'senate',sp:'jeanne',t:'あなたたちは、あなたたちの会議に出た。わたしも、わたしの会議に出ました。そして、神さまの決めたことのほうが、かならず実現します。'},
 {bg:'minami:yoru',bgm:'senate',t:'それからジャンヌは、修道士パスクレルに、小さな声で言った。'},
 {bg:'minami:yoru',bgm:'senate',sp:'jeanne',t:'あしたは、ずっとそばにいてください。わたし、胸の上から血を流すことになると思うんです。'}
];
const CUT8B=[
 {bg:'minami:ya',tag:['1429年 5月7日 昼','トゥレルの前'],bgm:'senate',t:'昼ごろのことだった。ジャンヌが、壁にかけるはしごを持ち上げた、そのとき。一本の矢が、首と肩のあいだにつきささった。'},
 {bg:'minami:ya',bgm:'senate',sp:'jeanne_c',t:'いたい……！ お母さん……。'},
 {bg:'minami:ya',bgm:'senate',sp:'aulon',t:'おまじないで、傷をふさげるという者がいます。ためしてみますか？'},
 {bg:'minami:ya',bgm:'senate',sp:'jeanne_c',t:'いいえ。神さまにそむくことは、したくありません。……ふつうに、手当てをしてください。'},
 {bg:'minami:ya',bgm:'senate',t:'傷には、オリーブ油と豚のあぶらがぬられた。ジャンヌは泣きながら祈り、うしろへ下がった。敵のとりでからは、よろこびの声が上がる。'}
];
const CUT8C=[
 {bg:'minami:budou',tag:['1429年 5月7日 夕方','ぶどう畑'],bgm:'senate',t:'日がかたむいた。朝から戦いつづけた兵士たちは、もうくたくただった。デュノワが引きあげのラッパを鳴らそうとしたとき、ジャンヌが言った。'},
 {bg:'minami:budou',bgm:'senate',sp:'jeanne',t:'お願いです、もう少しだけ待ってください。みんなを休ませて、何か食べさせてあげて。'},
 {bg:'minami:budou',bgm:'senate',t:'ジャンヌは、ひとりでぶどう畑に入り、15分ほど、しずかに祈った。'},
 {bg:'torel:watasu',tag:['1429年 5月7日 夕方','オルレアンの橋の上'],t:'そのころ、川の北、オルレアンの町でも、人びとがだまって見ていたわけではない。町の人は、こわれた橋のはしに集まっていた。'},
 {work:'hasi'},
 {bg:'minami:hata',tag:['1429年 5月7日 夕方','トゥレルの前'],t:'畑からもどったジャンヌは、傷の痛みをこらえ、堀のふちまで進んだ。白い旗が、夕日の中に高く上がる。'},
 {bg:'minami:hata',sp:'jeanne',t:'わたしの旗が、壁にさわるのを見ていて！ さわったら、中へ入りなさい。とりでは、みんなのものです！'}
];
const POST8=[
 {bg:'torel:moe',tag:['1429年 5月7日 夕方','トゥレル'],ev:'tourel',bgm:'senate',t:'町の人は、火をつけた舟を流し、とりでのはね橋の下にとめていた。橋は、にげる敵の重さにたえきれずに、くずれ落ちる。グラスデールも、よろいを着たまま、川にしずんだ。'},
 {bg:'torel:moe',bgm:'senate',sp:'jeanne_c',t:'グラスデール……。降参してって、あんなに言ったのに。'},
 {bg:'torel:moe',bgm:'senate',t:'自分をひどい言葉でののしった敵のために、ジャンヌは声を上げて泣いた。'},
 {bg:'torel:kaeru',tag:['1429年 5月7日 夜','オルレアンの橋'],t:'その夜ジャンヌは、板をわたした橋を歩いて、オルレアンへ帰った。半年ものあいだ、だれも通れなかった橋である。町じゅうの鐘が鳴りひびいた。'},
 {bg:'niti',tag:['1429年 5月8日 朝','町の外の野原'],t:'つぎの朝。のこりのイングランド軍が、とりでを出て、野原に列をつくった。フランス軍も向かい合う。だれもが、大きな戦いになると思った。'},
 {bg:'niti',sp:'lahire',nm:'ラ・イール',right:1,t:'敵が、そこにならんでいるぞ！ いま攻めれば、ひとりのこらず、やっつけられる！'},
 {bg:'niti',sp:'jeanne',t:'だめです。きょうは、日曜日です。向こうから来ないかぎり、戦ってはいけません。帰るというなら、帰らせてあげましょう。'},
 {bg:'niti:saru',tag:['1429年 5月8日 朝','町の外の野原'],ev:'kaihou',t:'1時間ほどにらみ合ったあと、イングランド軍は向きを変え、しずかに引きあげていった。7か月近くつづいた包囲が、ついに終わったのである。'},
 {bg:'orle:iwai',tag:['1429年 5月8日','オルレアンの町'],sp:'onna',t:'終わった……終わったんだよ！ もう、門を開けておいてもいいんだ！'},
 {bg:'orle:iwai',hero:'jeanne',t:'町の人は長い行列をつくり、歌いながら教会をめぐった。ジャンヌが町に入ってから、わずか9日。人びとは彼女を、「オルレアンの乙女」とよぶようになる。'},
 {bg:'map:toku',tag:['1429年 5月','オルレアン'],t:'けれども、イングランド軍は、いなくなったわけではない。川ぞいの町には、まだ敵がいる。そして王太子は、まだ、王冠をいただいていない。'}
];
""")
bef("/* 上から見た野の図 */","""/* 横から見た、こわれた橋 */
const HS2D=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#e8b08a"/><rect y="46" width="100" height="24" fill="#4a7c98"/><path d="M0 26 H28 V34 H24 V52 H12 V34 H0Z M72 26 H100 V34 H88 V52 H76 V34 H72Z" fill="#b4aa94"/><path d="M84 26 V6 H100 V26Z" fill="#8a8478"/>${i}</svg>`;
WORKS.hasi=async function(){const W=$('#wk');W.classList.add('on');const D='<div class="wkday">オルレアンの町の人</div>';
 await wkAsk(D,'こわれた橋を、どうわたる？','半年前、敵を止めるために、自分たちでこわした橋。向こうまでは、大人が5人ねころべるくらいの長さがある。日ぐれまでに、敵のうしろへ出たい。',[
  {k:'oyo',n:'川へとびこんで、泳いでわたる',svg:HS2D(HT2D(50,44,'#c4ccd4','#5a3a22',0,.8)+'<path d="M34 56 q4 -4 8 0 t8 0 t8 0 t8 0" stroke="#fff" stroke-width="2" fill="none"/>')},
  {k:'isi',n:'石をつんで、もとどおりに直す',svg:HS2D('<path d="M34 52 h10 v-7 h-10z M46 52 h10 v-7 h-10z M40 44 h10 v-7 h-10z M58 52 h10 v-7 h-10z" fill="#cfc6b2" stroke="#6a5e4a"/>')},
  {k:'ok',n:'雨どいやはしご、板をつないでかける',svg:HS2D('<path d="M24 25 H56 M46 22 H76" stroke="#7a4e28" stroke-width="4"/><path d="M50 26 V46" stroke="#7a4e28" stroke-width="2.4"/>'+HT2D(38,8,'#4a7a9a','#5a3a22',0,.62))}],
  {oyo:'よろいの重さは、20キロもある。流れの速い川では、すぐにしずんでしまう。',isi:'りっぱな橋になるだろう。ただし、何週間もあとに。'});
 await wkOk(D,'かかった！','板は、とちゅうで少し足りなかった。大工が下から支えをあて、やっとつながる。騎士がひとり、そろそろとわたりだすと、あとの者もつづいた。敵には、空を歩いているように見えたという。');W.classList.remove('on');};
""")
# 戦いのとちゅうに、場面をはさむしくみ
bef("function spawnU(o,alt=[])","""/* 戦いのとちゅうで、物語の場面（作業もよい）をはさみ、戦場にもどる */
async function cutIn(L){const fd=$('#fade');hideBattleUI();await talk(L);$('#wk').classList.remove('on');fd.classList.add('on');await wait(700);LBGM='';show('battle_'+BD.id);$('#battle').classList.add('on');U.forEach(u=>u.bar&&(u.bar.style.display=''));render();await wait(120);fd.classList.remove('on');}
/* ---------- 第8章 オーギュスタンから、トゥレルへ ---------- */
const MAPTO=['RRQzzQRR','RRRGGRRR','RQPPPPQR','RQYYYYQR','PPooooPP','PPPPPPPP','QQIIIIQQ','QQYYYYQQ','PPPPPPPP','FPPPPPPF'];
function mkUnitsTO(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o));
 const a=[R({id:'hero',ld:1,noatk:1,name:'ジャンヌ',sk:'jdr',cav:1,col:'white',deco:1,ban:'jd',x:3,y:9,mhp:28,atk:0,def:5,mov:5}),R({id:'lh',name:'ラ・イール',sk:'lak',cav:1,col:'black',deco:1,x:4,y:8,mhp:32,atk:10,def:5,mov:5}),R({id:'du',name:'デュノワ',sk:'duk',cav:1,col:'bay',deco:1,ban:'or',x:2,y:9,mhp:30,atk:9,def:5,mov:5}),
  R({id:'k1',name:'フランスの騎士',sk:'fsh',ban:'fr',x:2,y:8,mhp:27,atk:9,def:5,mov:4}),R({id:'k2',name:'フランスの騎士',sk:'fs3',x:5,y:9,mhp:27,atk:9,def:5,mov:4}),R({id:'m1',name:'オルレアンの町の兵',sk:'mil',ban:'or',x:1,y:9,mhp:26,atk:8,def:5,mov:4}),R({id:'m2',name:'オルレアンの町の兵',sk:'mi2',x:5,y:8,mhp:26,atk:8,def:5,mov:4}),R({id:'g1',name:'弓兵',sk:'fy',x:4,y:9,mhp:20,atk:6,def:3,mov:4,pila:9,sling:true}),
  enH('a1',3,7+0,{x:3,y:6,mhp:16,mode:'hold'}),enH('a2',5,6,{mhp:16,mode:'hold'}),enH('a3',1,8,{x:6,y:8,mhp:15}),enY('ay',2,6,{mhp:12,bow:3}),enY('az',4,6,{mhp:12,bow:3}),
  enH('b1',3,3,{x:3,y:2,mhp:20,mode:'hold'}),enH('b2',4,4,{x:4,y:5,mhp:16,mode:'hold'}),enY('y1',2,2,{mhp:14,bow:4}),enY('y2',5,2,{mhp:14,bow:4}),bu({side:'e',ban:'en',id:'gl',name:'グラスデール',sk:'gla',big:1,ld:1,x:4,y:2,mhp:30,atk:10,def:5,mov:3,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
const healR=n=>U.forEach(u=>{if(u.side==='r'&&!u.gone){u.hp=Math.min(u.mhp,u.hp+n);paint(u);pop(u,'+'+n,'s');}});
async function turnTO(){
 const t=F.turn;S.busy=true;
 if(!F.aug){if(!U.some(u=>u.side==='e'&&!u.gone&&u.y>=6)){F.aug=t;await cutIn(CUT8A);healR(5);await talk([{t:'5月7日、夜が明けた。のこるは、橋のとりで、トゥレル。その前を、丸太のさくと空堀が守っている。'},{sp:'jeanne',t:'きょう、このとりでを取って、夜には、橋を通って町へ帰りましょう！'}]);}}
 else if(!F.ya){if(t>=F.aug+3||U.some(u=>u.side==='r'&&!u.gone&&u.y<=4)){F.ya=t;const u=U.find(o=>o.id==='hero');F.hero=u;U=U.filter(o=>o!==u);u.obj.visible=false;u.bar.style.display='none';await cutIn(CUT8B);await talk([{t:'ジャンヌがたおれたのを見て、敵がいきおいづいた。とりでの横から、兵が打って出てくる！'},{sp:'glasd',right:1,t:'魔女はたおれたぞ！ いまだ、追いはらえ！'}]);spawnU(enH('f1',0,4,{mhp:18}),[[0,5],[1,4],[1,5]]);spawnU(enH('f2',7,4,{mhp:18}),[[7,5],[6,4],[6,5]]);}}
 else if(!F.back&&t>=F.ya+2){F.back=t;const u=F.hero;await cutIn(CUT8C);u.hp=Math.max(u.hp,18);u.done=false;for(const [x,y] of [[3,5],[4,5],[2,5],[5,5],[3,4],[1,5],[6,5],[0,5],[7,5],[3,8]])if(!unitAt(x,y)){u.x=x;u.y=y;break;}u.obj.position.copy(wp(u.x,u.y));u.obj.visible=true;u.bar.style.display='';U.push(u);paint(u);pop(u,'もどってきた！','s');healR(5);
  for(const e of U.filter(e=>e.side==='e'&&!e.gone)){e.hp=Math.max(1,e.hp-5);paint(e);pop(e,'あわてた','s');}for(const x of [3,4])setTile(x,1,'g');spawnU(enH('h1',3,0,{mhp:20,atk:9,mode:'hold',ban:'en'}));spawnU(enH('h2',4,0,{mhp:20,atk:9,mode:'hold'}));await talk([{t:'うしろからも攻められ、とりでの敵は大さわぎになった。トゥレルへつづく、はね橋が下りている！ その先に、さいごの守りの兵がいる。'}]);}
 if(t===18)await talk([{sp:'dunois',right:1,t:'日がしずむ。あと2ターンのうちに、とりでへ入れ！'}]);
 if(t===20){await lose(BD.bLose);return;}
 S.busy=false;render();
}
function decorTO(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 const sk=(n,w,h=.78)=>{const f=new THREE.Group();for(let i=0;i<n;i++){const u=-w/2+w*(i+.5)/n;cy(f,w/n*.42,w/n*.47,h,i%2?'#7a5a36':'#6a4c2c',u,h/2,0,0,0,0,6);f.add(mesh(cone(w/n*.43,.17,6),M('#8a6a42'),u,h+.08,0));}return f;};
 const w=water(60,14,'#3f7ea8');w.position.set(0,.02,-H/2-6.95);np(w);g.add(w);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='Y'){const q=new THREE.Group();q.add(sk(5,.98));for(const v of [.25,.52])bx(q,.98,.05,.05,'#8a6a42',0,v,.1);q.position.set(p.x,0,p.z+.2);np(q);g.add(q);STK[key(x,y)]=q;}
  if(c==='Q'&&(y===3||y===7)){ad(sk(5,.98,1.0),p.x,0,p.z+.2);ad(mesh(box(.9,.5,.7),M('#8a7650'),0,.25,0),p.x,0,p.z-.1);}if(c==='Q'&&(y===2||y===6)){const s=x<4?-1:1;if(y===2||x===1||x===6)ad(sk(5,.98,.95),p.x+(y===2?s*.3:s*-.3),0,p.z,Math.PI/2);if(y===6)ad(mesh(box(.9,.4,.9),M('#8a7650'),0,.2,0),p.x,0,p.z);}
  if(c==='o')for(let k=0;k<2;k++){const m=mesh(box(.96,.02,.16),M('#5a4a30'),p.x,.01,p.z-.2+k*.4,false);np(m);g.add(m);}if(c==='G'){const m=mesh(box(.98,.04,.98),M('#7a5a36'),p.x,.03,p.z,false);np(m);g.add(m);}}
 /* トゥレルの塔と橋、むこう岸の町 */for(const s of [-1,1])ad(maruto(2.2,.5,'#5a5f74'),s*1.55,0,-H/2+.45);ad(jouheki(2.0,1.2,'#aaa28e'),0,0,-H/2-.25);ad(hata('en'),-1.45,2.0,-H/2+.6,0,1.1);for(let i=0;i<9;i++){if(i===3||i===4)continue;ad(mesh(box(1.5,.2,.7),M('#b4aa94'),0,0,0),0,.12,-H/2-.8-i*.7);}for(let i=0;i<9;i++)ad(jouheki(1.4,1.3),-5.6+i*1.4,0,-H/2-8.2);for(const x of [-4.2,-1.4,1.4,4.2])ad(maruto(1.9,.4,'#5a6a8a'),x,0,-H/2-8.1);for(let i=0;i<14;i++)ad(mati(i%4),-5.4+i*.85,0,-H/2-9.2-(i%3)*.7,0,1.05);ad(kyokai(1),.4,0,-H/2-11.5,0,1.7);
 /* 修道院 */ad(kyokai(),-3.55,.35,.9,.2,.62);ad(ie(1),3.55,.35,1.25,-.3,.62);ad(hata('sg'),3.2,.4,1.7,0,1.1);
 for(let i=0;i<40;i++){const s=i%2?1:-1;ad(zoki(rr(1.2,1.9)),s*rr(W/2+.7,W/2+8),0,rr(-H/2+2.5,H/2+3));}ad(kogu(),-3.2,-.12,-H/2+.3,.6,.6);
}
""")
bef("const DUEL1=[","""const B8=[
 {t:'ジャンヌとラ・イールを見て、引きかけていた味方が、つぎつぎにもどってきた。'},
 {sp:'lahire',right:1,t:'ようし、このまま、とりでの中まで、なだれこめ！'}
];
const CAPT8=[
 {t:'フランスの兵が、はね橋をわたって、トゥレルへなだれこんだ。'},
 {sp:'dunois',right:1,t:'取った……。トゥレルを、取りもどしたぞ！'}
];
const RAL8=[{sp:'jeanne',t:'引かないで！ とりでは、きっとわたしたちのものになります！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 tourel:{id:'tourel',pside:'フランス軍',name:'トゥレルの戦い',era:'1429年5月',par:11,map:MAPTO,pre:B8,units:mkUnitsTO,decor:decorTO,onTurn:turnTO,needCapt:true,capt:'z',captN:2,captPop:'トゥレルに入った',captT:CAPT8,stakes:true,stakeN:'さくをこわす',stakeP:'さくをこわした！',gcol:'#86a458',minR:.35,
  bLose:'日がくれて、とりでを取れなかった',bHist:'<b>この時代</b>夜は、味方と敵の見分けがつかない。そのため、日がくれると、戦いをやめて引きあげるのがふつうだった。',eauraT:'隊長のはげまし',rally:true,rallyLabel:'旗をかかげる',rallyTalk:RAL8,
  tn:{P:'野原',F:'林',Q:'高いさく・とりで',Y:'丸太のさく',o:'空堀',z:'トゥレル',R:'ロワール川',G:'はね橋（上がっている）',g:'はね橋',I:'オーギュスタン'},top:{Q:['#8a7650','#867250'],Y:['#8a7a52','#86764e'],o:['#75603e','#705b3a'],z:['#e2cf96','#ddc98f'],G:['#5a4a3a','#564636'],g:['#a88050','#a27a4a'],I:['#c0b48e','#bab088']},
  tx:{Q:'通れない。こわせない',Y:'通れない。となりから「さくをこわす」ことができる',o:'進みにくい・守-1',z:'味方の2部隊が入ると勝ち',G:'いまは通れない',g:'通れる',I:'修道院をかためたとりで。まず、ここを取る'},
  note:'まず、手前のとりで「オーギュスタン」の敵をすべて退けよう。そのあと、空堀とさくをこえて、いちばん上の「トゥレル」（黄色いマス）に2部隊を入れれば勝ち。はね橋は、はじめは上がっていて通れない。戦いは2日にわたる。20ターンめには日がくれて、負けになる。',
  goal:['オーギュスタンを取り、「トゥレル」（黄色いマス）に2部隊を入れる','ジャンヌ（金の輪）が退く／20ターンめに日がくれる'],
  fail:{unrest:{lines:[{bg:'torel:kaeru',tag:['','オルレアンの橋'],sp:'dunois',right:1,t:'トゥレルは取った。だが、兵を失いすぎた……。あす、敵の大軍と向き合うことができない。'}],msg:'とりでは取ったものの、のこった兵はわずかだった。北のとりでの敵を、追いはらう力がない。',hist:'じっさいの戦いでは、フランス軍の損害は、イングランド軍よりずっと少なかったと記録されている。'},senate:{lines:[{bg:'torel:kaeru',tag:['','オルレアンの橋'],sp:'dunois',right:1,t:'時間がかかりすぎた。敵の援軍が、すぐそこまで来ている！'}],msg:'とりでの前で手間どるあいだに、敵の援軍が近づいてしまった。',hist:'じっさいには、トゥレルは5月7日のうちに落ち、つぎの日に包囲がとけた。'}}},
""")
rep("const LOSETIP={","const LOSETIP={tourel:'まず、外にいる敵をかこんでから、さくを2か所こわそう。弓兵は、さくのむこうの敵も射ることができる。ジャンヌがけがで下がっているあいだは、無理に攻めず、傷ついた部隊をうしろへ下げて待つのも手だ。',")
rep("stakeP:'さくをこわした！',winH:'とりでを取った',","stakeP:'さくをこわした！',")
chapter("next:'つぎの章：トゥレル","""{short:'第8章',sub:'第8章',name:'トゥレル',year:'1429年 5月5日〜8日',pre:CH8,battle:'tourel',post:POST8,
  did:'ジャンヌたちは川の南へわたり、オーギュスタン、そして橋のとりでトゥレルを取った。つぎの日、イングランド軍は引きあげ、オルレアンの包囲が終わった。',
  learn:'矢を受けて泣いたジャンヌは、傷つかない英雄ではなかった。それでも、もう一度もどってきた。そしてとりでを落としたのは、ジャンヌひとりではない。橋に板をかけた大工や、舟を流した漁師、町の人みんなの力だった。',
  next:'つぎの章：ジャルジョー（準備中）'}""")
save()
