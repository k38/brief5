F='src.html';s=open(F,encoding='utf-8').read()
def aft(a,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,a+new)
def bef(a,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,new+a)
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# ---------- 人 ----------
rep("const EY=(g,y=.483,z=-.066,c='#1c1410')=>{","const EY=(g,y=.483,z=-.066,c='#1c1410')=>{bx(g,.08,.064,.02,'#e8be98',0,y-.026,z+.0125);")
bef(" alen:{c:'#23458f',cr:'#b8281e'",""" tan:{c:'#7a2a2a',hl:'bare',w:'sword',hr:'#4a3a2a',be:1,hs:'bowl'},                                              /* タンギー */
 bed:{c:'#23458f',c2:'#b8281e',fl:'#f0c84a',hl:'bare',w:'bare',hr:'#7a5230',hs:'bowl',be:1,st:'#c4ccd4'},         /* ベッドフォード公 */
 bsh:{c:'#c8281e',cr:'#f0c84a',hl:'bac',w:'axe'},ash:{c:'#f2eee4',hl:'bac',w:'axe'},                              /* ブルゴーニュ派・アルマニャック派の兵 */
""")
rep("const NB={","const NB={lou:{c:'#2f6ad0',f:'#f4efe2',fl:'#f0c84a',hr:'#a8783a',hat:'chap',hc:'#8a2a3a'},jsp:{c:'#2e2628',f:'#a87a3a',hr:'#3a2a1e',hat:'chap',hc:'#1c1618'},dau:{c:'#3a6ac8',f:'#f4efe2',fl:'#f0c84a',hr:'#7a5230',hs:'bob',hat:'none'},phb:{c:'#1e1c22',f:'#4a3a2a',hr:'#4a3220',hs:'bob',hat:'chap',hc:'#141218'},")
rep("const ON={","const ON={isb:{c:'#6a3a8a',c2:'#6a3a8a',zu:'#f0d890'},cat:{c:'#d8c8ec',c2:'#d8c8ec',hr:'#c89a4a'},")
# ---------- 地図 ----------
aft("const POLY={","""
 en22:[[-1.9,48.5],[-2.1,49.9],[.2,50.1],[1.6,50.4],[2.6,49.9],[3.3,49.2],[3.3,48.3],[2.2,48.1],[1.0,48.3],[-.5,48.4]],
 bu22:[[1.6,50.4],[1.3,51.1],[3.4,51.5],[4.3,50.3],[4.5,49.6],[5.3,48.6],[5.9,47.6],[5.2,46.3],[4.0,46.3],[3.2,47.3],[3.3,48.3],[3.3,49.2],[2.6,49.9]],""")
rep("if(kind==='cal')poly(POLY.cal,'#ff9088');","if(kind==='cal')poly(POLY.cal,'#ff9088');if(kind==='f22'){poly(POLY.bu22,'#d49cff');poly(POLY.en22,'#ffa49a');poly(POLY.cal,'#ff9088');}")
rep("cal:overlayTex('cal')}","cal:overlayTex('cal'),f22:overlayTex('f22')}")
aft("R.domr.add(hring(5.67,48.44,'#ffd25a',.9));","""
 const bur=()=>new THREE.MeshPhongMaterial({color:'#7fb2ff',emissive:'#1f4a9a',depthTest:false,transparent:true});
 R.futatsu=grp(flagM(1.75,47.75,'or',2.2),flagM(4.9,47.1,'bu',2.2),pinM(...PA,'#f4f0e6'));
 R.nige=grp(route([[2.38,48.8],[2.66,48.5],[2.6,47.9],[2.42,47.15]],bur(),.055));R.nige.add(hring(...PA,'#ff5a3c',.6),hring(2.4,47.08,'#ffd25a',.6));
 R.norm=grp(route([[.1,49.95],[-.1,49.45],[-.36,49.2],[-.2,48.92]],red,.055),route([[-.1,48.95],[.6,49.05],[1.0,49.35]],red,.055));R.norm.add(hring(1.1,49.44,'#ffd25a',.6),pinM(...PA,'#f4f0e6'));
 R.troy=grp(pinM(...PA,'#f4f0e6'));R.troy.add(hring(4.08,48.3,'#ffd25a',.6));
 R.f22=grp(flagM(.4,49.2,'en',2.0),flagM(4.5,47.3,'bu',2.0),flagM(2.0,46.6,'fr',2.2),flagM(-.45,44.7,'en',1.8));""")
bef("L('ドンレミ',5.67,48.12,'big',.3,'domr')","L('オルレアン公',1.5,47.35,'hl',.3,'futatsu'),L('ブルゴーニュ公',4.5,46.6,'pv',.3,'futatsu|f22'),L('パリ',2.35,49.12,'hl',.4,'futatsu|nige|norm|troy|f22'),L('ブールジュ',2.4,46.8,'big',.3,'nige'),L('ノルマンディー',-.2,48.65,'pv',.3,'norm'),L('ルーアン',1.15,49.68,'big',.3,'norm'),L('トロワ',4.08,48.0,'big',.3,'troy'),L('モントロー',2.95,48.12,'hl',.2,'troy'),L('イングランド側',.3,48.75,'pv',.3,'f22'),L('王太子の土地',1.7,46.0,'hl',.4,'f22'),")
rep("domr:cm(4.0,48.0,21,11)}","domr:cm(4.0,48.0,21,11),futatsu:cm(3.5,46.0,30,13),nige:cm(2.3,47.4,15,8),norm:cm(.8,48.7,16,8.5),troy:cm(3.0,47.9,13,7.5),f22:cm(2.1,46.7,34,15)}")
rep("domr:'two'};","domr:'two',futatsu:'two',nige:'two',norm:'cal',troy:'cal',f22:'f22'};")
# ---------- 場面 ----------
rep("PH(g,['base','sou','edo','phi'])","PH(g,['base','sou','edo','phi','cho','arm','kuro','bou','aka'])")
bef(" const cams={base:[0,1.0,-1.6,-.3,1.0,7.6],sou:",""" for(const k of ['cho','bou']){f1(k,'fr',-1.5,-4.3);f1(k,'fr',1.0,-4.3);}f1('arm','or',-1.5,-4.3);f1('arm','or',1.0,-4.3);f1('kuro','bu',-1.5,-4.3);f1('kuro','bu',1.0,-4.3);f1('aka','en',-1.5,-4.3);f1('aka','fr',1.0,-4.3);
 put(P.cho,'ch6:sit',0,-3.62,Math.PI,1.5,.52);put(P.cho,'lou',-.5,.8,HL-.35,1.44);put(P.cho,'jsp',.5,.8,HR+.35,1.44);put(P.cho,'n2',-1.35,-1.2,HL-.4,1.4);put(P.cho,'n3',1.35,-1.2,HR+.4,1.4);
 put(P.arm,'orl0',-.3,.85,Math.PI-.35,1.4);put(P.arm,'n1',.55,.6,HR+.5,1.44);put(P.arm,'ash',-1.25,-.3,HL-.5,1.42);put(P.arm,'ash',1.3,-.5,HR+.5,1.42);
 put(P.kuro,'phb',-.15,.85,Math.PI-.25,1.46);put(P.kuro,'n3',.75,.35,HR+.5,1.42);put(P.kuro,'bsh',-1.15,-.3,HL-.5,1.42);put(P.kuro,'bsh',1.3,-.8,HR+.5,1.42);
 put(P.bou,'dau',-.3,.85,Math.PI-.3,1.38);put(P.bou,'tan',.55,.55,HR+.5,1.46);put(P.bou,'n2',-1.25,-.4,HL-.5,1.4);
 put(P.aka,'bed',-.5,.85,HL-.6,1.5);put(P.aka,'w3',.42,.6,Math.PI+.25,1.4);{const b=new THREE.Group();sp(b,.1,'#f4efe2',0,0,0,1.5,.8,.9);sp(b,.05,'#efc6a2',.12,.02,.03);bx(b,.05,.02,.1,'#b8281e',-.03,.01,0,0,0,.2);place(b,.38,.62,.84,.1,1.1);P.aka.add(b);}put(P.aka,'capt',1.3,-.4,HR+.5,1.4);put(P.aka,'esh',-1.3,-.4,HL-.5,1.42);
""")
rep("phi:[0,1.0,-1.6,-.5,1.2,7.6]}","phi:[0,1.0,-1.6,-.5,1.2,7.6],cho:[0,.95,-.9,-.3,1.0,6.4],arm:[0,.9,-.2,.3,.7,5.3],kuro:[0,.9,-.2,-.3,.7,5.3],bou:[0,.9,-.2,.3,.7,5.3],aka:[0,.9,-.2,-.25,.7,5.3]}")
bef("function scVoid()","""/* パリの通り。yoru=だれもいない夜 toki=ときの声 nige=王太子の脱出 */
function scParis(){seed=711;const g=new THREE.Group();const sN=sky('#0a0e1e','#26304a','#0a0c12'),sD=sky('#4a5a86','#e8b48a','#5a5450');g.add(sN,sD);const sun=dayL(g,{sc:'#ffd0a0'}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#8a8478');for(let i=0;i<90;i++)g.add(mesh(box(rr(.2,.4),.012,rr(.16,.3)),M(i%2?'#7a7468':'#98917f'),rr(-1.8,1.8),.005,rr(-16,3),false));
 for(const x of [-1,1])for(let i=0;i<11;i++)g.add(place(mati((i*3+(x>0?1:0))%4),x*(2.55+(i%3)*.08),0,1.6-i*1.72,-x*Math.PI/2,rr(1.75,2.0)));g.add(place(kyokai(1),.4,0,-20,0,3.0));
 {const l=new THREE.PointLight('#ffe0c0',.8,10);l.position.set(-.3,2.4,4.6);g.add(l);}const P=PH(g,['yoru','toki','nige']);const T=[];const tc=(k,x,y,z)=>{const t=torch();place(t,x,y,z,0,1.2);P[k].add(t);const l=glowL(P[k],x,y+.3,z,1.4,6);T.push([t,l]);};
 tc('yoru',-1.35,1.25,-1.2);tc('yoru',1.35,1.25,-5);{const h=horse('grey',1);place(h,.25,0,-2.6,2.7,1.4);P.yoru.add(h);const f=torch();place(f,-.45,.06,-.4,0,1.1);f.rotation.z=1.4;P.yoru.add(f);T.push([f,glowL(P.yoru,-.4,.5,-.2,1.2,5)]);}
 for(let i=0;i<14;i++)put(P.toki,i%4===3?'tan':'bsh',-1.2+(i%4)*.8,-1.2-Math.floor(i/4)*1.0,Math.PI,1.42);for(const [x,z] of [[-.9,-2.2],[.9,-3.2],[-.2,-5]])P.toki.add(place(hata('bu'),x,0,z,.1,1.9));P.toki.children.filter((m,i)=>i<14&&i%4===3).forEach(m=>P.toki.remove(m));tc('toki',-.7,.95,-.7);tc('toki',.75,.95,-1.5);put(P.toki,'w2',1.15,.6,HR+.9,1.36);put(P.toki,'h4',-1.05,.7,HL-.9,1.42);
 const r1=rider('tan','black',{});place(r1,-.35,0,.5,Math.PI-.4,1.42);P.nige.add(r1);put(P.nige,'dau',.55,.85,HR+.6,1.32);const r2=rider('ash','bay',{});place(r2,.85,0,-1.3,Math.PI+.2,1.4);P.nige.add(r2);put(P.nige,'ash',-1.2,-.7,Math.PI-.5,1.42);tc('nige',-1.0,.95,-.35);
 const cams={base:[0,.95,-1.6,-.3,1.1,6.0],yoru:[0,.95,-1.6,-.3,1.1,6.0],toki:[0,.95,-.8,.3,1.1,5.9],nige:[0,.9,-.2,-.35,.85,5.5]};return scRet({g,fog:['#1c2436',8,42],cams,on(v){const k=P[v]?v:'yoru';for(const q in P)vis(P[q],q===k);const n=k!=='toki';vis(sN,n);vis(sD,!n);sun.intensity=n?.22:.55;sun.color.set(n?'#8a9aff':'#ffc090');hemi.intensity=n?.42:.6;const f=n?'#1c2436':'#c8a084';this.fog=[f,n?8:12,n?42:55];if(scene.fog&&cur===this){scene.fog.color.set(f);scene.fog.near=this.fog[1];scene.fog.far=this.fog[2];}},update(t){T.forEach(([q,l],i)=>{q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i));l.intensity=1.2+.2*Math.sin(t*9+i);});}});}
/* モントローの橋。base=話し合い ato=だれもいない橋 */
function scHashi(){seed=721;const g=new THREE.Group();const sD=sky('#7a9cc4','#f0e2c8','#7a8a7a'),sE=sky('#3a4060','#d08a6a','#4a4a50');g.add(sD,sE);const sun=dayL(g,{sc:'#ffe8c8',sp:[-6,9,4]});const w=water(120,60,'#4f7f98');w.position.set(0,-.62,-14);g.add(w);
 for(let i=0;i<44;i++)g.add(mesh(box(2.9,.09,.29),M(i%2?'#8a6a44':'#7c5e3a'),0,-.045,3.4-i*.31));for(const x of [-1.4,1.4]){for(let i=0;i<13;i++){const z=3.2-i*1.08;g.add(mesh(box(.1,.72,.1),M('#5a4028'),x,.32,z));if(i%3===0)g.add(mesh(cyl(.13,.15,1.4,7),M('#4a3624'),x,-.75,z));}for(const y of [.36,.64])g.add(mesh(box(.06,.07,13.6),M('#6a4c30'),x,y,-3.3));}
 /* 橋の上のさくの入り口 */for(const x of [-1,1])for(let i=0;i<4;i++)g.add(mesh(box(.12,1.05,.08),M('#6a4c30'),x*(.62+i*.2),.52,-2.3));g.add(mesh(box(2.8,.09,.1),M('#5a4028'),0,1.05,-2.3));
 const bank=mesh(box(60,1.4,14),M('#7f9a58'),0,-.72,-17.2);g.add(bank);g.add(place(joumon(2.4),0,0,-11.2,0,1.2));for(const s of [-1,1]){for(let i=0;i<4;i++)g.add(place(jouheki(2,1.6),s*(2.3+i*2),0,-11.3));g.add(place(maruto(2.7,.55,'#5a6078'),s*5.4,0,-11.2));}g.add(place(kyokai(),-3,0,-14.5,0,1.9));for(let i=0;i<9;i++)g.add(place(mati(i%4),-5+i*1.3,0,-13.2-(i%2)*1.2,0,1.5));for(let i=0;i<14;i++)g.add(place(zoki(rr(1.6,2.4)),(i%2?1:-1)*rr(9,18),0,rr(-19,-11)));
 const P=PH(g,['base','ato']);put(P.base,'jsp',-.5,.85,HL-.35,1.46);put(P.base,'dau',.42,.85,HR+.4,1.36);put(P.base,'tan',.98,.3,HR+.35,1.46);put(P.base,'bsh',-1.05,.1,HL-.3,1.42);put(P.base,'ash',.75,-.75,HR+.3,1.42);put(P.base,'n3',-.7,-.8,HL-.3,1.42);
 {const f=hata('bu');place(f,1.0,.05,-.7,.3,1.6);f.rotation.z=1.45;P.ato.add(f);}
 const cams={base:[0,.85,-.4,-.3,.95,5.6],ato:[0,.7,-1.8,.4,1.4,6.0]};return scRet({g,fog:['#e8dcc4',16,70],cams,on(v){const a=v==='ato';vis(P.base,!a);vis(P.ato,a);vis(sE,a);vis(sD,!a);sun.intensity=a?.45:.85;sun.color.set(a?'#ff9a70':'#ffe8c8');const f=a?'#c08a70':'#e8dcc4';this.fog=[f,16,70];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(){}});}
/* 大聖堂の前の広場。base=条約 kon=結婚 */
function scSeido(){seed=731;const g=new THREE.Group();g.add(sky('#5f9ad8','#f4ecd8','#9a9484'));dayL(g,{sp:[-5,9,7]});flatGround(g,'#b0a690');for(let i=0;i<80;i++)g.add(mesh(box(rr(.3,.6),.012,rr(.25,.45)),M(i%2?'#a0967f':'#beb49c'),rr(-4,4),.005,rr(-7,3),false));g.add(place(kyokai(1),0,0,-16,0,3.0));for(const x of [-1,1])for(let i=0;i<4;i++)g.add(place(mati((i+(x>0?2:0))%4),x*(3.7+i*.15),0,-1-i*1.9,-x*Math.PI/2+x*.25,1.9));
 const P=PH(g,['base','kon']);for(const k of ['base','kon']){for(const [b,x] of [['en',-2.0],['fr',1.35]])P[k].add(place(hata(b),x,0,-2.4,0,1.9));}
 {const t=new THREE.Group();bx(t,1.0,.05,.5,'#6a4426',0,.42,0);bx(t,1.04,.3,.54,'#23458f',0,.3,0);bx(t,.42,.012,.3,'#f6eed8',0,.452,0,0,.1);cy(t,.03,.03,.02,'#b8281e',.13,.465,.1);place(t,0,0,-.1,0,1.2);P.base.add(t);}
 put(P.base,'henb',-.75,.45,HL-.45,1.5);put(P.base,'isb',.7,.4,HR+.5,1.4);put(P.base,'phb',1.1,-.5,HR+.6,1.44);put(P.base,'bi',0,-.85,Math.PI,1.44);put(P.base,'esh',-1.35,-.6,HL-.4,1.42);
 put(P.kon,'henb',-.33,.75,Math.PI-.3,1.5);put(P.kon,'cat',.32,.75,Math.PI+.3,1.4);put(P.kon,'bi',0,-.5,Math.PI,1.46);for(const [k,x,z] of [['isb',1.05,-.1],['phb',1.35,-1.1],['bed',-1.05,-.1],['esh',-1.4,-1.1]])put(P.kon,k,x,z,Math.PI+(x>0?.5:-.5),1.42);
 const cams={base:[0,.95,-.9,-.3,1.0,6.0],kon:[0,.95,-.6,.25,.85,5.6]};return scRet({g,fog:['#f0e8d4',18,70],cams,on(v){const k=v==='kon';vis(P.kon,k);vis(P.base,!k);},update(){}});}
""")
rep("no:scNo,","no:scNo,paris:scParis,hashi:scHashi,seido:scSeido,")
# ---------- 立ち絵 ----------
bef(" montjoie:svgP(",""" louis:svgP(kamiU('#a8783a','')+kao('#f0c8a4',23,29)+kinu('#2f6ad0','#efe6d2',YURI(28,152,.7)+YURI(112,152,.7))+kamiS('#a8783a','bowl')+mayu(1,2.4,'#7a5426')+me2('#4a7a9a',75,1)+hana()+kuti(2)+bousi('#8a2a3a')),
 jean:svgP(kao('#e0b48c',25,32)+kinu('#2e2628','#a87a3a')+kamiS('#3a2a1e','bowl')+mayu(4,3.4,'#2a1c12')+me(75,.8)+hana()+kuti(-2)+siwa+bousi('#1c1618')),
 dauphin:svgP(kamiU('#7a5230','bob')+kao('#f4d0b0',21,28)+kinu('#3a6ac8','#efe6d2',YURI(28,152,.7)+YURI(112,152,.7))+kamiS('#7a5230','bob')+mayu(4,2.2,'#5a3a20')+me2('#5a6a7a',77,1.05)+hana(81)+kuti(-2,95)),
 tanneguy:svgP(kao('#dca880',25,31)+ita('#7a2a2a')+kamiS('#4a3a2a','bowl')+mayu(3,3.4,'#3a2a1c')+me(75,.9)+hana()+siwa+kuti(-1)+hige('#4a3a2a',3)),
 philippe2:svgP(kamiU('#4a3220','')+kao('#ecc29c',22,32)+kinu('#1e1c22','#3a2e26','<path d="M36 126 Q70 172 104 126" stroke="#f0c84a" stroke-width="4" stroke-dasharray="5 3" fill="none"/>')+kamiS('#4a3220','bowl')+mayu(3,2.8,'#3a2616')+me(75,.95)+hana()+kuti(-3)+bousi('#141218')),
 isabeau:svgP(`<path d="M30 160 C24 96 34 32 70 30 C106 32 116 96 110 160Z" fill="#f0d890"/>`+kao('#f0c8a4',24,29)+humei('#6a3a8a','#f4efe2')+`<path d="M44 74 C42 44 56 38 70 38 C84 38 98 44 96 74 C92 54 82 50 70 50 C58 50 48 54 44 74Z" fill="#f0d890"/>`+mayu(2,2,'#6a4a24')+me2('#5a5a7a',75,.95)+hana(79)+siwa+`<path d="M64 95 q6 3 12 0 q-6 -3 -12 0Z" fill="#a83a4a"/><path d="M46 44 L44 30 L54 36 L62 26 L70 35 L78 26 L86 36 L96 30 L94 44 Q70 36 46 44Z" fill="#f0c84a"/>`),
 catherine:svgP(kamiU('#c89a4a','long')+kao('#f6d2b2',21,28)+humei('#d8c8ec','#f4efe2')+kamiS('#c89a4a')+mayu(1,2,'#9a7434')+me2('#4a7a9a',76,1.15)+hana(80)+`<path d="M65 95 q5 4 10 0 q-5 -3 -10 0Z" fill="#c84a5a"/><path d="M46 46 Q70 34 94 46" stroke="#f0c84a" stroke-width="4" fill="none"/>`),
 bedford:svgP(kao('#e8bc96',25,31)+ita('#23458f','#b8281e',YURI(54,132,.6)+YURI(88,158,.6))+kamiS('#7a5230','bowl')+mayu(1,3.2,'#5a3a20')+me(75,.95)+hana()+kuti(0)+hige('#7a5230',2)),
""")
rep("montjoie:'モンジョワ',","montjoie:'モンジョワ',louis:'オルレアン公ルイ',jean:'ブルゴーニュ公ジャン',dauphin:'王太子シャルル',tanneguy:'タンギー',philippe2:'ブルゴーニュ公フィリップ',isabeau:'王妃イザボー',catherine:'カトリーヌ',bedford:'ベッドフォード公',")
# ---------- 記録 ----------
rep("身分:みぶん'","身分:みぶん 王太子:おうたいし 条約:じょうやく 王妃:おうひ 後つぎ:あとつぎ 橋:はし 町:まち 仲直り:なかなおり 罰:ばつ 結婚:けっこん 摂政:せっしょう 大聖堂:だいせいどう 弟:おとうと 兄:あに 命令:めいれい'")
rep("['位','病'","['位','橋','町','罰','弟','兄','病'")
s=s.replace(""",ch:1,col:BL}
};
const CHART=[""",""",ch:1,col:BL},
 louis:{n:'オルレアン公ルイ',y:"Louis d'Orléans",k:'シャルル6世の弟',t:'病気の兄にかわって、国を動かそうとした。1407年、パリの夜の通りで命を落とした。アジャンクールで捕虜になったオルレアン公シャルルの父。',ch:2,col:BL},
 jean:{n:'ブルゴーニュ公ジャン',y:'Jean sans Peur',k:'シャルル6世のいとこ・ブルゴーニュ派の頭',t:'「おそれを知らぬジャン」とよばれた。広い土地とお金を持ち、パリの町の人びとにも人気があった。1419年、モントローの橋で命を落とした。',ch:2,col:GD},
 dauphin:{n:'王太子シャルル',y:'Charles',k:'シャルル6世の息子・のちのシャルル7世',t:'兄たちがつぎつぎになくなり、14歳で後つぎになった。パリをにげ出し、フランスの南にあるブールジュで力をたくわえる。',ch:2,col:BL},
 tanneguy:{n:'タンギー',y:'Tanneguy du Châtel',k:'王太子の家来',t:'パリをにげるとき、王太子を助け出したと伝えられる騎士。モントローの橋の事件にも、かかわったとされる。',ch:2,col:BL},
 philippe2:{n:'ブルゴーニュ公フィリップ',y:'Philippe le Bon',k:'ジャンの息子',t:'「善良公」とよばれる。父を殺されたあと、イングランドと手を組んだ。いつも黒い服を着ていたという。',ch:2,col:GD},
 isabeau:{n:'王妃イザボー',y:'Isabeau',k:'シャルル6世の妃',t:'病気の王にかわって、争う貴族たちのあいだに立った。長いあいだ悪く言われてきたが、最近は見直されている。',ch:2,col:BL},
 catherine:{n:'カトリーヌ',y:'Catherine',k:'シャルル6世の娘・王太子の姉',t:'トロワ条約によって、ヘンリー5世と結婚した。ヘンリー6世の母。',ch:2,col:GD},
 bedford:{n:'ベッドフォード公',y:'Bedford',k:'ヘンリー5世の弟',t:'兄の死後、赤ちゃんの王にかわって、フランスでの政治と戦いを受け持った。力のある、まじめな政治家だったといわれる。',ch:2,col:RD}
};
const CHART=[""",1)
bef("""
];
const EVENTS=[""",""",
 {h:850,nodes:{charles6:[70,70],isabeau:[285,70],louis:[70,240],jean:[285,240],orleans:[70,410],philippe2:[285,410],dauphin:[70,580],henry:[285,580],tanneguy:[70,750],bedford:[285,750],catherine:[180,665]},rels:[
  {a:'charles6',b:'isabeau',l:'夫婦',ev:'futatsu',t:'王が病気のあいだ、王妃イザボーが話し合いの中心に立つこともあった。'},
  {a:'charles6',b:'louis',l:'兄と弟',ev:'yoru1407',t:'ルイは、病気の兄にかわって政治をおこなおうとした。'},
  {a:'louis',b:'jean',l:'争う',ev:'yoru1407',t:'2人はいとこどうし。どちらが国を動かすかをめぐって争い、ジャンがルイを殺させた。'},
  {a:'louis',b:'orleans',l:'父と息子',ev:'yoru1407',t:'父を失ったとき、シャルルは12歳。あと1日で13歳になるところだった。'},
  {a:'jean',b:'philippe2',l:'父と息子',ev:'montereau',t:'父をモントローで殺されたフィリップは、王太子をゆるさなかった。'},
  {a:'orleans',b:'dauphin',l:'アルマニャック派',ev:'futatsu',t:'オルレアン公が捕虜になったあと、この派の人たちは王太子のまわりに集まった。'},
  {a:'philippe2',b:'henry',l:'手を組む',ev:'troyes',t:'フィリップは、父のかたきを討つために、イングランド王と同盟をむすんだ。'},
  {a:'dauphin',b:'henry',l:'王位を争う',ev:'troyes',t:'トロワ条約で、ヘンリー5世がフランスの後つぎとされ、王太子は外された。'},
  {a:'dauphin',b:'tanneguy',l:'守る家来',ev:'paris1418',t:'タンギーは、ねむっていた王太子を助け出し、パリからにがしたと伝えられる。'},
  {a:'henry',b:'bedford',l:'兄と弟',ev:'futari',t:'ヘンリー5世は、死ぬ前に、フランスのことを弟にたのんだ。'},
  {a:'catherine',b:'henry',l:'結婚',m:.45,ev:'troyes',t:'1420年6月に結婚し、つぎの年に息子が生まれた。のちのヘンリー6世である。'}]}""")
rep("""オルレアンを、弟たちが守ることになる。'}
];""","""オルレアンを、弟たちが守ることになる。'},
 {id:'yoru1407',ch:2,y:'1407年 11月23日',n:'パリの夜の事件',img:'paris:yoru',t:'王の弟オルレアン公ルイが、パリの通りで殺された。命じたのは、いとこのブルゴーニュ公ジャンだった。ここから、フランスの貴族どうしの長い争いが始まる。'},
 {id:'futatsu',ch:2,y:'1410年ごろ〜',n:'アルマニャック派とブルゴーニュ派',img:'map:futatsu',t:'オルレアン公の味方は、中心になったアルマニャック伯の名から、アルマニャック派とよばれた。ブルゴーニュ派との争いは、1435年までつづく。'},
 {id:'paris1418',ch:2,y:'1418年 5月',n:'王太子、パリをのがれる',img:'paris:nige',t:'ブルゴーニュ派の軍がパリに入り、王太子は夜のうちに町を出た。パリでは、アルマニャック派の人びとが大勢殺された。'},
 {id:'rouen',ch:2,y:'1417年〜1419年',n:'ノルマンディーを失う',img:'map:norm',t:'ヘンリー5世は、ふたたび海をわたり、北のノルマンディーをつぎつぎに取った。中心の町ルーアンは、冬の長い包囲のすえ、1419年1月に降参した。'},
 {id:'montereau',ch:2,y:'1419年 9月10日',n:'モントローの橋',img:'hashi',t:'仲直りの話し合いのさなかに、ブルゴーニュ公ジャンが王太子の家来たちに殺された。はじめからの計画だったのか、とつぜんの争いだったのか、見方は分かれている。'},
 {id:'troyes',ch:2,y:'1420年 5月21日',n:'トロワ条約',img:'seido',t:'シャルル6世がなくなったら、ヘンリー5世とその子孫がフランスの王になる、という約束。王太子は後つぎから外された。'},
 {id:'futari',ch:2,y:'1422年',n:'二人の王',img:'map:f22',t:'8月にヘンリー5世、10月にシャルル6世がなくなった。赤ちゃんのヘンリー6世と、王太子シャルル。フランスに、2人の王が立つことになった。'}
];""")
# ---------- 台本と作業 ----------
bef("/* 絵：丘の戦い */","""const CH2=[
 {bg:'hall:cho',tag:['1407年','パリの王宮'],pp:['louis','jean'],trio:['louis','jean'],t:'話は、アジャンクールの戦いの8年前にさかのぼる。病気の王にかわって国を動かそうと、2人の貴族がにらみ合っていた。王の弟ルイと、いとこのブルゴーニュ公ジャンである。'},
 {bg:'hall:cho',sp:'louis',t:'兄上がご病気なら、弟のわたしが政治を見るのが当たり前だ。ブルゴーニュ公は、だまっていてもらおう。'},
 {bg:'hall:cho',sp:'jean',right:1,t:'その政治のせいで、税ばかりが重くなっている。パリの人びとは、みな、わたしの味方ですぞ。'},
 {bg:'paris:yoru',tag:['1407年 11月23日 夜','パリ'],ev:'yoru1407',bgm:'senate',t:'仲直りのちかいを立てた、わずか3日後のことだった。オルレアン公ルイは、暗い帰り道でおそわれ、命を落とした。'},
 {bg:'paris:yoru',bgm:'senate',t:'命じたのは、ブルゴーニュ公ジャン。ジャンはそれをみとめたうえで、「国のためにしたことだ」と言いはった。そして、ばつを受けることもなかった。'},
 {bg:'hall:arm',tag:['1410年','オルレアン公の家'],sp:'orleans',t:'父を殺した男が、大きな顔でパリを歩いている。……わたしは、ぜったいにゆるさない。'},
 {bg:'map:futatsu',tag:['1410年ごろ','フランス'],ev:'futatsu',t:'のちにアジャンクールで捕虜になる、あのオルレアン公シャルルである。彼に味方する人たちは「アルマニャック派」、ブルゴーニュ公の味方は「ブルゴーニュ派」とよばれた。国は、まっ二つにわれた。'},
 {bg:'paris:toki',tag:['1418年 5月29日','パリ'],t:'アジャンクールの敗北から3年。イングランドと戦うどころか、争いはまだつづいていた。夜明け前、ブルゴーニュ派の兵が、こっそり開けられた門から、パリになだれこんだ。'},
 {bg:'paris:toki',sp:'onna',bgm:'senate',t:'アルマニャック派の人が、つぎつぎにつかまっています。きのうまで、同じ町でくらしていたのに……。'},
 {bg:'paris:nige',tag:['1418年 5月29日','パリ'],ev:'paris1418',pp:['dauphin','tanneguy'],sp:'tanneguy',t:'殿下、起きてください！ 敵が、すぐそこまで来ています。服はそのままで。さあ、馬へ！'},
 {bg:'paris:nige',sp:'dauphin',right:1,t:'父上と母上は？ ……わたしは、いつパリに帰れるのだ？'},
 {bg:'map:nige',tag:['1418年','パリからブールジュへ'],t:'王太子シャルル、15歳。兄たちがつぎつぎになくなり、1年前に後つぎになったばかりだった。シャルルがふたたびパリに入るのは、19年もあとのことになる。'},
 {bg:'map:norm',tag:['1417年〜1419年','ノルマンディー'],ev:'rouen',t:'このすきを、ヘンリー5世は見のがさなかった。ふたたび海をわたり、北の町をひとつ、またひとつと取っていく。1419年1月には、大きな町ルーアンも降参した。'},
 {bg:'hashi',tag:['1419年 9月10日','モントローの橋'],t:'もう、味方どうしで争っている場合ではない。王太子とブルゴーニュ公ジャンは、川にかかる橋のまん中で、会うことにした。'},
 {bg:'hashi',sp:'jean',t:'殿下。むかしのことは水に流し、力を合わせてイングランドを追いはらいましょう。'},
 {bg:'hashi',sp:'dauphin',right:1,t:'ならば、なぜもっと早く来なかった。ルーアンの人びとは、あなたの助けを待っていたのだぞ。'},
 {bg:'hashi:ato',tag:['1419年 9月10日 夕方','モントローの橋'],ev:'montereau',bgm:'senate',t:'話し合いは、言い争いになった。そして、王太子の家来たちが、ブルゴーニュ公ジャンを殺してしまった。'},
 {bg:'hashi:ato',bgm:'senate',t:'12年前のしかえしだったのだろうか。16歳の王太子が、前から知っていたのかどうかは、いまもわかっていない。ただ、仲直りの道は、これで消えてしまった。'},
 {bg:'hall:kuro',tag:['1419年 秋','ブルゴーニュ公の館'],pp:['philippe2'],sp:'philippe2',t:'父上が、話し合いの席で殺されただと……。王太子の一味は、けっしてゆるさぬ。'},
 {work:'kumu'},
 {bg:'seido',tag:['1420年 5月21日','トロワの大聖堂'],ev:'troyes',pp:['isabeau','catherine'],trio:['isabeau','henry','philippe2'],t:'つぎの年、トロワの町で、ひとつの条約がむすばれた。病気の王にかわって、王妃イザボーとブルゴーニュ公フィリップが、ヘンリー5世と話をまとめたのである。'},
 {bg:'seido:kon',tag:['1420年 6月','トロワ'],trio:['henry','catherine'],t:'王の娘カトリーヌは、ヘンリー5世と結婚する。いまの王がなくなったら、フランスの王冠は、ヘンリー5世のものになる。王太子シャルルは、後つぎから外された。'},
 {bg:'hall:bou',tag:['1420年','ブールジュ'],sp:'dauphin',t:'父上も母上も、わたしではなく、敵の王をえらんだのか……。わたしは、いったいだれなのだ。'},
 {bg:'map:two',tag:['1422年','フランス'],bgm:'senate',t:'ところが、運命はわからない。1422年の8月、ヘンリー5世が病気でたおれた。まだ35歳だった。その2か月後には、シャルル6世もなくなった。'},
 {bg:'hall:aka',tag:['1422年','イングランドの王宮'],pp:['bedford'],t:'のこされたのは、生まれて10か月ほどの赤ちゃん、ヘンリー6世。条約のとおりなら、この子が、イングランドとフランス、2つの国の王である。'},
 {bg:'hall:aka',sp:'bedford',t:'兄上のゆめは、わたしが守る。この子が大きくなるまで、フランスのことは、わたしが引き受けよう。'},
 {bg:'hall:bou',tag:['1422年','ブールジュ'],sp:'tanneguy',t:'いいえ、フランスの王は、殿下……いや、陛下です！ さあ、名のりを上げましょう！'},
 {work:'machi'},
 {bg:'map:f22',tag:['1422年','フランス'],ev:'futari',t:'フランスに、2人の王が立った。北はイングランド、東はブルゴーニュ公。王太子にのこされたのは、おもにロワール川から南だけ。人びとは、からかって「ブールジュの王」とよんだ。'},
 {bg:'map:domr',tag:['1422年','ドンレミ'],t:'そして、東のはずれの小さな村ドンレミは、まわりをブルゴーニュ派にかこまれながら、王太子の味方をつづけていた。ジャンヌは、10歳くらいになっていた。'}
];
""")
bef("/* 上から見た野の図 */","""/* たて（紋章）の絵と、フランスのかんたんな地図 */
const TT2D=(x,y,c,c2='#f0c84a',s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-11 -13 H11 V3 C11 11 5 15 0 17 C-5 15 -11 11 -11 3Z" fill="${c}" stroke="#2a1c10" stroke-width="1.2"/><circle r="4" fill="${c2}"/></g>`;
const SIRO=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#d8ccb0"/>${i}</svg>`;
WORKS.kumu=async function(){
 const W=$('#wk');W.classList.add('on');const D='<div class="wkday">ブルゴーニュ公の館</div>';
 await wkAsk(D,'だれと手を組む？','あなたは、父を殺された若い公爵フィリップ。北からはイングランド軍がせまり、南には王太子の軍がいる。領地を守り、父のかたきを討つには？',[
  {k:'naka',n:'王太子をゆるして、仲直りする',svg:SIRO(TT2D(28,34,'#1e1c22','#c8281e')+TT2D(72,34,'#23458f')+'<path d="M42 34 h16" stroke="#3a7a3a" stroke-width="4"/>')},
  {k:'hito',n:'だれとも組まず、ひとりで両方と戦う',svg:SIRO(TT2D(50,36,'#1e1c22','#c8281e')+TT2D(18,18,'#b8281e','#f0c84a',.8)+TT2D(82,54,'#23458f','#f0c84a',.8)+'<path d="M28 24 l10 6 M72 48 l-10 -6" stroke="#c8281e" stroke-width="3"/>')},
  {k:'ok',n:'イングランド王と同盟をむすぶ',svg:SIRO(TT2D(22,34,'#b8281e')+TT2D(50,34,'#1e1c22','#c8281e')+TT2D(84,34,'#23458f','#f0c84a',.8)+'<path d="M34 34 h5" stroke="#3a7a3a" stroke-width="4"/><path d="M63 34 h9" stroke="#c8281e" stroke-width="3"/>')}],
  {naka:'父を殺した人たちが、王太子のまわりにいる。家来たちも、とてもなっとくしないだろう。',hito:'北と南から、はさみうちにされてしまう。どんなに豊かなブルゴーニュでも、もちこたえられない。'});
 await wkOk(D,'同盟だ！','イングランドの力をかりて、父のかたきを討つ。フランスの大貴族が、敵の国と手を組んだ。この決断が、フランスの運命を大きく変えることになる。');W.classList.remove('on');
};
const FR2D=(x,y)=>`<svg viewBox="0 0 220 130" style="width:100%;height:auto;display:block;border-radius:8px;margin-bottom:8px"><rect width="220" height="130" fill="#3f78a8"/><path d="M116 6 L136 14 L150 26 L176 34 L170 54 L164 66 L172 84 L168 106 L150 110 L134 106 L130 120 L92 116 L76 108 L82 80 L70 62 L44 54 L42 46 L66 46 L70 32 L82 38 L100 32 L104 18Z" fill="#cbbd92" stroke="#7a6a44"/><path d="M146 86 L142 66 L126 56 L112 48 L96 56 L72 58" stroke="#3f78a8" stroke-width="2.4" fill="none"/><path d="M146 44 L130 36 L118 34 L102 28 L92 30" stroke="#3f78a8" stroke-width="2" fill="none"/><text x="98" y="69" font-size="8" fill="#2a4a6a">ロワール川</text><circle cx="${x}" cy="${y}" r="9" fill="none" stroke="#c8281e" stroke-width="2.4"/><circle cx="${x}" cy="${y}" r="4" fill="#c8281e"/></svg>`;
WORKS.machi=async function(){
 const W=$('#wk');W.classList.add('on');const L=[
  ['パリ',118,34,'フランスでいちばん大きな町。1418年に門が開けられて、王太子はここからにげ出した。','a','パリをおさえているのは、ブルゴーニュ派。そのブルゴーニュ公は、イングランドと同盟をむすんでいる。だから、赤ちゃんの王の側になる。'],
  ['オルレアン',112,48,'ロワール川の岸の町。町のあるじは、アジャンクールで捕虜になったまま。その父は、ブルゴーニュ公に殺された。','c','町の人びとは、あるじを苦しめた相手の味方にはならない。王太子の側の、大切な守りの町になる。'],
  ['ランス',138,30,'歴代のフランス王が、王冠をかぶる式をあげてきた町。まわりは、ブルゴーニュ公の味方ばかりだ。','a','王になるための大切な町が、敵の側にある。これでは、王太子は正式な王になる式をあげられない。']];
 for(let i=0;i<L.length;i++){const [n,x,y,t,k,w]=L[i],D=`<div class="wkday">町は、どちらの王に？　${i+1}/3</div>`;
  const O=[{k:k==='a'?'ok':'ng',n:'<b>赤ちゃんの王</b><br>ヘンリー6世の側'},{k:k==='c'?'ok':'ng',n:'<b>王太子</b><br>シャルルの側'}];
  await wkAsk(D,n,FR2D(x,y)+t,O,{ng:'ちょっと待って。だれがだれの味方だったか、もう一度考えてみよう。'});
  await wkOk(D,'そのとおり！',w);}
 W.classList.remove('on');
};
""")
rep("next:'つぎの章：二つにわれた国（準備中）'}","next:'つぎの章：二つにわれた国'},\n {short:'第2章',sub:'第2章',name:'二つにわれた国',year:'1407年〜1422年',pre:CH2,battle:null,\n  did:'フランスの貴族が2つに分かれて争い、王太子シャルルはパリを追われた。トロワ条約で後つぎからも外されたが、2人の王がなくなると、自分こそフランス王だと名のった。',\n  learn:'フランスがあぶなくなったのは、イングランドが強かったからだけではない。しかえしが、つぎのしかえしをよび、味方どうしの争いを止められなかった。敵は、そのすきに入ってきたのである。',\n  next:'つぎの章：ドンレミの村（準備中）'}")
open(F,'w',encoding='utf-8').write(s)
