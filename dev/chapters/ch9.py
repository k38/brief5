exec(open('chapters/lib.py').read())
rep("const KN={","""const KN={
 aly:{c:'#23458f',c2:'#c8a23a',hl:'bare',hr:'#8a5a2a',hs:'bowl',w:'bare'},alr:{c:'#23458f',c2:'#c8a23a',hl:'bare',hr:'#8a5a2a',hs:'bowl',w:'flag'},alk:{c:'#23458f',c2:'#c8a23a',hl:'bac',w:'sword'},reg:{c:'#7a6a3a',hl:'bare',hr:'#4a3424',hs:'bowl',w:'sword'},""")
rep("const ON={","const ON={dch:{c:'#4a8a7a',c2:'#4a8a7a',zu:'#f4efe2'},")
# 大砲の部隊
rep("function taihou(){return baked('tai',()=>{","function taihou(mt){return baked('tai',()=>{")
i=s.index("function taihou(mt)");j=s.index("\n",i);l=s[i:j];assert l.endswith("return g;});}");s=s[:i]+l[:-3]+",mt);}"+s[j:]
rep("if(u.cart){const c=niguruma(mt)","if(u.hou){const c=taihou(mt);c.scale.setScalar(.95);c.position.set(.0,0,.0);st.add(c);const q=soldier(u.side==='r'?'fy':'ec',mt);q.scale.setScalar(1.2);q.position.set(.3,0,.24);st.add(q);}\n else if(u.cart){const c=niguruma(mt)")
rep(" if(u.cart)return `<ellipse"," if(u.hou)return `<ellipse cx=\"30\" cy=\"52\" rx=\"24\" ry=\"5.6\" fill=\"${ringC(u)}\" opacity=\".75\"/><path d=\"M8 24 L46 14 L50 26 L12 38Z\" fill=\"#4a4e56\"/><path d=\"M14 22 l4 14 M26 19 l4 14 M38 16 l4 13\" stroke=\"#7a7e86\" stroke-width=\"3\"/><path d=\"M20 38 H54 V46 H20Z\" fill=\"#6a4628\"/><circle cx=\"12\" cy=\"47\" r=\"5\" fill=\"#8a867c\"/>`;\n if(u.cart)return `<ellipse")
rep("if(u.noatk&&!u.vip)tags.push(","if(u.hou&&u.side==='r')tags.push('正面（上）の壁をうてる・2発でくずれる');if(u.noatk&&!u.vip&&!u.hou)tags.push(")
rep("const adjStk=u=>","""/* 大砲：同じ列の、上にある最初の壁（6マス先まで） */
const houT=u=>{for(let y=u.y-1;y>=Math.max(0,u.y-6);y--){const c=MAP[y][u.x];if(c==='Y')return [[u.x,y]];if(c==='Q')return [];}return [];};
async function houAct(u){const [x,y]=houT(u)[0],k=key(x,y),a=u.obj.position.clone(),b=wp(x,y);u.obj.rotation.y=defFace(u);const m=new THREE.Mesh(sph(.13,8,6),M('#6a665e'));BT.fx.add(m);pop(u,'ドン！','s');const o0=u.obj.position.z;tween(.25,q=>{u.obj.position.z=o0+Math.sin(q*Math.PI)*.18;});
 await tween(.55,q=>{m.position.lerpVectors(a,b,q);m.position.y=.4+Math.sin(q*Math.PI)*.9;});BT.fx.remove(m);F.wh=F.wh||{};F.wh[k]=(F.wh[k]||0)+1;const sg=STK[k];if(sg)await tween(.3,q=>{sg.position.x=b.x+Math.sin(q*40)*.05*(1-q);});
 if(F.wh[k]>=2){pop({obj:{position:b}},'壁がくずれた！','s');if(sg){await tween(.6,q=>{sg.position.y=-1.3*q*q;sg.rotation.x=.25*q;});sg.parent&&sg.parent.remove(sg);delete STK[k];}setTile(x,y,'e');F.br=(F.br||0)+1;for(let i=0;i<7;i++){const r=mesh(geo('rk'+(i%2?.12:.17),()=>new THREE.DodecahedronGeometry(i%2?.12:.17,0)),M(i%2?'#b8b0a0':'#a39a88'),b.x+rr(-.38,.38),.08,b.z+rr(-.35,.35));r.userData.noPick=1;BT.fx.parent.add(r);}}
 else{pop({obj:{position:b}},'ひびが入った','s');if(sg)sg.rotation.z=.06;}}
const adjStk=u=>(BD&&BD.hou)?(u.hou?houT(u):[]):""")
rep(" if(BD.burn){const [x,y]=adjStk(u)[0];"," if(BD.hou){await houAct(u);await wait(300);reset();S.busy=false;render();await after();return;}\n if(BD.burn){const [x,y]=adjStk(u)[0];")
rep("w===BD.bLose&&BD.bHist||LOSEH","w===BD.bLose&&BD.bHist||(BD.lh||{})[w]||LOSEH")
# 地図
bef(" const labels=[",""" R.kawa9=grp(flagM(1.62,48.35,'en',1.8));R.kawa9.add(hring(1.9,47.9,'#ffd25a',.6),hring(2.12,47.865,'#ff5a3c',.45),hring(1.69,47.82,'#ff5a3c',.45),hring(1.63,47.78,'#ff5a3c',.01),hring(1.6,47.75,'#ff5a3c',.45));
""")
bef("L('ドンレミ',5.95,48.46","L('ジャルジョー',2.42,47.72,'big',.2,'kawa9'),L('オルレアン',1.95,48.02,'hl',.2,'kawa9'),L('マン',1.52,47.94,'pv',.2,'kawa9'),L('ボージャンシー',1.55,47.6,'pv',.2,'kawa9'),")
rep("toku:cm(1.8,47.3,11,6),","toku:cm(1.8,47.3,11,6),kawa9:cm(1.95,47.45,8,4.4),")
rep("toku:'f22',","toku:'f22',kawa9:'f22',")
# ロシュの城（大広間に足す）と、公妃との約束（城の下の草地に足す）
rep("const P=PH(g,['sou','base','ou','futari']);","const P=PH(g,['sou','base','ou','futari','roche']);{const j=put(P.roche,'jds',-.45,.9,HL-.35,1.38);j.rotation.order='YXZ';j.rotation.x=-.24;}put(P.roche,'dau',.45,.75,HR+.45,1.42);put(P.roche,'dus',-1.2,-.4,HL-.5,1.48);put(P.roche,'gol',1.25,-.4,HR+.5,1.46);put(P.roche,'n1',.55,-1.6,HR+.3,1.42);put(P.roche,'n2',-.4,-1.9,Math.PI,1.42);")
rep("ou:[0,.95,-.5,-.3,.9,5.6],futari:","ou:[0,.95,-.5,-.3,.9,5.6],roche:[0,.95,-.5,.3,.9,5.6],futari:")
rep("const P=PH(g,['base','sima','sima2','deru']);","const P=PH(g,['base','sima','sima2','stuma','deru']);put(P.stuma,'jds',-.5,.85,HL-.5,1.4);put(P.stuma,'dch',.4,.75,HR+.5,1.38);put(P.stuma,'aly',1.15,.0,HR+.4,1.48);{const h=horse('chest',1);place(h,-.9,0,-1.3,2.4,1.45);P.stuma.add(h);}")
rep("sima2:[0,1.05,-.5,-.3,.8,5.6],","sima2:[0,1.05,-.5,-.3,.8,5.6],stuma:[0,1.05,-.5,.3,.8,5.6],")
# 場面
bef("function scVoid()","""/* ジャルジョーの町の前。base=近づく軍 yoru=よびかけ hou=大砲（api） tama=場所をかえて isi=はしごと石 kou=サフォーク伯の降参 */
function scJar(){seed=931;const g=new THREE.Group();const sD=sky('#64a2dc','#f4ead2','#88a064'),sN=sky('#0c1226','#2a3858','#0c0e14');stars(sN);g.add(sD,sN);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#9ab062');okaRow(g,6,-58,-48,-36,36,'#8aa67a');
 const T=new THREE.Group();g.add(T);for(let i=0;i<9;i++){if(i===5)continue;T.add(place(jouheki(2.2,2.5),-9.4+i*2.2,0,-10));}for(const x of [-7.6,-3.2,5.4,8.6])T.add(place(maruto(3.3,.75,'#5a5f74'),x,0,-9.9));T.add(place(joumon(2.8),-1.1,0,-9.75,0,1.15));T.add(place(kyokai(1),-2.4,.3,-14,0,2.2));for(let i=0;i<15;i++)T.add(place(mati(i%4),-8+i*1.2,.2,-11.8-(i%3)*1.1,0,1.55));T.add(mesh(box(26,.02,1.5),M('#5a4c34'),0,.013,-8.2,false));for(const [x,k] of [[-4.6,'ea'],[-2.6,'esh'],[3.6,'ec'],[.4,'ea']])T.add(place(soldier(k),x,2.4,-9.85,Math.PI,1.42));T.add(place(hata('en'),-3.2,3.2,-9.5,0,1.5));
 /* くずれる塔と、がれき */const TW=new THREE.Group();TW.add(place(maruto(3.9,.95,'#6a5a5a'),0,0,0));TW.add(place(hata('en'),.2,3.6,.4,0,1.4));place(TW,1.55,0,-9.8);T.add(TW);const GA=new THREE.Group();for(let i=0;i<34;i++){const r=mesh(geo('rkj'+i%3,()=>new THREE.DodecahedronGeometry([.2,.3,.42][i%3],0)),M(['#b8b0a0','#a39a88','#c4bcac'][i%3]),1.55+rr(-1.5,1.5)*(1-(i%5)*.12),.12+(i%5)*.16,-9.4+rr(-1.0,1.1));r.rotation.set(rnd()*3,rnd()*3,0);GA.add(r);}T.add(GA);
 for(const [v,x,z,r] of [[0,-4.4,-3.2,.8],[2,4.6,-3.6,-.7],[1,-5.6,-5.2,.6],[0,6.0,-1.4,-.9]])g.add(place(ie(v),x,0,z,r,1.7));for(let i=0;i<16;i++)g.add(place(zoki(rr(1.5,2.3)),(i%2?1:-1)*rr(6,14),0,rr(-7,0)));
 const P=PH(g,['base','yoru','hou','tama','isi','kou']);const K=[];for(const [k,c,x,z,o] of [['jdr','white',-.45,.35,{deco:1,flag:'jd'}],['alr','chest',.7,.15,{deco:1}],['lah','black',1.6,-.9,{}]]){const r=rider(k,c,o);place(r,x,0,z,.2,1.44);P.base.add(r);K.push(r);}for(const [k,x,z] of [['mil',-1.4,-1.0],['fsh',.1,-1.8],['mi2',-.7,-2.6],['fs3',.9,-2.7],['fy',-1.7,-2.4]])put(P.base,k,x,z,.1,1.42);
 put(P.yoru,'jds',-.4,.65,.3,1.4);put(P.yoru,'aly',.5,.75,-.2,1.5);{const h=hata('jd');place(h,-.8,0,.4,.12,1.5);P.yoru.add(h);const t=torch();place(t,.95,1.0,.4,0,1.4);P.yoru.add(t);glowL(P.yoru,.7,1.4,1.0,1.1,7);}put(P.yoru,'eca',-.6,-9.7,Math.PI,1.5,2.4);
 const C1=taihou(),C2=taihou();place(C1,-.55,0,-.7,-.12,1.7);place(C2,1.05,0,-1.2,-.04,1.7);P.hou.add(C1,C2);put(P.hou,'kaj',-1.25,-.1,HL+.4,1.44);put(P.hou,'fy',.3,-.1,HR-.3,1.42);put(P.hou,'aly',1.25,.75,HR+.9,1.5);put(P.hou,'jds',-.35,.95,.3,1.4);for(const [x,z] of [[-1.35,.8],[-1.15,.95],[-1.25,.85]]){const b=mesh(sph(.13,8,6),M('#8a867c'),x,x===-1.25?.33:.13,z);P.hou.add(b);}
 put(P.tama,'jds',-.45,.8,HL-.35,1.4);put(P.tama,'aly',.45,.7,HR+.45,1.5);put(P.tama,'fsh',1.3,-.8,.1,1.42);put(P.tama,'mil',-1.3,-.9,.1,1.42);for(const [x,z] of [[-.4,-2.6],[.7,-3.0]])put(P.tama,'mi2',x,z,.05,1.42);
 {const L=new THREE.Group();for(const u of [-.18,.18])bx(L,.05,3.2,.05,'#8a6238',u,1.6,0);for(let i=0;i<10;i++)bx(L,.36,.04,.04,'#8a6238',0,.2+i*.31,0);place(L,.75,0,-1.0);L.rotation.x=-.42;P.isi.add(L);const wl=new THREE.Group();for(let i=0;i<3;i++)wl.add(place(jouheki(2.2,2.5),-2.2+i*2.2,0,-2.7));wl.add(place(maruto(3.2,.75,'#5a5f74'),-2.3,0,-2.6));P.isi.add(wl);wl.add(place(soldier('ea'),.2,2.4,-2.6,Math.PI,1.42),place(soldier('esh'),1.3,2.4,-2.6,Math.PI,1.42));const n=soldier('jds');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,-.25,.16,.95,.35,1.4);q.rotation.order='YXZ';q.rotation.x=-1.05;P.isi.add(q);for(const [x,z,s] of [[.35,.95,.13],[.5,.7,.09],[.2,.55,.07]])P.isi.add(mesh(new THREE.DodecahedronGeometry(s,0),M('#a39a88'),x,s*.7,z));const h=hata('jd');place(h,-.95,.07,.9,.4,1.3);h.rotation.z=1.38;P.isi.add(h);put(P.isi,'aul',-1.1,-.35,HL-.8,1.48);put(P.isi,'mil',1.35,.1,HR+.5,1.42);}
 put(P.kou,'eca',-.4,.8,HL-.5,1.5);put(P.kou,'reg',.5,.7,HR+.5,1.46);put(P.kou,'esh',-1.2,-.3,HL-.4,1.42);put(P.kou,'mil',1.25,-.3,HR+.4,1.42);put(P.kou,'fs3',.2,-1.8,Math.PI,1.42);smoke(g,2.4,2.0,-11,9,1.5);const BL_=mesh(sph(.16,8,6),M('#6a665e'),0,-5,0);g.add(BL_);const SP=[];for(let i=0;i<5;i++){const m=mesh(sph(.3,7,5),M('#e8e4dc',{transparent:true,opacity:.8}),0,-5,0,false);g.add(m);SP.push(m);}
 let hit=0;const cams={base:[0,1.1,-2.0,.35,1.2,6.3],yoru:[0,1.15,-1.8,.35,1.15,6.2],hou:[.35,1.25,-2.2,-.3,1.35,6.4],tama:[0,1.0,-1.0,-.3,1.0,5.8],isi:[0,.85,-.8,-.3,1.45,5.6],kou:[0,.95,-.6,.3,.9,5.6]};
 const api={reset(){hit=0;TW.position.set(1.55,0,-9.8);TW.rotation.set(0,0,0);vis(TW,true);vis(GA,false);},async fire(ok){const C=hit%2?C2:C1,p=C.position,z0=p.z,a=V3(p.x,.75,p.z-.9),b=ok?V3(1.55+rr(-.3,.3),1.0,-9.0):V3(4.2,.1,-8.6);tween(.35,k=>{p.z=z0+Math.sin(k*Math.PI)*.35;});SP.forEach((m,i)=>{const dx=rr(-.4,.4),dy=rr(0,.5);tween(1.0,k=>{m.position.set(a.x+dx*k,a.y+dy*k,a.z-.2-k*(.4+i*.15));m.scale.setScalar(.4+k*1.6);m.material.opacity=.8*(1-k);if(k>=1)m.position.y=-5;});});await tween(.7,k=>{BL_.position.lerpVectors(a,b,k);BL_.position.y+=Math.sin(k*Math.PI)*1.3;});BL_.position.y=-5;if(ok){hit++;await tween(.35,k=>{TW.position.x=1.55+Math.sin(k*45)*.07*(1-k);});TW.rotation.z=-.025*hit;}},async fall(){vis(GA,true);await tween(1.3,k=>{TW.position.y=-4.6*k*k;TW.rotation.z=-.08-.35*k;TW.rotation.x=.18*k;});vis(TW,false);}};
 const o=scRet({g,fog:['#f0e8d2',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru',late=k==='tama'||k==='kou';vis(sN,n);vis(sD,!n);vis(T,k!=='isi');api.reset();if(late){vis(TW,false);vis(GA,true);}(g.userData.smoke||[]).forEach(p=>vis(p,k==='kou'));sun.intensity=n?.2:.85;sun.color.set(n?'#8a9aff':'#fff2d6');hemi.intensity=n?.42:.62;const f=n?'#1e2a44':'#f0e8d2';this.fog=[f,18,80];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){smokeTick(g,t);if(P.base.visible)K.forEach((r,i)=>gallop(r.userData.h,t*4+i*2,.3));}});o.api=api;return o;}
""")
rep("minami:scMinami,","minami:scMinami,jar:scJar,")
# 立ち絵
bef(" louis:svgP(",""" kouhi:svgP(`<path d="M34 130 C28 76 38 30 70 28 C102 30 112 76 106 130Z" fill="#f4efe2"/>`+kao('#f6d2b2',22,28)+humei('#4a8a7a','#f4efe2')+`<path d="M46 72 C44 44 56 38 70 38 C84 38 96 44 94 72 C92 54 82 49 70 49 C58 49 48 54 46 72Z" fill="#f4efe2"/><path d="M52 60 C56 51 62 48 70 48 C78 48 84 51 88 60 C80 54 60 54 52 60Z" fill="#a8743a"/>`+mayu(4,2,'#8a5a2a')+me2('#4a7a6a',76,1.1)+hana(80)+kuti(-1,94)),
 regno:svgP(kamiU('#4a3424','')+kao('#e2b088',24,30)+ita('#7a6a3a')+kamiS('#4a3424','bowl')+mayu(1,3,'#3a261a')+me2('#5a4a3a',75,1.05)+hana()+kuti(1)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',kouhi:'アランソン公妃',regno:'ルニョー',")
# 記録
yomi("公妃:こうひ 塔:とう 弾:たま 騎士見習い:きしみならい 堀:ほり 援軍:えんぐん 砲手:ほうしゅ")
rep("['位','涙',","['位','塔','弾','堀','涙',")
people(""" kouhi:{n:'アランソン公妃',y:'Jeanne d’Orléans',k:'アランソン公の若い妻',t:'名前はジャンヌ。イングランドに捕虜になっている、オルレアン公シャルルの娘。夫がまた戦いに行くのを、とても心配していた。',ch:9,col:BL},
 regno:{n:'ルニョー',y:'Guillaume Regnault',k:'フランスの騎士見習い',t:'サフォーク伯をとらえた人。伯は、騎士でない者に降参したくなかったので、その場でルニョーを騎士にしてから、降参したと伝えられる。',ch:9,col:BL}""")
chart(""" {h:560,nodes:{kouhi:[70,70],alenco2:[285,70],jeanne:[180,240],dauphin:[70,410],suffolk:[285,310],regno:[285,480]},rels:[
  {a:'kouhi',b:'alenco2',l:'夫婦',ev:'jarjo',t:'夫は、前の戦いで捕虜になり、大金をはらって帰ってきたばかりだった。'},
  {a:'kouhi',b:'jeanne',l:'約束',ev:'jarjo',t:'ジャンヌは「無事にお返しします」と約束した。'},
  {a:'jeanne',b:'alenco2',l:'命を救う',ev:'jarjo',t:'「そこをどいて」と言われて動いたすぐあと、その場所に大砲の弾が落ちたという。'},
  {a:'jeanne',b:'dauphin',l:'ランスへ行こう',ev:'roche',t:'ジャンヌは、会議ばかりしていないで、早くランスへ行くようにたのんだ。'},
  {a:'jeanne',b:'suffolk',l:'戦う',ev:'jarjo',t:'サフォーク伯は、オルレアンから引きあげたあと、ジャルジョーを守っていた。'},
  {a:'suffolk',b:'regno',l:'騎士にして降参',ev:'jarjo',t:'身分を大切にする時代の、少しふしぎな降参だった。'}]}""")
events(""" {id:'roche',ch:9,y:'1429年 5月11日ごろ',n:'ランスへ行こう',img:'hiro:roche',t:'ジャンヌは、ロシュの城で王太子に会い、すぐにランスへ行って王になる式をあげるようにすすめた。まず、ロワール川ぞいの町を取りもどすことに決まる。'},
 {id:'jarjo',ch:9,b:1,y:'1429年 6月11日〜12日',n:'ジャルジョーの戦い',img:'jar:hou',t:'アランソン公を大将とする軍が、大砲で城壁をこわし、町を取りもどした。ジャンヌがはじめて、せめる側の中心になった戦いである。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH9=[
 {bg:'hiro:roche',tag:['1429年 5月11日ごろ','ロシュの城'],ev:'roche',t:'オルレアンを救ったジャンヌは、休むまもなく、王太子シャルルのいる城へ向かった。'},
 {bg:'hiro:roche',sp:'jeanne',t:'気高い王太子さま。長い会議ばかり、つづけないでください。早くランスへ行って、王冠をいただきましょう。わたしには、1年と少ししか、時間がないんです。'},
 {bg:'hiro:roche',sp:'dauphin',right:1,t:'ランスは、敵の土地のずっとおくだ。それに、ロワール川の橋の町には、まだイングランド軍がいる。うしろから、おそわれたら……。'},
 {bg:'map:kawa9',tag:['1429年 6月','ロワール川'],t:'そこで、まず川ぞいの町から敵を追い出すことになった。ジャルジョー、マン、ボージャンシー。最初のねらいは、オルレアンのすぐ東、ジャルジョーである。'},
 {bg:'shino:stuma',tag:['1429年 6月','出発の日'],pp:['kouhi'],t:'軍をひきいる大将には、アランソン公がえらばれた。けれども、若い公妃は、不安でたまらない。'},
 {bg:'shino:stuma',sp:'kouhi',right:1,t:'夫は、やっと敵の国から帰ってきたばかりなのです。もう二度と、はなればなれになりたくありません……。'},
 {bg:'shino:stuma',sp:'jeanne',t:'心配しないでください。無事に、お返しします。いまと同じくらい、いいえ、いまよりもっと元気にして！'},
 {bg:'jar',tag:['1429年 6月11日','ジャルジョーの町'],t:'6月11日。町のまわりの家なみで、イングランド軍が打って出て、フランス軍を押し返した。ジャンヌが旗を持って先頭に立ち、ようやく城壁の下まで進む。'},
 {bg:'jar:yoru',tag:['1429年 6月11日 夜','ジャルジョーの町'],sp:'jeanne',t:'天の王と、シャルル王に、町をわたしなさい！ そうすれば、だれも傷つけません。帰ってください！'},
 {bg:'jar:yoru',sp:'suffolk',right:1,t:'ことわる。パリから、ファストルフの援軍が向かっている。それまで持ちこたえれば、こちらの勝ちだ。'},
 {bg:'jar:hou',tag:['1429年 6月12日 朝','ジャルジョーの町'],t:'つぎの朝。フランス軍は、オルレアンから川を使って運んできた、大きな大砲をならべた。オルレアンの町の人が、お金を出し合ってくれたものである。'},
 {work:'taihou'},
 {bg:'jar:tama',tag:['1429年 6月12日 朝','ジャルジョーの町'],sp:'alenco2',right:1,t:'もう、せめこむのか？ 壁は、まだ一か所くずれただけだ。少し早すぎないか？'},
 {bg:'jar:tama',sp:'jeanne',t:'神さまがよいと思ったときが、そのときです。ねえ、優しい公爵さま。……もしかして、こわいんですか？ 奥さまに、無事に返すと約束したでしょう。'},
 {bg:'jar:tama',sp:'jeanne',t:'あっ、そこをどいてください！ 町の大砲が、ねらっています！'},
 {bg:'jar:tama',t:'アランソン公が動いたすぐあと、まさにその場所に弾が飛んできて、べつの騎士が命を落とした。アランソン公は、のちに、このときのことをふるえる思いで語っている。'}
];
const CUT9=[
 {bg:'jar:isi',tag:['1429年 6月12日','城壁の下'],t:'ジャンヌは旗を持ったまま、はしごをのぼった。そのとき、上から投げ落とされた石が、かぶとに当たる。ジャンヌは、地面にたたきつけられた。'},
 {bg:'jar:isi',sp:'aulon',t:'ジャンヌ！ しっかりしろ！'},
 {bg:'jar:isi',sp:'jeanne',right:1,t:'……だいじょうぶ、立てます！ みんな、進んで！ 進んで！ 敵は、もう、わたしたちのものです！'},
 {bg:'jar:isi',t:'石は、かぶとに当たって、くだけていた。はね起きたジャンヌを見て、兵士たちは、わあっと声を上げ、壁へおしよせた。'}
];
const POST9=[
 {bg:'jar:kou',tag:['1429年 6月12日','ジャルジョーの町'],pp:['regno'],t:'町は落ちた。橋の方へ追いつめられたサフォーク伯に、ひとりのフランス人が、剣をつきつける。'},
 {bg:'jar:kou',sp:'suffolk',t:'おまえは、貴族か？ ……では、騎士か？'},
 {bg:'jar:kou',sp:'regno',right:1,t:'貴族の生まれですが、騎士には、まだなっていません。'},
 {bg:'jar:kou',ev:'jarjo',t:'サフォーク伯は、その場でルニョーを騎士にした。それから、自分の剣を、新しい騎士にさし出した。身分の高い者は、身分の低い者に降参するのを、はじと考えていたのである。'},
 {bg:'jar:kou',bgm:'senate',t:'だが、身分のない兵士たちには、そんな作法はなかった。とらえられたイングランド兵の多くが、オルレアンへ送られるとちゅうで、殺されてしまったという。'},
 {bg:'jar:tama',tag:['1429年 6月12日','ジャルジョーの町'],sp:'alenco2',right:1,t:'きみの言ったとおりだった。あそこに立っていたら、いまごろ、わたしは……。'},
 {bg:'jar:tama',sp:'jeanne',t:'だから言ったでしょう。約束は、守ります！ さあ、つぎは橋の町マン。それから、ボージャンシーです！'},
 {bg:'map:kawa9',tag:['1429年 6月','ロワール川'],t:'川ぞいの町が、つぎつぎにフランスへもどっていく。しかし、北からは、ファストルフの援軍が近づいていた。そして、オルレアンでひと足先に去ったタルボットも、その軍にくわわろうとしていた。'}
];
""")
bef("/* 上から見た野の図 */","""const TO2D=i=>`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#a8cfe6"/><rect y="56" width="100" height="14" fill="#8aa858"/><path d="M0 34 H100 V56 H0Z" fill="#b8b0a0"/><path d="M0 34 v-5 h8 v5 h8 v-5 h8 v5 h10 M66 34 v-5 h8 v5 h8 v-5 h8 v5 h10 v-5" fill="#b8b0a0"/><path d="M36 56 V20 H64 V56Z" fill="#cfc6b2"/><path d="M33 21 L50 4 L67 21Z" fill="#6a5a5a"/>${i}</svg>`;
const MATO=(x,y)=>`<circle cx="${x}" cy="${y}" r="8" fill="none" stroke="#c8281e" stroke-width="2.6"/><path d="M${x-12} ${y}h24M${x} ${y-12}v24" stroke="#c8281e" stroke-width="2"/>`;
WORKS.taihou=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">大砲の用意　${n}/2</div>`,A=SC.jar&&SC.jar.api;if(A)A.reset();
 await wkAsk(D(1),'大砲で、どこをねらう？','石の弾をこめるのに、1発ごとに長い時間がかかる。むだうちは、できない。兵士が入れるすきまを、早く開けたい。',[
  {k:'yane',n:'塔の、とがった屋根',svg:TO2D(MATO(50,14))},
  {k:'koe',n:'壁をこえて、町の中の家',svg:TO2D('<path d="M4 50 Q50 -26 96 26" stroke="#c8281e" stroke-width="2.4" stroke-dasharray="4 3" fill="none"/>')},
  {k:'ok',n:'塔の、下のほう',svg:TO2D(MATO(50,46))}],
  {yane:'屋根に穴があくだけ。塔はそのまま立っているので、中へは入れない。',koe:'こわれるのは、町の人の家だ。この町の人は、フランス人。助けに来た相手を、傷つけてしまう。'});
 await wkOk(D(1),'根もとだ！','下がくずれれば、上の重さで、塔はひとりでにたおれる。大砲の扱いにかけては、ジャンヌは、ベテランの大将のようだったといわれる。');
 let ok=0,n=0;while(ok<3){const h=await wkGauge(D(2),ok===0&&!n?'火をつけるのが早くても、おそくても、弾はそれてしまう。右の緑の所で「放て！」':`命中 ${ok}/3　つぎの弾を、よくねらって……`,2.3+ok*.35,'放て！',['ドオン！','それた…']);n++;if(A)await A.fire(h);await wait(h?250:500);if(h)ok++;}
 if(A)await A.fall();await wkOk(D(2),'塔がくずれた！','大きな塔が、土けむりを上げてたおれた。城壁に、道が開いた。');W.classList.remove('on');};
""")
# 戦い
bef("function spawnU(o,alt=[])","""/* ---------- 第9章 ジャルジョー：大砲で壁をくずす ---------- */
const MAPJA=['QPzzzzPQ','QPPPPPPQ','QPPPPPPQ','QYYQQYYQ','PooooooP','PPPPPPPP','FPPPPPPP','PPPPPPPF','PPPPPPPP','FPPPPPPP'];
function mkUnitsJA(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),C=(id,x,y)=>R({id,hou:1,noatk:1,name:'フランスの大砲',sk:'fy',x,y,mhp:22,atk:0,def:3,mov:1});
 const a=[R({id:'hero',ld:1,noatk:1,name:'ジャンヌ',sk:'jdr',cav:1,col:'white',deco:1,ban:'jd',x:3,y:8,mhp:28,atk:0,def:5,mov:5}),R({id:'al',name:'アランソン公',sk:'alk',cav:1,col:'chest',deco:1,ban:'fr',x:4,y:8,mhp:30,atk:9,def:5,mov:5}),R({id:'lh',name:'ラ・イール',sk:'lak',cav:1,col:'black',deco:1,x:3,y:7,mhp:32,atk:10,def:5,mov:5}),
  R({id:'k1',name:'フランスの騎士',sk:'fsh',ban:'fr',x:1,y:7,mhp:27,atk:9,def:5,mov:4}),R({id:'k2',name:'フランスの騎士',sk:'fs3',x:6,y:7,mhp:27,atk:9,def:5,mov:4}),R({id:'m1',name:'オルレアンの町の兵',sk:'mil',ban:'or',x:4,y:7,mhp:26,atk:8,def:5,mov:4}),R({id:'g1',name:'弓兵',sk:'fy',x:5,y:9,mhp:20,atk:6,def:3,mov:4,pila:8,sling:true}),C('c1',2,8),C('c2',5,8),
  enH('e1',2,5,{mhp:16}),enH('e2',5,5,{mhp:16}),enH('e3',4,5,{mhp:15}),enY('y1',1,2,{mhp:13,bow:3}),enY('y2',5,2,{mhp:13,bow:3}),enY('y3',3,2,{mhp:13,bow:3}),
  enH('b1',2,1,{mhp:18,mode:'hold'}),enH('b2',6,1,{mhp:18,mode:'hold'}),enH('b3',3,0,{mhp:18,mode:'hold'}),bu({side:'e',ban:'en',id:'su',name:'サフォーク伯',sk:'eca',big:1,ld:1,x:4,y:0,mhp:28,atk:9,def:5,mov:3,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnJA(){
 const t=F.turn;S.busy=true;
 if(!F.br&&!U.some(u=>u.hou&&u.side==='r'&&!u.gone)){await lose('大砲を、2門とも失った');return;}
 if(!F.isi&&F.br&&(t>=F.brT+2||U.some(u=>u.side==='r'&&!u.gone&&u.y<=3))){F.isi=t;await cutIn(CUT9);healR(5);}
 if(F.br&&!F.brT)F.brT=t;
 if(t===6&&!F.br)await talk([{sp:'alenco2',right:1,t:'壁がくずれなければ、中へは入れない。大砲を守り、同じ所をねらわせろ！'}]);
 if(t===9){await talk([{sp:'suffolk',right:1,t:'あきらめるな！ 門から打って出て、あの大砲をこわせ！'}]);spawnU(enH('f1',0,4,{mhp:16}),[[0,5],[1,4],[1,5]]);spawnU(enH('f2',7,4,{mhp:16}),[[7,5],[6,4],[6,5]]);}
 if(t===15)await talk([{t:'北から、土けむりが近づいてくる。ファストルフの援軍だ。のこりは、あと2ターン！'}]);
 if(t===17){await lose(BD.bLose);return;}
 S.busy=false;render();
}
function decorJA(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='Y'){const q=place(jouheki(1,1.15),p.x,0,p.z+.15);np(q);g.add(q);STK[key(x,y)]=q;}if(c==='o'){const m=mesh(box(.97,.02,.7),M('#5a4c34'),p.x,.01,p.z,false);np(m);g.add(m);}
  if(c==='Q'&&y<3)ad(jouheki(1,1.1),p.x+(x?.25:-.25),0,p.z,Math.PI/2*(x?1:-1));}
 ad(joumon(1.7),0,0,-H/2+3.55,0,.95);for(const x of [-3.5,3.5])ad(maruto(1.8,.45,'#5a5f74'),x,0,-H/2+3.55);for(const x of [-3.5,3.5])ad(maruto(1.7,.4,'#5a5f74'),x+(x>0?.25:-.25),0,-H/2-.2);ad(hata('en'),-3.4,1.6,-H/2+3.8,0,1.0);
 for(let i=0;i<13;i++)ad(mati(i%4),-3.4+i*.58,0,-H/2-.85-(i%3)*.75,0,1.0);ad(kyokai(1),.6,0,-H/2-3.4,0,1.5);const w=water(60,8,'#3f7ea8');w.position.set(0,.0,-H/2-8);np(w);g.add(w);for(const [v,x,z,r] of [[0,-3.55,.9+.6,.4],[2,3.6,2.5,-.5]])ad(ie(v),x+(x<0?-1.1:1.1),0,z,r,1.0);
 for(let i=0;i<40;i++){const s=i%2?1:-1;ad(zoki(rr(1.2,1.9)),s*rr(W/2+1.2,W/2+8),0,rr(-H/2+2.5,H/2+3));}
}
""")
bef("const DUEL1=[","""const B9=[
 {t:'フランス軍は、町の壁の前に、2門の大砲をすえた。それをこわそうと、イングランド軍が、堀をこえて出てくる！'},
 {sp:'alenco2',right:1,t:'まず、大砲を守れ！ 壁がくずれたら、そこから町へなだれこむぞ！'}
];
const CAPT9=[
 {t:'フランス軍が、町の広場へなだれこんだ。イングランド兵は、橋の方へにげていく。'},
 {sp:'alenco2',right:1,t:'ジャルジョーは、取りもどした！'}
];
const RAL9=[{sp:'jeanne',t:'神さまは、わたしたちの側にいます。さあ、いっしょに！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 jarjo:{id:'jarjo',pside:'フランス軍',name:'ジャルジョーの戦い',era:'1429年6月',par:11,map:MAPJA,pre:B9,units:mkUnitsJA,decor:decorJA,onTurn:turnJA,capt:'z',captN:2,captPop:'広場に着いた',captT:CAPT9,stakes:true,hou:true,stakeN:'壁をうつ',gcol:'#8aa65a',minR:.35,
  bLose:'敵の援軍が着いてしまった',bHist:'<b>この時代</b>城壁の町をせめるときは、いつも時間との勝負だった。中の兵が持ちこたえるうちに援軍が来ると、せめる側が、はさみうちになってしまう。',lh:{'大砲を、2門とも失った':'<b>この時代</b>大砲は、とても高く、数も少なかった。運ぶにも、たくさんの馬や舟がいる。だから、守る側は、まっ先に大砲をこわそうとした。'},eauraT:'大将のはげまし',rally:true,rallyLabel:'旗をかかげる',rallyTalk:RAL9,
  tn:{P:'平地',F:'林',Q:'高い壁・門',Y:'城壁',o:'空堀',z:'町の広場',e:'くずれた壁'},top:{Q:['#a89a7c','#a49678'],Y:['#a89a7c','#a49678'],o:['#75603e','#705b3a'],z:['#e2cf96','#ddc98f'],e:['#a39a88','#9c9380']},
  tx:{Q:'通れない。大砲でも、こわせない',Y:'通れない。大砲を2発当てると、くずれる',o:'進みにくい・守-1',z:'味方の2部隊が入ると勝ち',e:'通れる。進みにくい・守-1'},
  note:'大砲は、同じ列の上のほう（6マス先まで）にある城壁を「壁をうつ」ことができる。同じ所に2発当てると、壁がくずれて、中へ入れるようになる。大砲は1ターンに1マスしか動けず、戦えない。敵から守ろう。町の中の「町の広場」（黄色いマス）に2部隊が入れば勝ち。17ターンめに、敵の援軍が着く。',
  goal:['城壁をくずし、「町の広場」（黄色いマス）に2部隊を入れる（敵をすべて退けても勝ち）','ジャンヌ（金の輪）が退く／壁をくずす前に大砲を2門とも失う／17ターンめに敵の援軍が着く'],
  fail:{unrest:{lines:[{bg:'jar:tama',tag:['','ジャルジョーの前'],sp:'alenco2',right:1,t:'町は取った。だが、傷ついた者が多すぎる。これでは、つぎの町へ進めない……。'}],msg:'町は取ったものの、のこった兵はわずかだった。これでは、ファストルフの援軍と戦えない。',hist:'じっさいの戦いで、フランス軍の損害は少なかったといわれる。'},senate:{lines:[{bg:'jar:tama',tag:['','ジャルジョーの前'],sp:'alenco2',right:1,t:'時間がかかりすぎた。ファストルフの軍が、うしろにせまっている！'}],msg:'城壁の前で手間どるあいだに、敵の援軍が着いてしまった。',hist:'じっさいには、ジャルジョーは2日で落ち、ファストルフの援軍は、まにあわなかった。'}}},
""")
rep("const LOSETIP={","const LOSETIP={jarjo:'はじめの3部隊は、大砲をねらって出てくる。騎士たちを大砲の前にならべて、2部隊でかこもう。大砲は動かさずに、2門とも、毎ターン同じ壁をうちつづけると早い。',")
chapter("next:'つぎの章：ジャルジョー","""{short:'第9章',sub:'第9章',name:'ジャルジョー',year:'1429年 5月〜6月',pre:CH9,battle:'jarjo',post:POST9,
  did:'ジャンヌとアランソン公は、大砲で城壁をくずし、ロワール川ぞいの町ジャルジョーを取りもどした。ジャンヌは、石に打たれてもはね起きた。',
  learn:'高くて厚い城壁は、何百年も町を守ってきた。ところが、火薬で石をとばす大砲が、それをくずしはじめる。騎士と城の時代は、少しずつ終わりに近づいていた。',
  next:'つぎの章：パテー（準備中）'}""")
save()
