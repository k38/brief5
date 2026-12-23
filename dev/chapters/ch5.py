exec(open('chapters/lib.py').read())
# 人（jds=よろいで立つジャンヌ、jol=槍を持つジャンヌ、al2/als=若いアランソン公）
rep("const KN={","""const KN={
 jol:{c:'#3c4256',st:'#54483c',dk:'#332a24',hl:'bare',hr:'#3a2618',hs:'bob',w:'lance',sk:'#efc6a2'},jds:{c:'#e8e4da',st:'#dfe4ea',dk:'#a8b0b8',hl:'bare',hr:'#4a3020',hs:'bob',w:'bare',sk:'#efc6a2'},
 al2:{c:'#23458f',c2:'#c8a23a',st:'#5a5248',dk:'#3a342c',hl:'bare',hr:'#8a5a2a',hs:'bowl',w:'flag'},als:{c:'#23458f',c2:'#c8a23a',st:'#5a5248',dk:'#3a342c',hl:'bare',hr:'#8a5a2a',hs:'bowl',w:'bare'},
 aul:{c:'#5a7a3a',hl:'bare',hr:'#4a3828',hs:'bowl',be:1,w:'bare'},auf:{c:'#5a7a3a',hl:'bare',hr:'#4a3828',hs:'bowl',be:1,w:'flag'},""")
rep("const NB={","const NB={daz:{c:'#5a5a6e',f:'#cfc6b4',hr:'#7a5230',hs:'bob',hat:'none'},ven:{c:'#a83a2a',f:'#f4efe2',fl:'#f0c84a',hr:'#5a4a3a',hs:'bowl',hat:'none',be:1},gol:{c:'#c8962a',f:'#f4efe2',hr:'#3a2a1e',hat:'chap',hc:'#a8281e'},")
rep("const ON={","const ON={yol:{c:'#2f5a6a',c2:'#2f5a6a',zu:'#f4efe2'},")
rep("const SP_={","const SP_={dom:{c:'#f0ece0',hr:'#4a3a2a'},aug:{c:'#262428',hr:'#6a4a2a'},gak:{c:'#7a2a2a',hr:'#a8a298'},")
rep("const HT_={","const HT_={kaj:{c:'#7a4a2a',h:'#4a4038',hr:'#3a2a1e',be:1},eka:{c:'#4a6a8a',h:'#4a4038',hood:'#a8483a'},")
i=s.index(" jeanne:svgP(");j=s.index("\n",i);l=s[i:j];s=s[:i]+l.replace("#3a2618','bob'","#5c3c26','bob'")+s[j:]
# 地図
bef(" const labels=[",""" R.loire=grp(flagM(1.6,48.6,'en',2.0),flagM(2.35,46.7,'fr',2.0));R.loire.add(hring(.24,47.17,'#ffd25a',.6),hring(1.9,47.9,'#ff5a3c',.6),hring(.34,46.58,'#ffffff',.5),hring(.69,47.39,'#ffffff',.5));
 R.blois=grp(route([[.69,47.39],[1.33,47.59],[1.9,47.9]],bur(),.055),flagM(1.6,48.6,'en',2.0));R.blois.add(hring(.69,47.39,'#ffffff',.5),hring(1.33,47.59,'#ffffff',.5),hring(1.9,47.9,'#ff5a3c',.7));
""")
bef("L('ドンレミ',5.95,48.46","L('シノン',-.35,47.2,'big',.2,'loire'),L('ポワティエ',.34,46.32,'hl',.2,'loire'),L('トゥール',.6,47.66,'hl',.2,'loire|blois'),L('ブロワ',1.45,47.32,'hl',.2,'blois'),L('オルレアン',1.95,47.62,'big',.3,'loire|blois'),L('イングランド軍',1.1,48.85,'pv',.3,'loire|blois'),")
rep("orl:cm(2.0,47.2,19,10),","orl:cm(2.0,47.2,19,10),loire:cm(1.15,46.5,17,9),blois:cm(1.45,47.0,11.5,6),")
rep("domr:'two',orl:'f22',","domr:'two',orl:'f22',loire:'f22',blois:'f22',")
# 場面
bef("function scVoid()","""/* シノンの町と、丘の上の城。base=待つ sima=城の下の草地で馬を走らせる deru=トゥールを出る */
function scShino(){seed=811;const g=new THREE.Group();g.add(sky('#6aaae0','#f6ead2','#8aa060'));dayL(g,{sp:[-5,9,7]});flatGround(g,'#8fb060');
 const TW=new THREE.Group();TW.position.y=-1.25;g.add(TW);const hl=(x,z,r,h)=>hillAt(TW,x,z,r,h,'#86a45c');hl(-4,-19,9,3.0);hl(4,-19,9,3.0);hl(0,-20,10,3.4);
 for(let i=0;i<7;i++)TW.add(place(jouheki(2.2,1.7,'#d8ceb6'),-6.6+i*2.2,2.55,-16.4));for(const [x,h,r] of [[-7.4,3.4,.75],[-2.2,3.9,.7],[2.6,3.3,.65],[7.2,3.6,.75]])TW.add(place(maruto(h,r,'#4a5470'),x,2.4,-16.2));TW.add(place(joumon(2.2),.2,2.5,-16.1,0,1.1));
 const MA=PH(g,['m','k']);for(let i=0;i<11;i++)MA.m.add(place(mati(i%4),-6.2+i*1.25,0,-8.4-(i%2)*1.5,0,1.25));for(const x of [-1,1])for(let i=0;i<4;i++)MA.m.add(place(mati((i+(x>0?1:3))%4),x*(2.9+i*.3),0,-.6-i*1.9,-x*Math.PI/2+x*.2,1.9));MA.m.add(mesh(box(1.7,.02,15),M('#b0a184'),0,.014,-3.5,false));MA.m.add(place(kyokai(),-4.2,0,-6.6,.4,1.7));
 {const w=water(90,2.6,'#4f8ab0');w.position.set(0,.03,-7.6);MA.k.add(w);for(let i=0;i<16;i++)MA.k.add(place(zoki(rr(1.5,2.4)),(i%2?1:-1)*rr(4.2,12),0,rr(-12,-4)));}kusa(MA.k,60);
 const P=PH(g,['base','sima','sima2','deru']);put(P.base,'jos',-.3,.85,Math.PI-.4,1.36);put(P.base,'mes',.55,.65,HR+.5,1.46);put(P.base,'pos',1.2,-.15,HR+.5,1.46);put(P.base,'w1',-1.25,-.5,HL-.5,1.36);
 const K=[];const r1=rider('jol','dun',{});place(r1,-.1,0,.1,HL-.15,1.46);P.sima.add(r1);K.push(r1);put(P.sima,'als',1.15,-1.5,Math.PI+.4,1.42);put(P.sima,'dau',.5,-1.9,Math.PI+.1,1.38);put(P.sima,'n2',-.6,-2.1,Math.PI-.1,1.4);
 put(P.sima2,'jos',-.5,.85,HL-.5,1.36);put(P.sima2,'als',.4,.75,HR+.5,1.48);{const h=horse('black',1);place(h,.75,0,-1.0,2.2,1.5);P.sima2.add(h);}
 const G=[];for(const [k,c,x,z,o] of [['jd','white',.0,.35,{deco:1,flag:'jd'}],['auf','bay',-1.05,-.6,{}],['met','chest',1.0,-.7,{}],['pou','black',-.35,-1.8,{}],['jug','dun',.75,-2.4,{}]]){const r=rider(k,c,o);place(r,x,0,z,Math.PI-.3,1.42);r.userData.b=rnd()*6;P.deru.add(r);G.push(r);}put(P.deru,'aug',-1.35,.75,HL-.7,1.42);
 const cams={base:[0,1.2,-1.6,-.3,1.0,6.2],sima:[.05,1.1,-.9,-.3,.9,6.2],sima2:[0,1.05,-.5,-.3,.8,5.6],deru:[0,1.05,-.9,-.35,.9,6.2]};return scRet({g,fog:['#f0ead6',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const f=k[0]==='s';vis(MA.k,f);vis(MA.m,!f);vis(TW,k!=='deru');},update(t){if(P.sima.visible)K.forEach(r=>gallop(r.userData.h,t*9,1));if(P.deru.visible)G.forEach(r=>gallop(r.userData.h,t*3+r.userData.b,.22));}});}
/* シノンの大広間（夜）。sou=相談 base=ジャンヌが入る ou=王太子の前 futari=2人で話す */
function scHiro(){seed=821;const g=new THREE.Group();g.add(sky('#120e10','#221812','#0c0a0a'));lights(g,{hs:'#e8c8a0',hg:'#4a3424',hi:.62,sc:'#ffe8cc',si:.55,sp:[-2,8,7],sr:9});flatGround(g,'#7e6c56');for(let i=-5;i<6;i++)for(let j=0;j<13;j++)if((i+j)%2)g.add(mesh(box(.98,.012,.98),M('#8f7c62'),i,0,2.5-j,false));
 g.add(mesh(box(12,5,.3),M('#8f8270'),0,2.5,-8.2));for(const s of [-1,1]){g.add(mesh(box(.3,5,13),M('#8a7d6a'),s*3.5,2.5,-2.5));for(let j=0;j<5;j++)g.add(mesh(box(.3,5,.4),M('#756a58'),s*3.25,2.5,1.5-j*2.3));}for(let j=0;j<6;j++)g.add(mesh(box(7,.24,.26),M('#4a3220'),0,4.2,2-j*2));
 {g.add(mesh(box(2.0,1.7,.7),M('#a89c86'),0,.85,-7.8));g.add(mesh(box(1.3,1.1,.1),M('#1c1412'),0,.6,-7.42));g.add(mesh(box(2.3,.2,.9),M('#8a7e6a'),0,1.75,-7.75));}const f=fire(1.1);f.position.set(0,.1,-7.3);g.add(f);for(const s of [-1,1]){const h=place(hata('fr'),s*1.9-(s>0?0:.6),1.7,-7.9,0,2.0);g.add(h);}
 const T=[];for(const s of [-1,1])for(let j=0;j<4;j++){const t=torch();const z=1.0-j*2.3;place(t,s*3.0,1.45,z,0,1.5);g.add(t);T.push([t,null]);}for(const [x,z] of [[-2.6,.8],[2.6,-1.6],[0,-6.6]]){const l=glowL(g,x,2.0,z,.95,8,'#ffb070');T.push([null,l]);}
 const P=PH(g,['sou','base','ou','futari']);const CR=['n1','n2','n3','gol','ash','n2','n3','n1'];
 const crowd=(k,L)=>L.forEach(([x,z],i)=>put(P[k],CR[i%CR.length],x,z,x<0?HL-.35:HR+.35,1.42));
 put(P.sou,'dau',-.35,.85,Math.PI-.35,1.4);put(P.sou,'gol',.5,.6,HR+.5,1.46);put(P.sou,'n1',-1.2,-.3,HL-.4,1.42);put(P.sou,'yol',1.25,-.4,HR+.5,1.4);
 crowd('base',[[-1.0,-.5],[1.05,-.7],[-.95,-1.4],[1.0,-1.6],[-.9,-2.3],[.95,-2.5],[-.85,-3.2],[.9,-3.4],[-.4,-4.6],[.35,-4.8],[-1.55,-1.9],[1.6,-2.1],[-1.5,-2.9],[1.55,-3.1],[-1.5,-4.0],[1.5,-4.2],[-.95,-4.9],[1.0,-5.1],[0,-5.4]]);put(P.base,'jos',-.2,.1,Math.PI-.3,1.36);put(P.base,'ven',.42,-.35,Math.PI+.35,1.46);
 crowd('ou',[[-1.2,-.7],[1.3,-.7],[-.9,-1.7],[1.0,-1.8],[-.25,-2.2],[-1.6,-2.0],[1.6,-2.2],[.4,-2.7],[-.9,-3.0],[1.1,-3.2],[-.3,-3.6],[-1.5,-3.6],[.6,-4.1],[1.7,-3.9]]);{const j=put(P.ou,'jos',-.5,.9,HL-.3,1.36);j.rotation.order='YXZ';j.rotation.x=-.24;}put(P.ou,'daz',.45,.75,HR+.45,1.42);
 crowd('futari',[[-1.1,-4.4],[-.4,-4.8],[.35,-4.7],[1.1,-4.4],[-1.8,-4.8],[1.8,-4.9]]);put(P.futari,'jos',-.45,.85,HL-.35,1.36);put(P.futari,'daz',.45,.8,HR+.4,1.42);
 const cams={base:[0,1.1,-1.8,-.35,1.3,6.2],sou:[0,.95,-.3,.3,.8,5.4],ou:[0,.95,-.5,-.3,.9,5.6],futari:[0,.9,-.5,.35,.75,5.3]};return scRet({g,fog:['#2a1e16',10,34],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);},update(t){f.scale.y=1.1*(1.1+.25*Math.sin(t*9));T.forEach(([q,l],i)=>{if(q)q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i));if(l)l.intensity=0.9+.12*Math.sin(t*9+i);});}});}
/* ポワティエの家。base=学者たちの問い tegami=手紙 kime=答えが出る */
function scPoi(){seed=831;const g=new THREE.Group();g.add(sky('#2a221c','#3a2e24','#1a1410'));lights(g,{hs:'#f0e4cc',hg:'#5a4a38',hi:.66,sc:'#fff0d0',si:.72,sp:[-5,8,6],sr:8});flatGround(g,'#8a6e4c');for(let i=0;i<16;i++)g.add(mesh(box(9,.012,.03),M('#6a5238'),0,.006,3-i*.5,false));g.add(mesh(box(9,4,.2),M('#d0bf9c'),0,2,-3.4));g.add(mesh(box(9,1.3,.1),M('#6a4a2e'),0,.65,-3.26));for(let i=-6;i<7;i++)g.add(mesh(box(.05,1.2,.04),M('#543a24'),i*.6,.65,-3.2,false));for(const s of [-1,1])g.add(mesh(box(.2,4,8),M('#c4b28e'),s*2.9,2,0,false));
 for(const x of [-1.2,1.2]){g.add(mesh(box(.75,1.2,.05),BM('#eaf2f4'),x,2.35,-3.28,false));for(const q of [-.18,0,.18])g.add(mesh(box(.03,1.2,.07),M('#5a4632'),x+q,2.35,-3.26,false));for(const q of [-.3,0,.3])g.add(mesh(box(.75,.03,.07),M('#5a4632'),x,2.35+q,-3.26,false));}{const c=new THREE.Group();bx(c,.06,.62,.05,'#5a3a22',0,0,0);bx(c,.36,.06,.05,'#5a3a22',0,.12,0);place(c,0,2.45,-3.24);g.add(c);}
 const dai=(P,x,z,ry,w=2.6)=>{const t=new THREE.Group();bx(t,w,.06,.55,'#6a4426',0,.56,0);bx(t,w-.1,.5,.06,'#7a5230',0,.28,.2);for(const s of [-1,1])bx(t,.08,.56,.45,'#5a3a22',s*(w/2-.1),.28,0);for(const [u,c] of [[-.8,'#f4ecd8'],[-.1,'#8a2a2a'],[.6,'#f4ecd8'],[.95,'#2f5a4a']]){if(Math.abs(u)>w/2-.15)continue;bx(t,.26,.05,.2,c,u,.615,0,0,u);}cy(t,.03,.035,.1,'#f6f0dc',.3,.64,-.05);sp(t,.022,'#ffd070',.3,.71,-.05,1,1.7,1);place(t,x,0,z,ry);P.add(t);return t;};
 const P=PH(g,['base','tegami','kime']);dai(P.base,0,-1.05,0);for(const [k,x] of [['gak',-1.05],['dom',-.35],['p1',.4],['gak',1.1]])put(P.base,k,x,-1.6,Math.PI,1.46);put(P.base,'jos',-.05,1.0,.35,1.36);put(P.base,'mes',1.35,.2,HR+.5,1.42);
 dai(P.tegami,.45,.1,0,1.3);put(P.tegami,'p1',.55,-.42,Math.PI+.25,1.46);put(P.tegami,'jos',-.6,.75,HL-.6,1.36);put(P.tegami,'mes',-1.3,-.4,HL-.6,1.44);
 put(P.kime,'dau',-.45,.85,HL-.5,1.4);put(P.kime,'dom',.45,.75,HR+.45,1.48);put(P.kime,'gak',1.2,.0,HR+.5,1.46);put(P.kime,'yol',-1.25,-.2,HL-.6,1.4);
 const cams={base:[0,.95,-.8,.5,1.35,5.9],tegami:[0,.85,-.3,-.3,.85,5.3],kime:[0,.9,-.3,.3,.8,5.4]};return scRet({g,fog:['#3a2e24',12,34],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);},update(){}});}
/* トゥールの仕事場。base=よろい ken=古い剣 hata=旗ができる nakama=仲間 */
function scKobo(){seed=841;const g=new THREE.Group();g.add(sky('#6ab0e8','#f6ecd6','#8a7a60'));dayL(g,{sp:[-4,8,7]});flatGround(g,'#9a8464');
 g.add(mesh(box(7,.02,5.5),M('#8a6e50'),0,.01,-1.6,false));g.add(mesh(box(6.4,3.2,.2),M('#a8946e'),0,1.6,-3.4));for(const x of [-3,-1,1,3])g.add(mesh(box(.16,3.4,.16),M('#5a3e26'),x,1.7,-3.25));g.add(mesh(box(6.4,.16,.16),M('#5a3e26'),0,2.75,-3.22));for(const s of [-1,1])g.add(mesh(box(.18,3.2,3.2),M('#bda67e'),s*3.1,1.6,-1.8));
 const ro=mesh(box(1.1,1.2,.8),M('#7a6e60'),-1.9,.6,-2.8);g.add(ro);g.add(mesh(box(.7,.45,.1),M('#1c1412'),-1.9,.75,-2.38));g.add(mesh(box(.6,2.2,.6),M('#6e6254'),-1.9,2.2,-2.9));const f=fire(.55);f.position.set(-1.9,.6,-2.34);g.add(f);const L=glowL(g,-1.8,1.0,-1.8,1.4,5);
 /* 金床とかべの道具 */{const k=new THREE.Group();cy(k,.18,.2,.42,'#6a4a2e',0,.21,0);bx(k,.42,.13,.17,'#4a4e56',0,.48,0);bx(k,.2,.07,.1,'#4a4e56',.28,.5,0);place(k,-1.25,0,-1.5,.3);g.add(k);}for(let i=0;i<4;i++){const h=new THREE.Group();sp(h,.14,'#b4bcc4',0,0,0,1,1.15,1);cy(h,.145,.15,.06,'#8a929a',0,-.08,0);place(h,.2+i*.5,2.0,-3.2);g.add(h);}g.add(mesh(box(2.2,.06,.3),M('#6a4a2e'),.95,1.8,-3.2));for(let i=0;i<3;i++){const b=new THREE.Group();bx(b,.32,.4,.1,'#c4ccd4',0,0,0);bx(b,.24,.12,.09,'#a8b0b8',0,-.26,0);place(b,.35+i*.6,1.15,-3.2);g.add(b);}
 const P=PH(g,['base','ken','hata','nakama']);
 put(P.base,'jds',-.25,.8,Math.PI-.3,1.4);put(P.base,'kaj',.6,.5,HR+.5,1.44);put(P.base,'mes',-1.2,-.2,HL-.6,1.44);
 {const t=new THREE.Group();bx(t,1.2,.06,.6,'#7a5230',0,.6,0);for(const a of [-1,1])for(const b of [-1,1])bx(t,.07,.6,.07,'#5a3a22',a*.52,.3,b*.23);bx(t,.95,.012,.36,'#8a2a2a',0,.637,0);bx(t,.78,.02,.05,'#b0a898',.08,.655,0);bx(t,.05,.025,.2,'#c8a23a',-.33,.655,0);bx(t,.2,.025,.035,'#5a3a22',-.44,.655,0);for(let i=0;i<5;i++){bx(t,.035,.006,.01,'#6a3a1a',-.2+i*.09,.668,0);bx(t,.01,.006,.035,'#6a3a1a',-.2+i*.09,.668,0);}place(t,0,0,.45,0,.8);P.ken.add(t);}
 put(P.ken,'jds',-.45,-.1,Math.PI-.3,1.4);put(P.ken,'p2',.42,-.1,Math.PI+.3,1.46);put(P.ken,'pos',1.3,-.5,HR+.5,1.44);
 {const h=hata('jd');place(h,-.32,.1,.35,-.05,1.55);P.hata.add(h);}put(P.hata,'jds',-.5,.7,Math.PI-.25,1.4);put(P.hata,'eka',.75,.5,HR+.5,1.44);put(P.hata,'kaj',1.3,-.6,HR+.4,1.44);
 put(P.nakama,'jds',-.15,.85,Math.PI-.2,1.4);put(P.nakama,'aul',.65,.55,HR+.6,1.5);put(P.nakama,'aug',-.95,.45,HL-.6,1.46);put(P.nakama,'h3',-.45,-.75,Math.PI-.3,1.4);put(P.nakama,'h4',.35,-.8,Math.PI+.2,1.42);put(P.nakama,'mes',1.3,-.4,HR+.4,1.44);
 const cams={base:[0,.95,-.4,.3,.9,5.5],ken:[0,.85,-.2,-.25,1.35,5.2],hata:[0,1.05,-.3,.3,.95,5.7],nakama:[0,.95,-.4,-.3,.9,5.6]};return scRet({g,fog:['#f0e6d0',16,60],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);},update(t){f.scale.y=.55*(1.1+.25*Math.sin(t*9));L.intensity=1.3+.2*Math.sin(t*8);}});}
""")
rep("tabi:scTabi,","tabi:scTabi,shino:scShino,hiro:scHiro,poi:scPoi,kobo:scKobo,")
# 立ち絵
bef(" louis:svgP(",""" gerou:svgP(kamiU('#3a2a1e','')+kao('#e4b48c',26,31)+kinu('#c8962a')+kamiS('#3a2a1e','bowl')+mayu(4,3.2,'#2a1c12')+me(75,.85)+hana()+siwa+kuti(-2)+bousi('#a8281e')),
 alenco2:svgP(kamiU('#8a5a2a','')+kao('#f0c49c',23,29)+humei('#23458f','#c8a23a')+YURI(38,150,.8)+YURI(102,150,.8)+kamiS('#8a5a2a','bowl')+mayu(1,2.8,'#6a4420')+me2('#4a7a5a',75,1.1)+hana()+kuti(4)),
 yolande:svgP(`<path d="M32 134 C26 76 36 30 70 28 C104 30 114 76 108 134Z" fill="#f4efe2"/>`+kao('#ecc4a0',23,30)+humei('#2f5a6a','#f4efe2')+`<path d="M44 76 C42 44 56 38 70 38 C84 38 98 44 96 76 C92 54 82 49 70 49 C58 49 48 54 44 76Z" fill="#f4efe2"/><path d="M46 106 Q70 128 94 106 L96 118 Q70 138 44 118Z" fill="#e4dccb"/><path d="M46 46 Q70 32 94 46" stroke="#d9b04a" stroke-width="5" fill="none"/>`+mayu(2,2.2,'#6a5a4a')+me2('#4a5a6a',75,.95)+hana(79)+siwa+kuti(1,95)),
 seguin:svgP(kao('#e0b08a',25,31)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#26242a"/><path d="M44 116 Q70 140 96 116 L104 170 H36Z" fill="#f4f0e4"/><path d="M40 112 Q70 136 100 112 L96 104 Q70 122 44 104Z" fill="#f4f0e4"/>`+`<path d="M44 70 C40 46 48 40 54 42 C60 48 80 48 86 42 C92 40 100 46 96 70 C94 58 90 56 86 56 C76 60 64 60 54 56 C50 56 46 58 44 70Z" fill="#8a8278"/>`+mayu(-2,3.4,'#7a7268')+me(75,.8)+hana()+siwa+kuti(-3)),
 aulon:svgP(kao('#dcaa82',25,31)+ita('#5a7a3a')+kamiS('#4a3828','bowl')+mayu(1,3.2,'#3a2a1c')+me(75,.95)+hana()+siwa+kuti(2)+hige('#4a3828',2)),
 pasq:svgP(kao('#e8ba92',24,30)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#262428"/><path d="M40 114 Q70 142 100 114 L94 104 Q70 124 46 104Z" fill="#3a363c"/><path d="M70 130 v24 M62 138 h16" stroke="#d9b04a" stroke-width="3"/>`+`<path d="M44 68 C40 46 48 40 54 42 C60 48 80 48 86 42 C92 40 100 46 96 68 C94 58 90 56 86 56 C76 60 64 60 54 56 C50 56 46 58 44 68Z" fill="#6a4a2a"/>`+mayu(1,2.6,'#5a3e22')+me(75,1)+hana()+kuti(3)),
""")
rep("jeannette:'ジャンヌ',","jeannette:'ジャンヌ',gerou:'家来',alenco2:'アランソン公',yolande:'ヨランド',seguin:'学者セガン',aulon:'ドーロン',pasq:'パスクレル',")
# 記録
yomi("城:しろ 学者:がくしゃ 旗:はた 槍:やり 証拠:しょうこ 奇跡:きせき 手紙:てがみ 修道士:しゅうどうし 大広間:おおひろま 祈り:いのり 祈って:いのって 刃:は 絵かき:えかき 職人:しょくにん 会議:かいぎ 包囲:ほうい 従者:じゅうしゃ")
rep("['位','馬',","['位','城','旗','槍','刃','馬',")
people(""" jeanne:{n:'ジャンヌ',y:'La Pucelle',k:'自分を「乙女」とよんだ少女',t:'このとき17歳くらい。王太子と学者たちにみとめられ、よろいと旗をあたえられて、オルレアンへ向かう。',ch:5,col:BL},
 alenco2:{n:'アランソン公',y:'Jean d’Alençon',k:'フランス王家につながる若い貴族',t:'アジャンクールで命を落としたアランソン公の息子で、名前も同じジャン。自分も戦いで捕虜になったことがある。ジャンヌは親しみをこめて「美しい公爵さま」とよんだという。',ch:5,col:BL},
 yolande:{n:'ヨランド',y:'Yolande d’Aragon',k:'王太子の妃の母',t:'アンジュー公の家をまとめる、かしこい女の人。王太子を少年のころから支えてきた。ジャンヌのひととなりをたしかめ、オルレアンへ食べ物を送るしたくを助けた。',ch:5,col:BL},
 seguin:{n:'学者セガン',y:'Seguin Seguin',k:'ポワティエの学者・修道士',t:'ジャンヌに問いをぶつけた学者のひとり。20年以上あと、自分が言い負かされた話を、かくさずに語っている。',ch:5,col:BL},
 aulon:{n:'ドーロン',y:'Jean d’Aulon',k:'ジャンヌを守る従者',t:'王太子がえらんだ、まじめで経験のある軍人。いつもジャンヌのそばにいて、のちにいっしょに捕虜になった。',ch:5,col:BL},
 pasq:{n:'パスクレル',y:'Jean Pasquerel',k:'ジャンヌにつきそう修道士',t:'トゥールの町でジャンヌに会い、それからずっと、ミサをあげ、祈りをともにした。',ch:5,col:BL}""")
chart(""" {h:720,nodes:{yolande:[70,70],dauphin:[285,70],jeanne:[180,240],seguin:[70,410],alenco2:[285,410],aulon:[180,440],pasq:[180,620]},rels:[
  {a:'yolande',b:'dauphin',l:'支える',ev:'shinon',t:'ヨランドは、娘を王太子と結婚させ、親がわりになって支えてきた。'},
  {a:'jeanne',b:'dauphin',l:'使命をつげる',ev:'shinon',t:'ジャンヌは、オルレアンを救い、ランスで王冠をいただかせると言った。'},
  {a:'yolande',b:'jeanne',l:'力をかす',ev:'poitiers',t:'ジャンヌのひととなりをたしかめ、送り出すしたくを助けた。'},
  {a:'seguin',b:'jeanne',l:'問いつめる',ev:'poitiers',t:'学者たちの問いに、ジャンヌは少しもひるまなかった。'},
  {a:'jeanne',b:'alenco2',l:'馬をおくる',ev:'shinon',t:'馬に乗り、槍を持って走るジャンヌに感心して、アランソン公は馬をおくった。'},
  {a:'jeanne',b:'aulon',m:.62,l:'守る',ev:'hatajd',t:'ドーロンは、戦場でも、いつもジャンヌのそばにいた。'},
  {a:'aulon',b:'pasq',l:'仲間',ev:'hatajd',t:'軍人と修道士。2人とも、のちにジャンヌのすがたを、くわしく語りのこした。'}]}""")
events(""" {id:'shinon',ch:5,y:'1429年 2月末〜3月はじめ',n:'王太子に会う',img:'hiro',t:'ジャンヌは、シノンの城の大広間で王太子シャルルに会った。着いた日は、2月23日ごろとも、3月4日ごろともいわれる。'},
 {id:'poitiers',ch:5,y:'1429年 3月',n:'ポワティエのとりしらべ',img:'poi',t:'およそ3週間、学者たちがジャンヌを問いただした。記録そのものは失われたが、その場にいた人たちの話がのこっている。'},
 {id:'tegamien',ch:5,y:'1429年 3月22日',n:'イングランドへの手紙',img:'poi:tegami',t:'ジャンヌは、イングランド王やベッドフォード公にあてて、「国へ帰りなさい」という手紙を書きとらせた。'},
 {id:'hatajd',ch:5,y:'1429年 4月',n:'よろいと旗',img:'kobo:hata',t:'トゥールの町で、体に合わせたよろいと、白い旗が作られた。王の会計の記録に、職人にはらったお金がのこっている。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH5=[
 {bg:'map:loire',tag:['1429年 3月はじめごろ','シノン'],t:'王太子シャルルの城、シノン。東のオルレアンでは、イングランド軍の包囲がもう5か月つづいていた。ジャンヌは、着くとすぐに、会いたいと申し出た。'},
 {bg:'shino',tag:['1429年 3月はじめごろ','シノンの町'],sp:'metz',right:1,t:'手紙は、先にとどけてある。だが、すぐには会わせてもらえないらしい。城では、会議がつづいているそうだ。'},
 {bg:'hiro:sou',tag:['1429年 3月はじめごろ','シノンの城'],pp:['dauphin'],sp:'gerou',right:1,t:'いなかの娘が、神のお使いですと？ 敵のまわし者かもしれません。会えば、国じゅうのわらい者ですぞ。'},
 {bg:'hiro:sou',sp:'dauphin',t:'……しかし、オルレアンが落ちれば、つぎはここだ。兵も、お金も、もうほとんどのこっていない。'},
 {bg:'hiro:sou',t:'迷いつづけた2日のあと、王太子は、ようやく会うことに決めた。'},
 {bg:'hiro',tag:['その日の夜','城の大広間'],ev:'shinon',t:'大広間には、50本ものたいまつがもえ、300人をこえる騎士がつめかけていた。ジャンヌは、身分の高い人の案内で、その中へ入っていく。'},
 {bg:'hiro',t:'王太子は、わざと人びとの中にまじって、立っていた。だれも、「あの方だ」とは教えてくれない。'},
 {bg:'hiro:ou',t:'ところがジャンヌは、まっすぐ王太子の前へ進み、おじぎをした。のちに本人は、「声が教えてくれた」と語っている。'},
 {bg:'hiro:ou',sp:'jeanne_o',t:'気高い王太子さま。わたしは、乙女ジャンヌ。神さまのお使いで来ました。オルレアンを救い、あなたをランスへおつれします。あなたは、そこで王冠をいただくのです。'},
 {bg:'hiro:futari',tag:['その日の夜','広間のすみ'],t:'王太子は、ジャンヌをわきへよんで、しばらく2人だけで話した。'},
 {bg:'hiro:futari',sp:'jeanne_o',t:'あなたこそ、フランスの王さまの、本当のあとつぎです。'},
 {bg:'hiro:futari',t:'何を話したのか、くわしいことは、いまもわからない。ただ、もどってきた王太子の顔は、明るくなっていたという。母にまで後つぎから外されたシャルルが、いちばん聞きたかった言葉だったのかもしれない。'},
 {bg:'shino:sima2',tag:['つぎの日','城の下の草地'],pp:['alenco2'],sp:'alenco2',right:1,t:'きみが、うわさの娘か。わたしは、アランソン公ジャン。父は、アジャンクールで命を落とした。わたしも、イングランド軍の捕虜になっていたんだ。'},
 {bg:'shino:sima2',sp:'jeanne_o',t:'よく来てくださいました！ フランス王家の血を引く方は、たくさん集まるほどいいんです。'},
 {bg:'shino:sima',t:'ジャンヌは馬にとび乗ると、槍をかまえて、草地をかけぬけた。農家の娘とは思えないすがたに、アランソン公は感心し、その場で馬を1頭おくった。'},
 {bg:'map:loire',tag:['1429年 3月','シノンからポワティエへ'],t:'それでも、王太子は用心ぶかかった。もし悪魔の使いだったら、国はほろびる。ジャンヌは、南の町ポワティエへ送られ、学者たちにしらべられることになった。'},
 {bg:'poi',tag:['1429年 3月','ポワティエ'],ev:'poitiers',pp:['seguin'],t:'本を何十年も読んできた学者たちと、字の読めない少女。問いは、およそ3週間もつづいた。'},
 {bg:'poi',sp:'seguin',t:'おまえの聞いた「声」とやらは、いったい、どこの言葉で話すのかね？'},
 {bg:'poi',sp:'jeanne_o',right:1,t:'あなたの言葉より、きれいな言葉です！'},
 {bg:'poi',t:'セガンの言葉には、ふるさとの強いなまりがあった。部屋のあちこちで、わらい声がもれる。だが、本当にむずかしい問いは、ここからだった。'},
 {work:'toi'},
 {bg:'poi:tegami',tag:['1429年 3月22日','ポワティエ'],ev:'tegamien',sp:'jeanne_o',t:'わたしは、AもBも知りません。だから、わたしの言うとおりに書いてください。イングランドの王よ、ベッドフォード公よ。フランスの町のかぎを返して、国へ帰りなさい！'},
 {bg:'poi:kime',tag:['1429年 3月','学者たちの答え'],pp:['yolande'],sp:'seguin',right:1,t:'殿下。あの娘に、悪いところは見つかりませんでした。本当に神の使いなのか、それは、わたしたちにも決められません。オルレアンで、たしかめるほかありますまい。'},
 {bg:'poi:kime',sp:'yolande',t:'ならば、いそぎましょう。町の人びとは、おなかをすかせて待っています。食べ物と荷車は、わたしが力になります。'},
 {bg:'kobo',tag:['1429年 4月','トゥールの町'],pp:['jeanne'],t:'職人の町トゥールで、ジャンヌの体に合わせたよろいが作られた。全身をつつむ、みがいた鉄のよろいである。'},
 {bg:'kobo',sp:'jeanne',t:'重い……けれど、ちゃんと動けます。これを着たまま、ねる練習もしなくちゃ。'},
 {bg:'kobo:ken',tag:['1429年 4月','トゥールの町'],t:'ある日、さびた古い剣がとどいた。旅のとちゅうで立ちよった教会に、祭壇のうしろをさがしてほしいと、ジャンヌが手紙を出していたのだ。刃には、十字のしるしが5つあった。'},
 {bg:'kobo:ken',sp:'jeanne',t:'声が、ここにあると教えてくれました。……でも、わたしには、剣よりもっと大切なものがいるんです。'},
 {work:'hata'},
 {bg:'kobo:hata',tag:['1429年 4月','トゥールの町'],ev:'hatajd',sp:'jeanne',t:'わたし、剣より、この旗のほうが、40倍もすき！'},
 {bg:'kobo:nakama',pp:['aulon','pasq'],t:'仲間も集まった。王太子がえらんだ従者のドーロン。祈りをともにする修道士パスクレル。そして、ふるさとから、2人の兄弟もかけつけた。'},
 {bg:'kobo:nakama',sp:'aulon',right:1,t:'戦場では、わたしのそばをはなれないでください。よろしいですね？'},
 {bg:'kobo:nakama',sp:'jeanne',t:'それなら、しっかりついてきてくださいね。わたし、先頭を走りますから！'},
 {bg:'shino:deru',tag:['1429年 4月下旬','ロワール川のほとり'],hero:'jeanne',t:'白い旗が、春の風に大きく広がった。村を出てから、まだ3か月あまり。17歳くらいの少女が、軍とともに歩きはじめる。'},
 {bg:'map:blois',tag:['1429年 4月下旬','オルレアンへの道'],t:'軍と食べ物は、川ぞいの町ブロワに集められた。その先で、オルレアンの町が、助けを待っている。'}
];
""")
bef("/* 上から見た野の図 */","""/* ジャンヌの旗：c=地の色 e=絵 m=文字 */
const HTJ=(c,e,m,big)=>`<svg viewBox="0 0 100 70" ${big?'style="width:76%;height:auto;display:block;margin:0 auto 8px"':''}><rect width="100" height="70" fill="#a8cfe6"/><path d="M12 68 V4" stroke="#5a3a22" stroke-width="3"/><path d="M13 8 H72 L94 20 L78 32 L92 46 L70 54 H13Z" fill="${c}" stroke="#2a1c10" stroke-width=".8"/>${e==='kami'?`<path d="M36 46 C34 34 38 28 42 27 C46 28 50 34 48 46Z" fill="#c8382e"/><circle cx="42" cy="22" r="4.4" fill="#f2cba8"/><circle cx="42" cy="22" r="7.4" fill="none" stroke="#e0a82a" stroke-width="1.6"/>${[[25,1],[59,-1]].map(([x,d])=>`<path d="M${x-4} 47 L${x} 32 L${x+4} 47Z" fill="#8ab0d8"/><circle cx="${x}" cy="29" r="3" fill="#f2cba8"/><path d="M${x-d*2} 34 q${-d*9} -6 ${-d*5} 8z" fill="#f0d890"/>`).join('')}`:e==='ken'?'<path d="M42 14 V44 M34 38 h16 M42 44 v6" stroke="#8a929a" stroke-width="4"/>':e==='kao'?'<circle cx="42" cy="32" r="13" fill="#f2cba8"/><path d="M28 34 a14 15 0 0 1 28 0 l-3 -7 h-22z" fill="#5c3c26"/><path d="M37 33 v2 M47 33 v2 M38 40 q4 3 8 0" stroke="#17120e" stroke-width="1.6" fill="none"/>':''}${m?YURI(70,20,.45,'#e0a82a')+YURI(72,40,.42,'#e0a82a')+YURI(20,17,.4,'#e0a82a')+'<text x="39" y="52" text-anchor="middle" font-size="5" font-weight="700" fill="#8a2a20">JHESUS MARIA</text>':''}</svg>`;
/* 言葉のふきだし */
const FK2D=i=>`<svg viewBox="0 0 100 60"><rect width="100" height="60" fill="#d8ccb0"/><path d="M10 6 H90 V42 H40 L30 54 L28 42 H10Z" fill="#fbf6ea" stroke="#5a4632" stroke-width="1.6"/>${i}</svg>`;
WORKS.toi=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">学者たちの問い　${n}/2</div>`,P=`<p>答えるのは、あなたです。</p>`;
 await wkAsk(D(1),'「神がフランスを救うつもりなら、兵士はいらないのではないか？」','ジャンヌは、オルレアンへ行くために、兵士をかしてほしいとたのんでいる。どう答える？',[
  {k:'iranai',n:'「そのとおりです。兵士はいりません」',svg:FK2D('<path d="M34 12 L66 36 M66 12 L34 36" stroke="#c8281e" stroke-width="5"/>')},
  {k:'ok',n:'「兵士が戦い、神さまが勝たせてくださるのです」',svg:FK2D(KS2D(36,31,.8)+'<path d="M72 12 l3 8 h8 l-6 5 l2 9 l-7 -5 l-7 5 l2 -9 l-6 -5 h8z" fill="#e0a82a"/>')},
  {k:'sira',n:'「むずかしくて、わかりません」',svg:FK2D('<text x="50" y="34" text-anchor="middle" font-size="28" fill="#5a4632">？</text>')}],
  {iranai:'「では、兵をかす必要はないな」と言われてしまう。オルレアンへは、ひとりで行くことになる。',sira:'「自分の使命もわからないのか」と、学者たちは首をふるだろう。'});
 await wkOk(D(1),'みごとな答え！','人は力をつくし、そのうえで神にたよる。問いを出した学者も、これには満足したという。');
 await wkAsk(D(2),'「信じてほしければ、いまここで、しるしを見せなさい」','しるしとは、神の使いだという証拠のこと。証拠がなければ、兵士をあずけるわけにはいかない、と学者は言う。',[
  {k:'mise',n:'「わかりました。ここで奇跡を起こします」',svg:FK2D('<path d="M50 9 v28 M36 23 h28 M40 13 l20 20 M60 13 l-20 20" stroke="#e0a82a" stroke-width="3.4"/>')},
  {k:'kaeru',n:'「うたがうなら、村へ帰ります」',svg:FK2D('<path d="M38 36 V24 L50 12 L62 24 V36Z" fill="#a88a4a"/><path d="M22 28 h12 l-5 -5 M34 28 l-5 5" stroke="#5a4632" stroke-width="2.6" fill="none"/>')},
  {k:'ok',n:'「オルレアンへ行かせてください。そこで見せます」',svg:FK2D('<path d="M34 36 V18 h5 v4 h5 v-4 h6 v4 h5 v-4 h5 v18Z" fill="#8a8a92"/><path d="M66 36 V10 h14 l-4 5 l4 5 h-14" stroke="#5a3a22" stroke-width="1.6" fill="#fff"/>')}],
  {mise:'できもしない約束をすれば、うそつきとして、すべてが終わってしまう。',kaeru:'これまで助けてくれた人たちの思いが、むだになってしまう。オルレアンも救えない。'});
 await wkOk(D(2),'学者がだまった！','「しるしを見せるために、ポワティエへ来たのではありません！」 ジャンヌは、きっぱりとそう言ったという。');W.classList.remove('on');};
WORKS.hata=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">旗をつくる　${n}/3</div>`,G='#2f55a4',S='#f8f5ec';
 await wkAsk(D(1),'布は、何色にする？','旗は、戦場で「わたしはここにいる」と知らせる目じるし。遠くからでも、すぐにジャンヌの旗だとわかるようにしたい。',[
  {k:'ao',n:'青',svg:HTJ(G)},{k:'cha',n:'土のような茶色',svg:HTJ('#8a6e4c')},{k:'ok',n:'白',svg:HTJ(S)}],
  {ao:'青は、フランス王家の旗の色。味方の騎士たちの旗とならぶと、どれがだれの旗か、わからなくなる。',cha:'野原や城壁の色にまぎれて、遠くからは見えない。'});
 await wkOk(D(1),'白にしよう！',HTJ(S,'','',1)+'白い布は、日の光をあびると、遠くからでもよく見える。');
 await wkAsk(D(2),'まん中に、何をえがく？','ジャンヌは、「神さまのお使い」としてオルレアンへ行く。見た人が、それをひと目でわかる絵にしたい。',[
  {k:'ok',n:'神さまと、2人の天使',svg:HTJ(S,'kami')},{k:'ken',n:'するどい剣',svg:HTJ(S,'ken')},{k:'kao',n:'自分の顔',svg:HTJ(S,'kao')}],
  {ken:'強そうだけれど、ほかの騎士とかわらない。なぜジャンヌが来たのかが、つたわらない。',kao:'自分をほめてもらうために行くのではない。ジャンヌなら、きっといやがるだろう。'});
 await wkOk(D(2),'りっぱな旗だ！',HTJ(S,'kami',1,1)+'まわりには、金のゆりの花。それに、「イエス・マリア」の文字も入った。ジャンヌは、声に言われたとおりにえがかせた、と語っている。');
 await wkAsk(D(3),'戦場で、だれがこの旗を持つ？','旗を持つと、片手がふさがる。馬に乗って、剣や槍で戦うのは、むずかしくなる。',[
  {k:'tuyo',n:'力の強い騎士に持たせ、自分は剣で戦う',svg:YO2D(KS2D(34,44,.9)+HT2D(76,34,'#c4ccd4','#5c3c26',0,1)+'<path d="M84 42 V18" stroke="#8a929a" stroke-width="3"/>')},
  {k:'ok',n:'ジャンヌが、自分で持つ',svg:YO2D(HT2D(42,34,'#c4ccd4','#5c3c26',0,1.2)+'<path d="M54 58 V6 M54 7 h28 l-6 8 l6 8 h-28z" stroke="#5a3a22" stroke-width="1.8" fill="#fbf8ee"/>')},
  {k:'simau',n:'よごれないように、教会へしまっておく',svg:YO2D('<path d="M28 58 V34 L50 18 L72 34 V58Z" fill="#cfc6b2"/><path d="M50 18 V6 M45 10 h10" stroke="#5a4632" stroke-width="2.4"/><path d="M44 58 V44 a6 6 0 0 1 12 0 v14z" fill="#4a3220"/>')}],
  {tuyo:'剣で戦えば、だれかを殺すことになる。ジャンヌは、それがいやだった。',simau:'それでは、味方をはげますことができない。'});
 await wkOk(D(3),'旗をかかげて、前へ！','ジャンヌは、のちにこう語っている。「人を殺したくなかったから、旗を持ったのです」');W.classList.remove('on');};
""")
chapter("next:'つぎの章：シノンの城","""{short:'第5章',sub:'第5章',name:'シノンの城',year:'1429年 3月〜4月',pre:CH5,battle:null,
  did:'ジャンヌは王太子シャルルに会い、オルレアンを救うとちかった。学者たちの問いにもひるまず、よろいと旗、そして仲間を得て、軍とともに出発した。',
  learn:'王太子たちは、ジャンヌをすぐに信じたわけではない。長い時間をかけてしらべ、それでも答えは出なかった。負けつづけて、ほかに道がなくなっていたことが、17歳くらいの少女に軍をつけるという決断を、あとおししたのだろう。',
  next:'つぎの章：オルレアンへ（準備中）'}""")
save()
