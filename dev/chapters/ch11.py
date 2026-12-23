exec(open('chapters/lib.py').read())
rep("const NB={","const NB={c7:{c:'#23458f',f:'#f4efe2',fl:'#f0c84a',hr:'#7a5230',hs:'bob',hat:'crown'},c7n:{c:'#f0e8d8',f:'#f4efe2',hr:'#7a5230',hs:'bob',hat:'none'},")
rep("const SP_={","const SP_={ric2:{c:'#8a7a62',hr:'#5a4636'},arc:{c:'#a82a34',st:'#f0c84a',mi:1},")
# 地図
bef(" const labels=[",""" R.reims=grp(route([[2.63,47.69],[3.1,47.75],[3.57,47.8],[3.85,48.05],[4.08,48.3],[4.36,48.95],[4.03,49.25]],bur(),.055),flagM(2.0,48.75,'en',1.8),flagM(4.9,47.4,'bu',2.0));R.reims.add(hring(2.63,47.69,'#ffffff',.5),hring(4.08,48.3,'#ff5a3c',.55),hring(4.03,49.25,'#ffd25a',.75));
 R.reims2=grp(flagM(4.03,49.25,'fr',2.6),flagM(2.0,48.75,'en',1.8),flagM(1.9,47.7,'fr',1.8),flagM(4.9,47.4,'bu',2.0));R.reims2.add(hring(...PA,'#ff5a3c',.6));
""")
bef("L('ドンレミ',5.95,48.46","L('ランス',4.45,49.5,'big',.2,'reims'),L('ランス',4.0,48.95,'big',.2,'reims2'),L('トロワ',4.55,48.2,'hl',.2,'reims'),L('シャロン',4.95,48.95,'hl',.2,'reims'),L('オーセール',3.75,47.55,'pv',.2,'reims'),L('ジアン',2.5,47.4,'hl',.2,'reims'),L('パリ',2.35,49.12,'pv',.3,'reims|reims2'),L('オルレアン',1.7,47.45,'hl',.2,'reims2'),L('ブルゴーニュ公',4.9,46.9,'pv',.3,'reims|reims2'),")
rep("patay:cm(","reims:cm(3.45,47.75,20,10.5),reims2:cm(3.35,47.75,20,10.5),patay:cm(")
rep("kawa9:'f22',","kawa9:'f22',reims:'f22',reims2:'f22',")
# 町の家（いろりの家に足す）：ランスの宿
rep("const P=PH(g,['base','sisai']);it(P.base","const P=PH(g,['base','sisai','yado']);put(P.yado,'jds',-.45,.8,HL-.5,1.4);put(P.yado,'jac',.45,.75,HR+.5,1.48);put(P.yado,'lax',1.2,-.2,HR+.5,1.46);{const h=hata('jd');place(h,-1.5,0,-1.7,.1,1.35);P.yado.add(h);const t=new THREE.Group();bx(t,.9,.05,.5,'#6a4426',0,.5,0);for(const a of [-1,1])for(const b of [-1,1])bx(t,.05,.5,.05,'#5a3a22',a*.38,.25,b*.18);sp(t,.1,'#c8963e',-.2,.57,0,1.4,.7,1);cy(t,.045,.04,.1,'#8a6238',.15,.57,.05);cy(t,.045,.04,.1,'#8a6238',.32,.57,-.08);place(t,.15,0,-.75,.05);P.yado.add(t);}it(P.base")
rep("sisai:[0,.85,-.3,.3,.8,5.3]};return scRet({g,fog:['#2a2018',10,30],cams,on(v){const s=v==='sisai';vis(P.sisai,s);vis(P.base,!s);}","sisai:[0,.85,-.3,.3,.8,5.3],yado:[0,.85,-.3,-.3,.8,5.3]};return scRet({g,fog:['#2a2018',10,30],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);}")
# 場面
bef("function scVoid()","""/* トロワの町の前。base=おなかをすかせた軍 kaigi=会議 mizu=修道士と聖水 yoru=堀をうめる夜（api） aku=門が開く horyo=つれて行かれる捕虜 sato=ふるさとの人 */
function scTro(){seed=951;const g=new THREE.Group();const sD=sky('#6aaae6','#f8eed2','#90a864'),sN=sky('#0c1228','#2c3a5c','#0c0e14'),sA=sky('#5a80b8','#ffd8a4','#8a8a70');stars(sN);g.add(sD,sN,sA);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#a4b45e');okaRow(g,6,-58,-50,-36,36,'#90a670');
 const T=new THREE.Group();g.add(T);for(let i=0;i<9;i++){if(i===4)continue;T.add(place(jouheki(2.3,2.6,'#c4b89c'),-9.2+i*2.3,0,-10));}for(const x of [-7.8,-3.3,3.3,7.8])T.add(place(maruto(3.4,.7,'#6a4a4a'),x,0,-9.9));for(const s of [-1,1])T.add(place(maruto(3.5,.75,'#5a5f74'),s*1.35,0,-9.9));T.add(place(jouheki(1.4,.7,'#c4b89c'),0,2.2,-10));const DR=[];for(const s of [-1,1]){const pv=new THREE.Group();bx(pv,.66,2.1,.09,'#5a3a22',-s*.33,1.05,0);for(const y of [.5,1.5])bx(pv,.62,.1,.03,'#3a2a1c',-s*.33,y,.06);place(pv,s*.66,0,-9.7);T.add(pv);DR.push([pv,s]);}T.add(mesh(box(1.4,2.2,.1),M('#241a14'),0,1.1,-10.6));T.add(place(kyokai(1),2.2,.3,-15,0,2.4));T.add(place(kyokai(),-3.4,.3,-13.5,0,2.0));for(let i=0;i<15;i++)T.add(place(mati(i%4),-8+i*1.2,.2,-11.9-(i%3)*1.1,0,1.55));T.add(mesh(box(26,.02,1.9),M('#5a4c34'),0,.013,-7.9,false));T.add(mesh(box(1.5,.1,2.1),M('#8a6a44'),0,.07,-7.9));for(const [x,k] of [[-5.6,'h4'],[-4.4,'bsh'],[-2.2,'w1'],[2.3,'bsh'],[4.5,'h3'],[5.6,'w2']])T.add(place(soldier(k),x,2.5,-9.85,Math.PI,1.42));T.add(place(hata('bu'),-3.2,3.3,-9.5,0,1.5),place(hata('en'),3.4,3.3,-9.5,0,1.5));
 /* 豆畑 */const BE=new THREE.Group();g.add(BE);for(let r=0;r<7;r++)for(let i=0;i<9;i++){const q=mesh(sph(.13,5,4),M(i%2?'#5a9640':'#6aa648'),(r<4?-2.9+r*.42:1.75+(r-4)*.42)+rr(-.05,.05),.1,-.9-i*.5);q.scale.set(1,1.2,1);BE.add(q);}
 const FA=[];for(let i=0;i<30;i++){const f=new THREE.Group();for(let k=0;k<6;k++)cy(f,.035,.035,1.1,k%2?'#8a6238':'#7a5430',0,Math.sin(k)*.07,Math.cos(k)*.07,0,0,Math.PI/2,5);bx(f,.05,.2,.2,'#c8a860',.25,0,0);bx(f,.05,.2,.2,'#c8a860',-.25,0,0);place(f,-2.6+(i%6)*1.05+rr(-.1,.1),.1+Math.floor(i/12)*.18,-7.4-(i%4)*.3,rr(-.2,.2));g.add(f);FA.push(f);}
 const P=PH(g,['base','kaigi','mizu','yoru','aku','horyo','sato']);const tn=(k,x,z,r=0)=>P[k].add(place(tento('#f0e8d4','#23458f'),x,0,z,r,1.7));
 put(P.base,'mil',-.6,.7,HL-.6,1.42);put(P.base,'mi2',.45,.55,HR+.6,1.42);put(P.base,'fsh',-1.4,-.5,HL-.4,1.42);put(P.base,'fy',1.3,-.4,HR+.5,1.42);put(P.base,'fs3',.1,-1.9,.1,1.42);tn('base',-2.6,-4.2);tn('base',2.9,-4.6);
 put(P.kaigi,'dau',-.1,-.5,Math.PI,1.42);put(P.kaigi,'arc',.75,.25,HR+.5,1.5);put(P.kaigi,'dus',1.35,-.7,HR+.6,1.48);put(P.kaigi,'jds',-.6,.8,Math.PI+.7-Math.PI/1.0-.9,1.4);put(P.kaigi,'n2',-1.25,-.5,HL-.7,1.44);put(P.kaigi,'gol',-.6,-1.4,HL-1.0,1.44);tn('kaigi',-.2,-3.6);P.kaigi.add(place(hata('fr'),1.4,0,-2.4,0,1.9),place(hata('fr'),-1.8,0,-2.4,0,1.9));
 put(P.mizu,'jds',-.55,.75,HL-.4,1.4);const RC=put(P.mizu,'ric2',.6,.65,HR+.45,1.46);put(P.mizu,'mil',-1.4,-.4,HL-.4,1.42);put(P.mizu,'h4',1.4,-.5,HR+.4,1.42);const DW=[];for(let i=0;i<12;i++){const m=mesh(sph(.028,5,4),BM('#bfe4ff'),0,-3,0,false);P.mizu.add(m);DW.push(m);}
 put(P.yoru,'jds',-.45,.6,.2,1.4);put(P.yoru,'mil',.7,.0,.1,1.42);put(P.yoru,'mi2',-1.4,-1.2,.1,1.42);put(P.yoru,'fsh',.2,-2.6,.05,1.42);put(P.yoru,'fy',1.5,-2.2,-.1,1.42);{const h=hata('jd');place(h,-.85,0,.35,.12,1.5);P.yoru.add(h);const C=taihou();place(C,1.5,0,-.9,-.08,1.4);P.yoru.add(C);}const TT=[];for(const [x,z] of [[-1.7,-.4],[1.1,.6],[-.5,-3.4],[2.2,-3.6],[-3.0,-4.0]]){const t=torch();place(t,x,1.0,z,0,1.4);P.yoru.add(t);TT.push(t);}glowL(P.yoru,.5,1.0,1.7,.7,8,'#ffb878');glowL(P.yoru,0,1.6,-5.6,1.3,9);
 put(P.aku,'jds',-.55,.6,.35,1.4);put(P.aku,'dau',.15,.4,.0,1.42);put(P.aku,'dus',.95,.7,-.25,1.5);put(P.aku,'bi',-.35,-3.6,Math.PI,1.46);put(P.aku,'h4',.35,-3.8,Math.PI,1.42);put(P.aku,'h3',-1.1,-4.3,Math.PI,1.42);put(P.aku,'w1',1.0,-4.4,Math.PI,1.38);
 for(let i=0;i<5;i++)put(P.horyo,'bsh',-1.7+i*.95,-2.0-(i%2)*.5,HL-.2,1.42);for(let i=0;i<4;i++){const m=put(P.horyo,['h1','fy','h3','h4'][i],-1.3+i*.95,-1.0,HL-.3,1.4);m.rotation.order='YXZ';m.rotation.x=-.16;}put(P.horyo,'jds',.05,.85,Math.PI-.4,1.4);put(P.horyo,'bsh',.85,.55,HR+.5,1.44);
 put(P.sato,'jds',-.45,.8,HL-.45,1.4);put(P.sato,'h3',.4,.75,HR+.5,1.44);put(P.sato,'h4',1.05,.2,HR+.5,1.44);put(P.sato,'h2',1.6,-.6,HR+.4,1.42);put(P.sato,'mes',-1.3,-.2,HL-.5,1.46);{const h=horse('white',1);place(h,-.7,0,-1.5,2.2,1.45);P.sato.add(h);}
 const cams={base:[0,1.1,-1.8,-.35,1.2,6.2],kaigi:[.0,1.0,-.9,-.35,1.1,6.1],mizu:[0,1.0,-.9,-.3,1.0,5.8],yoru:[-.05,1.2,-2.4,-.35,1.35,6.4],aku:[0,1.15,-2.0,-.3,1.2,6.2],horyo:[0,1.0,-1.0,.3,1.05,6.0],sato:[0,1.0,-.9,-.3,1.0,5.8]};
 const door=k=>DR.forEach(([pv,s])=>pv.rotation.y=s*-1.35*k);const api={reset(){FA.forEach(f=>vis(f,false));},async pile(n){const a=FA.slice(n*10,n*10+10);for(const f of a){const y=f.userData.y||(f.userData.y=f.position.y);vis(f,true);tween(.5,k=>{f.position.y=y+2.2*(1-k*k);});await wait(60);}await wait(420);}};
 const o=scRet({g,fog:['#f2ecd0',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru',a=k==='aku'||k==='horyo';vis(sN,n);vis(sA,a);vis(sD,!n&&!a);vis(T,k!=='sato');vis(BE,k==='base');FA.forEach(f=>vis(f,a));door(a?1:0);sun.intensity=n?.2:.85;sun.color.set(n?'#8a9aff':a?'#ffdcae':'#fff2d6');hemi.intensity=n?.42:.62;const f=n?'#1e2a48':a?'#f6dcb4':'#f2ecd0';this.fog=[f,18,80];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){if(P.mizu.visible){const u=(t*.55)%1.6;DW.forEach((m,i)=>{const k=u*1.5-i*.03;if(k<0||k>1){m.position.y=-3;return;}m.position.set(.35-.8*k,1.05+Math.sin(k*Math.PI)*.35+Math.sin(i*2.1)*.12-(k*.25),.75+Math.cos(i*1.7)*.12);});RC.rotation.z=u<.7?Math.sin(u*9)*.05:0;}if(P.yoru.visible)TT.forEach((q,i)=>q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i)));}});o.api=api;return o;}
/* ランスの大聖堂の中。base=式が始まる kan=王冠 hiza=ひざまずくジャンヌ hiro=町に入る(外) */
function scRans(){seed=961;const g=new THREE.Group();g.add(sky('#2a2834','#3a3444','#1a181e'));lights(g,{hs:'#f0e4d0',hg:'#5a5060',hi:.66,sc:'#ffedc8',si:.75,sp:[-5,10,6],sr:9});const N=new THREE.Group();g.add(N);flatGround(N,'#a89c88');for(let i=-3;i<4;i++)for(let j=0;j<14;j++)if((i+j)%2)N.add(mesh(box(.86,.012,.86),M('#c4b8a0'),i*.88,.004,3-j*.88,false));N.add(mesh(box(1.25,.016,13),M('#23458f'),0,.012,-3,false));for(let j=0;j<11;j++)for(const x of [-.3,.3]){const q=new THREE.Group();yuriM(q,0,0,1.6);place(q,x,.03,2-j*.95);q.rotation.x=-Math.PI/2;N.add(q);}
 for(const s of [-1,1])for(let j=0;j<6;j++){const x=s*2.25,z=2.2-j*2.1;for(const [dx,dz,r] of [[0,0,.24],[.17,.17,.1],[-.17,.17,.1],[.17,-.17,.1],[-.17,-.17,.1]])N.add(mesh(cyl(r,r,5.6,9),M('#c8bca4'),x+dx,2.8,z+dz));N.add(mesh(box(.72,.3,.72),M('#b0a48c'),x,.15,z));N.add(mesh(box(.66,.22,.66),M('#b8ac94'),x,4.1,z));for(let k=0;k<6;k++){const a=k/6*Math.PI/2;const m=mesh(box(.16,1.05,.16),M('#bcb098'),x-s*(1-Math.cos(a))*2.25*.98,5.1+Math.sin(a)*1.9,z);m.rotation.z=s*(a);N.add(m);}if(j<5){N.add(mesh(box(.1,3.2,1.3),M('#8a8294'),s*3.6,2.6,z-1.05,false));const gl=['#3a6ae0','#c8322e','#3a9a5a','#e0a82a'];for(let u=0;u<6;u++)N.add(mesh(box(.05,.42,.3),BM(gl[(u+j)%4]),s*3.52,1.5+u*.46,z-1.05+((u%2)-.5)*.36,false),mesh(box(.05,.42,.3),BM(gl[(u+j+2)%4]),s*3.52,1.5+u*.46,z-1.05-((u%2)-.5)*.36,false));}}
 for(const s of [-1,1])N.add(mesh(box(.2,8,16),M('#a89c88'),s*3.75,4,-3,false));N.add(mesh(box(8,9,.3),M('#b0a48e'),0,4.5,-10.6));const gl=['#3a6ae0','#d8322e','#3a9a5a','#f0b82e','#7a4ac0'];for(const x of [-1.5,0,1.5])for(let u=0;u<9;u++)for(const d of [-.2,.2])N.add(mesh(box(.34,.36,.05),BM(gl[(u*2+(d>0?1:0)+Math.round(x+2))%5]),x+d,1.9+u*.4,-10.42,false));for(let i=0;i<12;i++){const a=i/12*Math.PI*2;for(const r of [.35,.72])N.add(mesh(box(.26,.26,.05),BM(gl[(i+(r>.5?2:0))%5]),Math.sin(a)*r,6.6+Math.cos(a)*r,-10.42,false));}N.add(mesh(sph(.16,8,6),BM('#ffe9a0'),0,6.6,-10.42,false));
 /* 祭壇 */N.add(mesh(box(4.4,.18,2.6),M('#b8ac94'),0,.09,-8.4));N.add(mesh(box(3.2,.18,1.7),M('#c4b8a0'),0,.27,-8.7));{const a=new THREE.Group();bx(a,1.7,.85,.6,'#f6f0e0',0,.42,0);bx(a,1.76,.06,.66,'#d9b04a',0,.86,0);bx(a,.08,.6,.06,'#e8b83a',0,1.2,-.1);bx(a,.38,.08,.06,'#e8b83a',0,1.28,-.1);for(const x of [-.65,-.4,.4,.65]){cy(a,.03,.04,.3,'#f8f4e4',x,1.04,0);sp(a,.03,'#ffd070',x,1.23,0,1,1.8,1);}place(a,0,.36,-8.9);N.add(a);}glowL(N,0,2.2,-7.6,1.1,8,'#ffd890');
 const P=PH(g,['base','kan','hiza']);const crowd=k=>{for(const [q,x,z] of [['n1',-1.5,-1.6],['n2',1.55,-1.7],['alr0',-1.45,-3.0],['n3',1.5,-3.1],['h4',-1.7,-.3],['w1',1.75,-.4],['n2',-1.5,-4.3],['gol',1.5,-4.4],['w3',-1.6,-5.6],['n1',1.6,-5.7]])put(P[k],q==='alr0'?'aly':q,x,z,x<0?HL-.3:HR+.3,1.42);};for(const k of ['base','kan','hiza'])crowd(k);
 const fl=(k,x,z)=>{const h=hata('jd');place(h,x,0,z,-.05,1.65);P[k].add(h);};
 put(P.base,'c7n',.05,-3.6,.0,1.42);put(P.base,'arc',0,-5.0,Math.PI,1.5);put(P.base,'jds',-.75,-2.7,.35,1.4);fl('base',-1.0,-2.85);put(P.base,'p1',.85,-5.3,Math.PI+.4,1.44);put(P.base,'p2',-.85,-5.3,Math.PI-.4,1.44);
 put(P.kan,'c7',.12,-.2,Math.PI,1.46);put(P.kan,'arc',.85,-.75,Math.PI+.5,1.5);put(P.kan,'jds',-.62,-.35,Math.PI-.3,1.4);fl('kan',-.95,-.65);
 put(P.hiza,'c7',.4,.55,HR+.5,1.46);{const j=put(P.hiza,'jds',-.35,.65,HL-.4,1.4,-.17);j.rotation.order='YXZ';j.rotation.x=-.26;}put(P.hiza,'arc',1.15,-.5,HR+.5,1.5);fl('hiza',-1.05,-.5);
 const PT=petals(g,60,'#ffe9a8',3);const PTM=g.children[g.children.length-1];const cams={base:[0,1.35,-4.4,.2,1.5,6.6],kan:[0,1.2,-1.6,-.25,1.0,6.0],hiza:[0,.95,-.6,.3,.95,5.5]};return scRet({g,fog:['#4a4454',14,46],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(PTM,k==='kan');},update(t){if(PTM.visible)PT(t*.5);}});}
""")
rep("pata:scPata,","pata:scPata,tro:scTro,rans:scRans,")
# 町へ入る場面：大聖堂の前の広場に足す
rep("const P=PH(g,['base','kon']);for(const k of ['base','kon']){for(const [b,x] of [['en',-2.0],['fr',1.35]])","const P=PH(g,['base','kon','noel']);{const r1=rider('jdr','white',{deco:1,flag:'jd'}),r2=rider('alr','chest',{deco:1});place(r1,-.4,0,.3,Math.PI-.2,1.42);const s=soldier('dau');P.noel.add(r1);place(r2,.95,0,-1.3,Math.PI+.1,1.42);P.noel.add(r2);const h=horse('grey',1);place(h,.55,0,.1,Math.PI+.15,1.46);const d=soldier('dau:sit');place(d,0,.36,.02,0,.98);h.add(d);P.noel.add(h);[['w1',-1.45,.1],['h4',1.6,.2],['w2',-1.7,-1.1],['h3',1.75,-1.0],['bo',-1.3,-2.2],['g2',1.5,-2.4],['w3',-.6,-3.2],['h1',.4,-3.4]].forEach(([k,x,z])=>put(P.noel,k,x,z,x<0?HL-.35:HR+.35,k==='bo'?1.18:1.4));P.noel.add(place(hata('fr'),-2.1,0,-2.0,0,1.9),place(hata('fr'),1.6,0,-3.4,0,1.9));}for(const k of ['base','kon']){for(const [b,x] of [['en',-2.0],['fr',1.35]])")
rep("kon:[0,.95,-.6,.25,.85,5.6]};return scRet({g,fog:['#f0e8d4',18,70],cams,on(v){const k=v==='kon';vis(P.kon,k);vis(P.base,!k);},update(){}});}","kon:[0,.95,-.6,.25,.85,5.6],noel:[0,1.15,-1.2,-.3,1.05,6.2]};return scRet({g,fog:['#f0e8d4',18,70],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);},update(){}});}")
# 立ち絵
bef(" louis:svgP(",""" charles7:svgP(kamiU('#7a5230','bob')+kao('#f4d0b0',21,28)+kinu('#23458f','#efe6d2',YURI(28,152,.7)+YURI(112,152,.7))+kamiS('#7a5230','bob')+mayu(2,2.2,'#5a3a20')+me2('#5a6a7a',77,1.05)+hana(81)+kuti(2,95)+okan(42)),
 daisikyo:svgP(kao('#e4b890',25,31)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#a82a34"/><path d="M58 116 V170 M82 116 V170" stroke="#f0c84a" stroke-width="7"/><path d="M42 58 L46 22 L70 2 L94 22 L98 58 Q70 46 42 58Z" fill="#f4efe2"/><path d="M70 4 V52 M43 52 Q70 40 97 52" stroke="#d9b04a" stroke-width="6" fill="none"/>`+mayu(1,3,'#8a8278')+me(75,.85)+hana()+siwa+kuti(-1)),
 richard:svgP(kao('#dcaa80',24,31)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#8a7a62"/><path d="M40 112 Q70 138 100 112 L96 102 Q70 122 44 102Z" fill="#7a6a54"/><path d="M44 68 C40 46 48 40 54 42 C60 48 80 48 86 42 C92 40 100 46 96 68 C94 58 90 56 86 56 C76 60 64 60 54 56 C50 56 46 58 44 68Z" fill="#5a4636"/>`+mayu(-2,3,'#4a382a')+me2('#4a5a4a',75,1.15)+hana()+kuti(0)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',charles7:'シャルル7世',daisikyo:'ランス大司教',richard:'修道士リシャール',")
# 記録
yomi("大司教:だいしきょう 聖油:せいゆ 式:しき 戴冠:たいかん 聖水:せいすい 豆:まめ 堀:ほり 宿:やど 税金:ぜいきん")
rep("['位','塔',","['位','豆','式','塔',")
people(""" charles7:{n:'シャルル7世',y:'Charles VII',k:'フランス王',t:'1429年7月17日、ランスで王冠をいただき、正式な王になった。このとき26歳。のちに「勝利王」とよばれるが、戦いよりも、話し合いを好む王だった。',ch:11,col:BL},
 daisikyo:{n:'ランス大司教',y:'Regnault de Chartres',k:'王に冠をのせる聖職者・王の相談役',t:'ランスの大司教だったが、町が敵の側にあったため、長いあいだ自分の教会に入れなかった。王の政治を動かす、力のある人でもあった。',ch:11,col:BL},
 richard:{n:'修道士リシャール',y:'Frère Richard',k:'トロワにいた説教師',t:'長い説教で人気があった。ジャンヌを悪魔の使いかとうたがい、聖水をふりかけたが、そのあと味方になった。',ch:11,col:GD}""")
chart(""" {h:700,nodes:{jacques:[70,70],daisikyo:[285,70],jeanne:[180,240],charles7:[285,410],richard:[70,410],philippe2:[180,580]},rels:[
  {a:'jacques',b:'jeanne',l:'父と娘',ev:'sato11',t:'父はランスまでやって来た。2人が会ったのは、これが最後になったようだ。'},
  {a:'daisikyo',b:'charles7',l:'王冠をのせる',ev:'taikan',t:'大司教が聖油をぬり、王冠をのせて、シャルルは正式な王になった。'},
  {a:'jeanne',b:'charles7',l:'約束を果たす',ev:'taikan',t:'シノンの夜の約束から、4か月あまり。ジャンヌは、本当に王をランスへつれて来た。'},
  {a:'richard',b:'jeanne',l:'うたがいから味方へ',ev:'toro',t:'リシャールは、こわごわと十字を切り、聖水をふりかけながら近づいてきた。'},
  {a:'jeanne',b:'philippe2',l:'仲直りをよびかける',ev:'taikan',t:'戴冠の日、ジャンヌはブルゴーニュ公に、王と仲直りするようにたのむ手紙を送った。'}]}""")
events(""" {id:'toro',ch:11,y:'1429年 7月5日〜10日ごろ',n:'トロワが門を開く',img:'tro:aku',t:'トロワ条約がむすばれた、敵の側の町。ジャンヌが、せめる用意をすすめると、町の人は門を開いた。大きな戦いはおこらなかった。'},
 {id:'taikan',ch:11,y:'1429年 7月17日',n:'ランスの戴冠',img:'rans:kan',t:'シャルル7世が、代々の王と同じランスの大聖堂で、王冠をいただいた。朝9時から午後2時までつづいた、長い式だった。'},
 {id:'sato11',ch:11,y:'1429年 7月',n:'ふるさとの税金',img:'heya:yado',t:'王は、ドンレミととなりのグルーの村の税金を、ジャンヌのためになくした。そのしるしの書類が、いまものこっている。この約束は、300年以上も守られたという。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH11=[
 {bg:'map:reims',tag:['1429年 6月29日','ジアン'],t:'パテーの勝利のあと、王太子シャルルは、ようやく心を決めた。ジアンの町を出て、ランスへ向かう。およそ300キロ、ずっと敵の土地を通る旅である。'},
 {bg:'map:reims',t:'王になるだけなら、どこでもよさそうに思える。だが、フランスの王は代々、ランスの大聖堂で、聖なる油をぬられてきた。それをしなければ、人びとは、本当の王とみとめなかった。'},
 {bg:'tro',tag:['1429年 7月5日','トロワの町'],t:'オーセールの町は、中には入れてくれなかったが、食べ物を売ってくれた。ところが、つぎのトロワは門をかたく閉じた。9年前、シャルルから王位をうばう条約がむすばれた、あの町である。'},
 {bg:'tro',sp:'murabito',right:1,t:'もう何日も、パンを食べてねえ。畑の豆と麦の穂で、腹をごまかしてるんだ。'},
 {bg:'tro:mizu',tag:['1429年 7月','トロワの町の前'],ev:'toro',pp:['richard'],t:'町から、ひとりの修道士が出てきた。うわさの娘が悪魔の使いかどうか、たしかめに来たのだ。十字を切り、聖水をふりまきながら、おそるおそる近づいてくる。'},
 {bg:'tro:mizu',sp:'jeanne',t:'もっと近くへ、どうぞ！ だいじょうぶ、わたし、飛んでいったりしませんから。'},
 {bg:'tro:mizu',t:'リシャールは、すっかりジャンヌが気に入って、町へ帰っていった。それでも、門は開かない。'},
 {bg:'tro:kaigi',tag:['1429年 7月9日ごろ','王太子の陣'],pp:['daisikyo'],sp:'daisikyo',right:1,t:'殿下。食べ物も、お金も、大きな大砲もありません。ここは、いったん引き返すべきです。'},
 {bg:'tro:kaigi',sp:'jeanne',t:'気高い王太子さま、会議はもうおしまいにしましょう。わたしにまかせてください。3日のうちに、この町へおつれします！'},
 {work:'mon'},
 {bg:'tro:aku',tag:['つぎの日の朝','トロワの門'],t:'朝の光の中で、重い門が、ゆっくりと開いた。司教と町の人びとが、かぎを持って出てくる。戦いは、おこらなかった。'},
 {bg:'tro:horyo',tag:['1429年 7月10日ごろ','トロワの門'],t:'敵の兵には、持ち物を持って出ていくことがゆるされた。ところが兵たちは、つかまえていたフランス人の捕虜まで、「自分の持ち物だ」と言って、つれて行こうとした。'},
 {bg:'tro:horyo',sp:'jeanne',t:'待ちなさい！ その人たちを、つれて行かせません！'},
 {bg:'tro:horyo',t:'ジャンヌは門の前に立ち、ひとりも通さなかった。とうとう王太子がお金をはらい、捕虜はみな、その場で自由になった。'},
 {bg:'tro:sato',tag:['1429年 7月14日','シャロンの町の外'],t:'トロワが開いたと聞くと、つぎのシャロンも、すぐに門を開いた。そこには、なつかしい顔がまじっていた。ふるさとの村から、うわさを聞いて歩いてきた人たちである。'},
 {bg:'tro:sato',sp:'murabito',right:1,t:'本当に、ジャネットだ！ よろいなんか着て……。なあ、戦いが、こわくはないのかい？'},
 {bg:'tro:sato',sp:'jeanne',t:'こわいものなんて、ありません。……ただひとつ、うらぎりのほかには。'},
 {bg:'seido:noel',tag:['1429年 7月16日 夕方','ランス'],sp:'onna',t:'ノエル！ ノエル！ 王さま、ばんざい！'},
 {bg:'seido:noel',t:'「ノエル」は、よろこびのさけび声。ランスの町もまた、戦わずに門を開いた。式は、もうあすの朝だ。一晩じゅう、いそがしい用意がつづいた。'},
 {bg:'rans',tag:['1429年 7月17日','ランスの大聖堂'],ev:'taikan',t:'朝9時。大聖堂いっぱいに、歌声がひびいた。大司教が、古いガラスのびんから聖油を取り、シャルルの体にぬっていく。'},
 {bg:'rans:kan',pp:['charles7'],t:'そして、王冠が、その頭にのせられた。母に見すてられ、「ブールジュの王」と笑われたシャルルが、フランス王シャルル7世になったのである。'},
 {bg:'rans:kan',t:'王のすぐそばに、旗を持ったジャンヌがいた。なぜおまえの旗だけが、とのちに裁判で問われて、彼女はこう答えている。「あの旗は、苦労をともにしました。だから、ほまれを受けて当然なのです」'},
 {bg:'rans:hiza',sp:'jeanne_c',t:'優しい王さま。これで、神さまのおのぞみが、かないました。あなたこそ、本当の王さまです……。'},
 {bg:'rans:hiza',t:'ジャンヌは王の足をだいて、泣いた。それを見ていた大勢の人も、いっしょに涙を流したという。'},
 {bg:'heya:yado',tag:['1429年 7月','ランスの宿'],ev:'sato11',sp:'jacques',right:1,t:'……ジャネット。大きくなったな。兵隊と行ってしまう夢を見て、おれは、おまえをしばっておこうとさえ思った。'},
 {bg:'heya:yado',sp:'jeanne',t:'お父さん。だまって出ていって、ごめんなさい。でも、どうしても、行かなくちゃいけなかったの。'},
 {bg:'heya:yado',sp:'jacques',right:1,t:'もう、いい。……母さんも、待っている。いつ、帰ってくるんだ？'},
 {bg:'heya:yado',t:'ジャンヌが、何と答えたのかはわからない。ほうびに何がほしいかと聞かれて、ジャンヌが王にたのんだのは、自分のことではなく、貧しいふるさとの村の税金をなくすことだった。'},
 {bg:'map:reims2',tag:['1429年 7月','ランス'],hero:'jeanne',t:'オルレアンを救い、王をランスへつれて行く。シノンで約束した2つのことは、もう果たした。けれども、パリはまだ、敵の手の中にある。ジャンヌの旅は、終わらなかった。'}
];
""")
bef("/* 上から見た野の図 */","""const TR2D=(i,n)=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="${n?'#1c2848':'#a8cfe6'}"/><rect y="46" width="100" height="24" fill="${n?'#3a4a34':'#9ab05c'}"/><path d="M0 14 h8 v-5 h8 v5 h8 v-5 h8 v5 h36 v-5 h8 v5 h8 v-5 h8 v5 h8 V46 H0Z" fill="${n?'#6a6458':'#c4b89c'}"/><path d="M40 46 V28 a10 10 0 0 1 20 0 V46Z" fill="#4a3020"/><rect y="46" width="100" height="7" fill="${n?'#241c14':'#6a5a3e'}"/>${i}</svg>`;
WORKS.mon=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">トロワの門　${n}/2</div>`,A=SC.tro&&SC.tro.api;
 await wkAsk(D(1),'トロワを、どうする？','町を守る兵は、500人ほど。こちらは、その何倍もいる。だが、食べ物はもうすぐなくなる。町の人は、せめこまれるのをこわがっている。そして、同じフランス人だ。',[
  {k:'kaeru',n:'あきらめて、ロワール川まで引き返す',svg:TR2D('<path d="M78 62 H30 M40 56 l-10 6 l10 6" stroke="#c8281e" stroke-width="4" fill="none"/>')},
  {k:'ok',n:'せめる用意を、町の人に見せつける',svg:TR2D('<path d="M14 66 v-20 M22 66 v-20 M14 62 h8 M14 57 h8 M14 52 h8" stroke="#7a4e28" stroke-width="2.4"/><path d="M66 60 l18 -6 l2 6 l-18 6z" fill="#4a4e56"/><path d="M46 66 V48 M46 49 h14 l-4 5 l4 5 h-14" stroke="#5a3a22" stroke-width="1.6" fill="#fbf8ee"/>')},
  {k:'yaku',n:'町に火をつけて、追い出す',svg:TR2D('<path d="M20 14 q-6 -10 2 -14 q0 6 6 6 q4 4 -2 10z M72 14 q-6 -10 2 -14 q0 6 6 6 q4 4 -2 10z" fill="#ff8a2a"/>')}],
  {kaeru:'ここで帰れば、ほかの町も「シャルルは弱い」と思うだろう。ランスは、もう二度と門を開かない。',yaku:'王になろうという人が、自分の国の町を焼くのか。町の人は、けっしてゆるさないだろう。'});
 await wkOk(D(1),'見せつけよう！','本当にせめる前に、「せめられたら負ける」と思わせる。それで門が開けば、だれも死なずにすむ。');
 show('tro','yoru');if(A)A.reset();
 for(let i=0,n=0;i<3;n++){const h=await wkGauge(D(2),i===0&&!n?'日が落ちた。旗を持ったジャンヌが、馬で走り回り、兵士も騎士も、木のたばを運ぶ。声を合わせて、町の堀へ投げこもう！':`堀が、うまっていく　${i}/3　もう一度、声を合わせて……`,2.1+i*.35,'せーの！',['ドサドサッ！','ばらばら…']);if(h){if(A)await A.pile(i);i++;}else await wait(500);}
 await wkOk(D(2),'堀がうまった！','城壁の上で、町の人が青くなって見ていた。せめられれば、朝にも町は落ちる。人びとは司教のもとへ走り、夜どおし話し合った。');W.classList.remove('on');};
""")
chapter("next:'つぎの章：ランスの戴冠","""{short:'第11章',sub:'第11章',name:'ランスの戴冠',year:'1429年 6月29日〜7月',pre:CH11,battle:null,
  did:'ジャンヌは、敵の土地を通って王太子をランスへつれて行き、トロワの町を戦わずに開かせた。シャルルは大聖堂で王冠をいただき、フランス王シャルル7世になった。',
  learn:'王をえらぶ選挙も、テレビもない時代。だれが本当の王なのかを、国じゅうに知らせる力を持っていたのが、ランスでの式だった。これによって、7歳になっていたヘンリー6世の側は、大きくおくれをとったのである。',
  next:'つぎの章：パリの門（準備中）'}""")
save()
