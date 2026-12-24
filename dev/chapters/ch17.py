exec(open('chapters/lib.py').read())
rep("const KN={","const KN={bur:{c:'#4a6a4a',c2:'#c8b06a',hl:'bare',hr:'#8a8074',hs:'bowl',w:'bare',ns:1},buk:{c:'#4a6a4a',c2:'#c8b06a',hl:'bac',w:'sword'},ta2:{c:'#b8281e',c2:'#f0c84a',hl:'bare',hr:'#ece8e0',hs:'bowl',be:1,w:'bare'},tr2:{c:'#8a2a3a',st:'#8a2a3a',dk:'#6a1e2c',hl:'bare',hr:'#ece8e0',hs:'bowl',be:1,w:'sword'},du2:{c:'#2f6ad0',fl:'#f0c84a',hl:'bare',hr:'#8a8078',hs:'bowl',be:1,w:'bare'},cha:{c:'#c8a23a',c2:'#8a2a2a',hl:'bac',w:'sword'},bre:{c:'#f2f0ea',c2:'#2a2a2e',hl:'bac',w:'lance'},")
yomi("和約:わやく 総督:そうとく 砲弾:ほうだん 射撃:しゃげき 堀:ほり 計算:けいさん 陣地:じんち 老将軍:ろうしょうぐん")
# 大砲の陣：列の上の敵を、いっぺんにうつ
rep("const houT=u=>{","const canT=u=>F.turn-(u.rel===undefined?-9:u.rel)<2?[]:U.filter(e=>e.side!==u.side&&!e.gone&&e.x===u.x&&e.y<u.y&&u.y-e.y<=5);\nconst houT=u=>{if(BD.can)return canT(u);")
rep("async function houAct(u){","""async function canAct(u){const T=canT(u).sort((a,b)=>b.y-a.y);u.rel=F.turn;u.obj.rotation.y=defFace(u);const a=u.obj.position.clone(),top=Math.max(0,u.y-5),b=wp(u.x,top),m=new THREE.Mesh(sph(.13,8,6),M('#5a564e'));m.position.copy(a);BT.fx.add(m);const PF=[];for(let i=0;i<4;i++){const q=new THREE.Mesh(sph(.2,6,5),new THREE.MeshLambertMaterial({color:'#e8e4dc',transparent:true,opacity:.8,depthWrite:false}));q.position.set(a.x+rr(-.15,.15),.45,a.z-.6);BT.fx.add(q);PF.push(q);}
 pop(u,'ドオン！','s');const z0=a.z;tween(.25,q=>{u.obj.position.z=z0+Math.sin(q*Math.PI)*.2;});tween(.9,q=>{PF.forEach((p,i)=>{p.scale.setScalar(.6+q*(1.4+i*.2));p.position.y=.45+q*.5;p.material.opacity=.8*(1-q);});});
 await tween(.45,q=>{m.position.lerpVectors(a,b,q);m.position.y=.35;});BT.fx.remove(m);for(const e of T){await hit(e,9);await wait(120);if(e.hp<=0)await rout(e);}PF.forEach(p=>BT.fx.remove(p));}
async function houAct(u){if(BD.can){await canAct(u);return;}""")
rep("if(u.hou&&u.side==='r')tags.push('正面（上）の壁をうてる・2発でくずれる');","if(u.hou&&u.side==='r'){if(BD&&BD.can)tags.push(F.turn-(u.rel===undefined?-9:u.rel)<2?'弾ごめ中（つぎのターンにうてる）':'正面（上）5マス先まで、いっぺんにうてる');else tags.push('正面（上）の壁をうてる・2発でくずれる');}")
# 地図
bef(" const labels=[",""" R.arasu17=grp(flagM(2.77,50.29,'bu',2.0),flagM(2.35,48.8,'en',1.9),flagM(1.1,49.35,'en',1.9),flagM(1.9,47.7,'fr',2.0));R.arasu17.add(hring(2.77,50.29,'#ffd25a',.55));
 R.kasu17=grp(route([[-.57,44.84],[-.24,44.92],[-.04,44.86]],red,.05),flagM(-.62,44.72,'en',2.0),flagM(.35,45.1,'fr',1.9));R.kasu17.add(hring(-.04,44.85,'#ff5a3c',.5),hring(-.57,44.84,'#ffffff',.4));
 R.owari17=grp(flagM(1.85,50.85,'en',2.2),flagM(2.35,48.8,'fr',2.4),flagM(1.1,49.4,'fr',2.0),flagM(-.57,44.8,'fr',2.4));R.owari17.add(hring(1.85,50.95,'#ff5a3c',.8));
""")
bef("L('ドンレミ',5.95,48.46","L('アラス',2.77,50.62,'big',.2,'arasu17'),L('パリ',2.7,48.62,'hl',.2,'arasu17'),L('ルーアン',.85,49.68,'hl',.2,'arasu17'),L('シャルル7世',2.0,47.35,'hl',.2,'arasu17'),L('ボルドー',-.5,44.62,'big',.2,'kasu17'),L('カスティヨン',.12,44.68,'big',.2,'kasu17'),L('ドルドーニュ川',.75,44.95,'',.2,'kasu17'),L('カレー',2.9,51.0,'big',.3,'owari17'),L('パリ',2.6,48.35,'hl',.3,'owari17'),L('ルーアン',.6,49.8,'hl',.3,'owari17'),L('ボルドー',-.3,44.2,'hl',.3,'owari17'),L('イングランド',-1.0,52.2,'big',.4,'owari17'),")
rep("rouen15:cm(","arasu17:cm(1.95,48.6,16,8.4),kasu17:cm(-.12,44.55,9.6,5.3),owari17:cm(1.0,47.2,34,17),rouen15:cm(")
rep("rouen15:'f22',","rouen15:'f22',arasu17:'f22',kasu17:'two',owari17:'owa',")
rep("poly(POLY.gas,'#ffa49a');if(kind==='cal')","poly(POLY.gas,kind==='owa'?'#a4c0ff':'#ffa49a');if(kind==='cal'||kind==='owa')")
rep("f22:overlayTex('f22')}","f22:overlayTex('f22'),owa:overlayTex('owa')}")
# 前の場面に足す
rep("'konpi','kizo']);","'konpi','kizo','arasu']);put(P.arasu,'phb',-.42,.7,HL-.5,1.48);put(P.arasu,'ris',.45,.7,HR+.45,1.5);put(P.arasu,'arc',1.2,-.25,HR+.5,1.5);put(P.arasu,'bi',.1,-1.3,Math.PI,1.46);put(P.arasu,'bsh',-1.35,-.5,HL-.5,1.42);put(P.arasu,'n2',.95,-1.8,Math.PI+.2,1.42);")
rep("kizo:[0,.95,-.5,.3,.9,5.6],","kizo:[0,.95,-.5,.3,.9,5.6],arasu:[0,.95,-.5,-.25,.9,5.6],")
rep("const P=PH(g,['base','kon','noel']);","const P=PH(g,['base','kon','noel','iri']);{for(const [k,c,x,z] of [['ric','black',-.35,.35],['du2','bay',.85,-.55],['fk2','grey',-1.2,-1.2]]){const r=rider(k,c,{deco:1});place(r,x,0,z,Math.PI-.15,1.42);P.iri.add(r);}[['w1',-1.45,.3],['h4',1.7,.4],['w2',-1.75,-1.9],['h3',1.75,-1.6],['g2',1.4,-2.7],['w3',-.6,-3.2],['h1',.4,-3.4],['bo',-1.2,-2.7]].forEach(([k,x,z])=>put(P.iri,k,x,z,x<0?HL-.35:HR+.35,k==='bo'?1.18:1.4));P.iri.add(place(hata('fr'),-2.1,0,-2.0,0,1.9),place(hata('fr'),1.6,0,-3.6,0,1.9));}")
rep("noel:[0,1.15,-1.2,-.3,1.05,6.2]}","noel:[0,1.15,-1.2,-.3,1.05,6.2],iri:[0,1.15,-1.2,.3,1.05,6.2]}")
rep("const P=PH(g,['base','syo','hiro','yu']);","const P=PH(g,['base','syo','hiro','yu','dun','tal']);put(P.dun,'du2',-.1,.3,.25,1.5);{const h=horse('black',1);place(h,.9,0,-1.0,2.4,1.45);P.dun.add(h);}for(const [k,x,z] of [['fsh',-1.5,-2.6],['w3',1.6,-3.6],['h4',-.9,-4.2]])put(P.dun,k,x,z,Math.PI+.2,1.4);put(P.tal,'ta2',.45,.75,HR+.45,1.5);put(P.tal,'du2',-.45,.75,HL-.45,1.5);put(P.tal,'fsh',1.45,-.8,HR+.4,1.42);put(P.tal,'fs3',-1.4,-.8,HL-.4,1.42);")
rep("yu:[0,.95,-2.0,.25,1.05,5.0]};","yu:[0,.95,-2.0,.25,1.05,5.0],dun:[0,1.1,-1.6,-.3,1.05,5.9],tal:[0,1.0,-.8,.3,1.0,5.6]};")
rep("const h=k==='hiro',y=k==='yu';","const h=k==='hiro'||k==='dun'||k==='tal',y=k==='yu';")
rep("const P=PH(g,['base','sisai','yado','burj','tega']);","const P=PH(g,['base','sisai','yado','burj','tega','haha']);put(P.haha,'ro2',-.35,.75,HL-.55,1.36);put(P.haha,'pir',.5,.65,HR+.5,1.48);it(P.haha,-1.25,-.9,.6);")
rep("burj:[0,.85,-.3,.3,.8,5.3],","burj:[0,.85,-.3,.3,.8,5.3],haha:[0,.85,-.3,-.3,.8,5.3],")
rep("const ON={","const ON={ro2:{c:'#3a3a42',ap:0,zu:'#e8e4da',hr:'#c8c4bc'},")
# 場面
bef("function scVoid()","""/* カスティヨン。base=大砲の陣 hou=大砲を作る asa=白い馬のタルボット suna=砂けむり yu=戦いのあと */
function scKasu(){seed=1021;const g=new THREE.Group();const sD=sky('#5a9ee2','#f8ecc8','#98a860'),sE=sky('#46507e','#ee9c60','#6a6048');g.add(sD,sE);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#b0b45c');okaRow(g,7,-58,-46,-38,38,'#98a868');for(let i=0;i<26;i++)g.add(place(zoki(rr(1.5,2.4)),(i%2?1:-1)*rr(5,16),0,rr(-24,-4)));kusa(g,50);{const w=water(110,3,'#5a94b4');w.position.set(0,.02,-27);g.add(w);}
 /* 陣：ぎざぎざの堀と土手と丸太 */const J=new THREE.Group();g.add(J);const Z=[[-5.2,-4.6],[-3.4,-3.4],[-1.7,-4.8],[0,-3.5],[1.7,-4.8],[3.4,-3.4],[5.2,-4.6]];for(let i=0;i<6;i++){const [x0,z0]=Z[i],[x1,z1]=Z[i+1],l=Math.hypot(x1-x0,z1-z0),r=-Math.atan2(z1-z0,x1-x0);const q=new THREE.Group();bx(q,l,.42,.5,'#8a7446',0,.21,0);bx(q,l,.02,.9,'#5a4a2e',0,.012,-.75);for(let k=0;k<9;k++)cy(q,.06,.07,.85,k%2?'#7a5430':'#6a4826',-l/2+.1+k*(l-.2)/8,.62,-.2,-.12,0,0,6);place(q,(x0+x1)/2,0,(z0+z1)/2,r);J.add(q);}
 const G=[];for(const [x,z,r] of [[-2.5,-2.9,.25],[-.85,-2.9,-.25],[.95,-2.9,.25],[2.55,-2.9,-.25]]){const c=taihou();place(c,x,0,z,r,1.35);J.add(c);G.push(c);}for(const [x,z] of [[-1.7,-1.9],[1.75,-1.9]])for(let i=0;i<4;i++)J.add(mesh(sph(.11,7,5),M('#6a665e'),x+(i%2)*.2-.1,.11+(i>2?.17:0),z+(i>1?.18:0)));for(const x of [-3.2,3.3])J.add(place(tento('#f0e8d4','#23458f'),x,0,-1.0,0,1.5));
 const P=PH(g,['base','hou','asa','suna','yu']);
 put(P.base,'bur',-.4,.7,.35,1.48);put(P.base,'cha',.6,.55,-.3,1.5);put(P.base,'fy',-1.6,-1.6,.1,1.42);put(P.base,'mil',-.1,-1.9,.1,1.42);put(P.base,'mi2',1.5,-1.6,-.1,1.42);
 {const c=taihou();place(c,.55,0,-.9,.6,1.7);P.hou.add(c);const c2=taihou();place(c2,-1.4,0,-2.2,.3,1.4);P.hou.add(c2);put(P.hou,'bur',-.45,.6,HL-.5,1.48);put(P.hou,'c7',.75,.7,HR+.5,1.46);put(P.hou,'kaj',1.5,-.6,HR+.4,1.44);put(P.hou,'fy',-.35,-1.9,Math.PI,1.42);for(let i=0;i<5;i++)P.hou.add(mesh(sph(.12,7,5),M('#6a665e'),-1.0+(i%3)*.24,.12+(i>2?.2:0),-.6+(i>2?.05:0)));}
 const T=rider('tr2','white',{deco:1});place(T,-.15,0,.35,Math.PI-.3,1.44);P.asa.add(T);for(const [k,x,z] of [['esh',-1.2,-.8],['ea',.9,-.6],['esh',.35,-1.7],['ec',-.7,-2.0],['eb',1.4,-2.0],['esh',-1.7,-2.7]])put(P.asa,k,x,z,Math.PI-.1,1.42);P.asa.add(place(hata('sg'),-1.5,0,-1.7,0,1.9),place(hata('en'),1.0,0,-2.9,0,2.0));
 const T2=rider('tr2','white',{deco:1});place(T2,-.4,0,.35,.15,1.44);P.suna.add(T2);put(P.suna,'ea',.75,.25,HR+.7,1.44);put(P.suna,'esh',1.4,-.9,.1,1.42);put(P.suna,'esh',-1.4,-1.0,.1,1.42);const DU=[];for(let i=0;i<14;i++){const m=mesh(sph(1,7,6),new THREE.MeshLambertMaterial({color:i%2?'#e0cc98':'#d4bc84',transparent:true,opacity:.62,depthWrite:false}),-4.5+i*.72,.8+rnd()*.8,-17+rr(-1,1),false);m.scale.set(1.3,1.0+rnd()*.5,.8);P.suna.add(m);DU.push(m);}
 {const h=place(hata('sg'),.6,.06,-1.6,.4,1.6);h.rotation.z=1.42;P.yu.add(h);const j=put(P.yu,'n3',-.2,.3,.2,1.42,-.17);j.rotation.order='YXZ';j.rotation.x=-.26;put(P.yu,'bur',1.0,-.5,-.1,1.48);put(P.yu,'fsh',1.6,-1.4,-.1,1.42);const q=horse('grey',1);place(q,-1.4,0,-2.0,2.2,1.4);P.yu.add(q);}
 const cams={base:[0,1.25,-2.0,-.3,1.15,6.3],hou:[0,1.0,-.9,.3,1.05,5.8],asa:[0,1.1,-1.0,-.3,1.1,6.0],suna:[0,1.25,-2.4,.3,1.05,6.2],yu:[0,1.0,-1.4,-.3,1.05,5.9]};
 return scRet({g,fog:['#f2ecc8',18,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const e=k==='yu';vis(sE,e);vis(sD,!e);vis(J,k==='base');sun.intensity=e?.55:.9;sun.color.set(e?'#ffa870':'#fff0cc');hemi.intensity=e?.5:.62;const f=e?'#d6a07c':'#f2ecc8';this.fog=[f,18,85];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){if(P.asa.visible)gallop(T.userData.h,t*3,.2);if(P.suna.visible)DU.forEach((m,i)=>{m.position.y=1.0+Math.sin(t*.8+i*1.7)*.25;});}});}
""")
rep("goge:scGoge,","goge:scGoge,kasu:scKasu,")
# 立ち絵
bef(" louis:svgP(",""" bureau:svgP(kao('#e2b48e',25,31)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#4a6a4a"/><path d="M46 114 L70 140 L94 114 L89 104 Q70 122 51 104Z" fill="#f4efe2"/><path d="M40 60 C38 32 54 26 70 26 C88 26 102 32 100 60 C94 48 84 45 70 45 C56 45 46 48 40 60Z" fill="#2f4634"/>`+mayu(1,3,'#8a8074')+me2('#4a5a3a',76,1)+hana()+siwa+kuti(1)),
 talbot2:svgP(kao('#dcac86',25,31)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#8a2a3a"/><path d="M44 114 L70 142 L96 114 L90 104 Q70 122 50 104Z" fill="#f0c84a"/>`+kamiS('#ece8e0','bowl')+mayu(0,3.4,'#d8d4cc')+me(76,.85)+hana()+siwa+kuti(0)+hige('#ece8e0',3)),
 dunois2:svgP(kao('#e4b48c',25,31)+ita('#2f6ad0','#f0c84a')+kamiS('#8a8078','bowl')+mayu(1,3,'#6a6058')+me2('#4a5a6a',76,.95)+hana()+siwa+kuti(1)+hige('#8a8078',2)),
 romee2:svgP(`<path d="M32 130 C26 76 36 32 70 30 C104 32 114 76 108 130Z" fill="#e8e4da"/>`+kao('#e8bc98',23,29)+humei('#3a3a42','#e8e4da')+`<path d="M44 74 C42 44 56 38 70 38 C84 38 98 44 96 74 C92 56 82 50 70 50 C58 50 48 56 44 74Z" fill="#e8e4da"/>`+mayu(3,2.2,'#a8a298')+me2('#4a6a8a',76,.95)+hana(79)+siwa+kuti(1,95)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',bureau:'ビューロー',talbot2:'老いたタルボット',dunois2:'デュノワ',romee2:'母イザベル',")
# 記録
people(""" bureau:{n:'ビューロー',y:'Jean Bureau',k:'フランス軍の大砲の指揮官',t:'騎士の生まれではなく、役所で働いていた人。弟のガスパールとともに大砲を改良し、ノルマンディーとボルドーの町を、つぎつぎに取りもどした。',ch:17,col:BL},
 talbot2:{n:'老いたタルボット',y:'John Talbot',k:'イングランドの老将軍',t:'オルレアンやパテーで戦った、あのタルボット。フランス人からもおそれられ、うやまわれた。70歳近くで、ふたたび海をわたった。',ch:17,col:RD},
 dunois2:{n:'デュノワ（1449年）',y:'Dunois',k:'ノルマンディーを取りもどした大将',t:'ジャンヌとともに戦った若者は、フランス軍の柱になった。のちに、裁判のやり直しで、ジャンヌの思い出を語る。',ch:17,col:BL}""")
chart(""" {h:700,nodes:{philippe2:[70,70],charles7:[285,70],bureau:[285,240],dunois2:[70,240],talbot2:[180,410],bedford:[180,580]},rels:[
  {a:'philippe2',b:'charles7',l:'仲直り',ev:'arasu',t:'父の事件から16年。王は、わびることを約束し、公は、シャルルを王とみとめた。'},
  {a:'charles7',b:'bureau',l:'大砲をまかせる',ev:'kasu',t:'王は、身分よりも、うでのよさで人をえらぶようになっていた。'},
  {a:'dunois2',b:'talbot2',l:'20年ぶりの相手',ev:'rouen17',t:'オルレアンで向かい合った2人。ルーアンが開いたとき、タルボットは人質として、フランス側にのこった。'},
  {a:'bureau',b:'talbot2',l:'戦う',ev:'kasu',t:'大砲の陣と、白い馬の老将軍。百年戦争の、さいごの戦いになった。'},
  {a:'talbot2',b:'bedford',l:'ともに戦った',ev:'arasu',t:'ベッドフォード公は、アラスの和約の1週間前になくなった。イングランドは、大きな柱を失った。'}]}""")
events(""" {id:'arasu',ch:17,b:1,y:'1435年 9月21日',n:'アラスの和約',img:'hiro:arasu',t:'シャルル7世とブルゴーニュ公が仲直りした。イングランドは、いちばん大切な味方を失った。'},
 {id:'pari17',ch:17,y:'1436年 4月13日',n:'パリがもどる',img:'seido:iri',t:'町の人が、城壁の上からはしごを下ろして、フランス軍をむかえ入れた。ジャンヌが「7年たたないうちに」と言ってから、5年後のことだった。'},
 {id:'rouen17',ch:17,y:'1449年 秋',n:'ルーアンがもどる',img:'goge:dun',t:'ジャンヌがなくなった町ルーアンが、フランス王の手にもどった。軍をひきいていたのは、デュノワだった。'},
 {id:'kasu',ch:17,b:1,y:'1453年 7月17日',n:'カスティヨンの戦い',img:'kasu',t:'大砲を並べたフランス軍の陣に、タルボットの軍が突撃し、やぶれた。3か月後にボルドーが降参し、百年戦争は終わった。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH17=[
 {bg:'map:arasu17',tag:['1435年 夏','北フランス'],t:'ジャンヌの死から4年。戦争は、まだつづいていた。ヘンリー6世は、パリで「フランス王」の冠をいただいた。だが、イングランドも、ブルゴーニュも、長い戦いにつかれきっていた。'},
 {bg:'hiro:arasu',tag:['1435年 9月21日','アラスの町'],ev:'arasu',sp:'philippe2',t:'父が、あの橋の上で殺されてから、16年になる。……にくしみだけでは、国はおさめられぬ。もう、終わりにしよう。'},
 {bg:'hiro:arasu',t:'シャルル7世は、モントローの事件をわびると約束し、ブルゴーニュ公は、シャルルをフランス王とみとめた。同じ国の人どうしの争いが、ようやく終わったのである。'},
 {bg:'seido:iri',tag:['1436年 4月13日','パリ'],ev:'pari17',t:'つぎの年の春、食べ物の足りなくなったパリの人びとが、城壁からはしごを下ろした。デュノワとリッシュモンの軍が、町に入る。'},
 {bg:'seido:iri',sp:'nikki',right:1,t:'しかえしされると思っていた。だが、おそれていたようなことは、ほとんど起きなかった。……こんなことなら、もっと早く、門を開けばよかった。'},
 {bg:'seido:iri',t:'「7年たたないうちに、もっと大きなものを失う」。裁判でジャンヌがそう言ってから、5年がたっていた。'},
 {bg:'kasu:hou',tag:['1440年代','フランス'],pp:['bureau'],t:'シャルル7世も、変わっていた。いつも給料をはらう軍隊を作り、兵士が村をあらすのを止めさせた。そして、大砲に、たくさんのお金をかけた。'},
 {bg:'kasu:hou',sp:'bureau',t:'わたしは、騎士ではありません。役所で、数字を書いていた者です。けれど大砲は、力や家がらでは当たりません。きょりと、角度と、火薬の量です。'},
 {bg:'goge:dun',tag:['1449年 秋','ルーアンの広場'],ev:'rouen17',pp:['dunois2'],t:'1449年、フランス軍はノルマンディーへ進んだ。ルーアンの町の人びとは、門を開いて、王の軍をむかえた。大将は、デュノワ。もう40代の後半になっている。'},
 {bg:'goge:dun',sp:'dunois2',t:'……ここか。ジャンヌ。18年も、かかってしまった。きみが言ったとおりに、なったぞ。'},
 {bg:'goge:tal',tag:['1449年 秋','ルーアンの町'],pp:['talbot2'],t:'ルーアンで降参したイングランド軍は、約束を守るしるしに、人質をのこしていった。その中に、白いひげの老将軍がいた。'},
 {bg:'goge:tal',sp:'talbot2',right:1,t:'デュノワどの。オルレアンで、あなたたちに追いはらわれてから、もう20年ですな。……あの娘のことは、いまも、ときどき思い出しますぞ。'},
 {bg:'goge:tal',t:'タルボットは、つぎの年に自由になった。そのとき、「フランス王に向かって、二度とよろいを着ない」と誓ったと伝えられる。'},
 {bg:'map:kasu17',tag:['1451年〜1452年','フランスの南西'],t:'のこるは、南西の町ボルドー。ここは、300年ものあいだイングランド王の土地で、ぶどう酒をイングランドに売って、くらしてきた。1451年にフランス軍が取ると、町の人びとは、こまってしまった。'},
 {bg:'map:kasu17',t:'「イングランド王さま、どうか、もどってきてください」。ボルドーの人のねがいを受けて、1452年の秋、軍をひきいて海をわたったのは、70歳近いタルボットだった。'},
 {bg:'kasu',tag:['1453年 7月','カスティヨンの野'],t:'1453年の夏。フランス軍は、ボルドーの近くの町カスティヨンをかこんだ。大砲は、300門ともいわれる。陣をまかされたのは、ビューローである。'},
 {bg:'kasu',sp:'bureau',t:'タルボットが、かならず助けに来る。こちらから攻めるのは、よそう。大砲を生かせる陣を作って、待つのです。'},
 {work:'jin17'},
 {bg:'kasu:asa',tag:['1453年 7月17日 朝','カスティヨンの近く'],t:'7月17日。白い馬に乗ったタルボットは、夜どおし進んで、フランス軍の弓兵を追いちらした。誓いを守って、よろいは着ていない。'},
 {bg:'kasu:suna',tag:['1453年 7月17日 朝','カスティヨンの近く'],sp:'yumi',right:1,nm:'長弓兵',t:'タルボットさま！ フランス軍の陣から、大きな砂けむりが上がっています。やつら、にげていくようです！'},
 {bg:'kasu:suna',sp:'talbot2',t:'にがすな。歩兵を待っているひまはない。つづけ！'},
 {bg:'kasu:suna',t:'だが、にげていたのは、兵ではなかった。戦いの前に、荷物の馬や、手伝いの人びとを、陣から出していただけなのだ。大砲は、すべて、のこっている。'}
];
const POST17=[
 {bg:'kasu:yu',tag:['1453年 7月17日 夕方','カスティヨンの野'],ev:'kasu',bgm:'senate',t:'戦いは、1時間ほどで決まった。タルボットの白い馬が、砲弾にたおれる。よろいを着ない老将軍は、息子とともに、この野で命を落とした。'},
 {bg:'kasu:yu',bgm:'senate',t:'つぎの日、タルボットに長年つかえた使者が、さがしに来た。使者は、かわりはてた主人の前にひざまずき、涙を流して、その手に口づけしたという。フランスの将軍たちも、この老いた敵の死をおしんだ。'},
 {bg:'kasu:yu',bgm:'senate',sp:'bureau',t:'……見事な騎士でした。だが、騎士の時代は、きょう、終わったのかもしれません。'},
 {bg:'map:owari17',tag:['1453年 10月19日','ボルドー'],t:'3か月後、ボルドーの町が降参した。イングランドが大陸に持っている土地は、北のカレーの町だけになった。'},
 {bg:'map:owari17',t:'1337年から、116年。平和の約束をむすんだわけでは、ない。ただ、もう、だれも大きな軍を出さなくなった。百年戦争は、こうして終わったのである。'},
 {bg:'mura',tag:['1453年 秋','フランスの村'],t:'畑をやかれる心配も、家畜をつれてにげる夜も、もう来ない。村には、いつもの秋が、もどってきた。'},
 {bg:'heya:haha',tag:['1453年 冬','オルレアンの家'],sp:'pierre',right:1,t:'母さん。戦争は、終わったよ。ジャネットの言ったとおり、イングランドは、帰っていった。'},
 {bg:'heya:haha',sp:'romee2',t:'ええ、ピエール。……でも、あの子は、まだ「罪人」のままなんだよ。'},
 {bg:'heya:haha',hero:'romee2',t:'つぎは、わたしの番だね。あの子の名前を、取りもどさなくちゃ。'}
];
""")
# 作業
bef("/* 上から見た野の図 */","""const JI2D=(p,i)=>`<svg viewBox="0 0 100 74"><rect width="100" height="74" fill="#b0b45c"/><path d="${p}" stroke="#5a4a2e" stroke-width="5" fill="none"/><path d="${p}" stroke="#8a7446" stroke-width="2" fill="none" transform="translate(0 4)"/>${i}</svg>`;
const AR17='<path d="M50 4 v14 M45 13 l5 6 l5 -6" stroke="#c8281e" stroke-width="3" fill="none"/>';
WORKS.jin17=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">大砲の陣　${n}/2</div>`;const tm=(L)=>L.map(([x,y,a])=>`<g transform="translate(${x} ${y}) rotate(${a})"><rect x="-2" y="-9" width="4" height="12" fill="#3a3e46"/><path d="M0 -10 V-26" stroke="#fff" stroke-width="1.6" stroke-dasharray="3 2"/></g>`).join('');
 await wkAsk(D(1),'土手と堀を、どんな形にする？','（上から見た図。敵は、上からやって来る）大砲は、向けた方へまっすぐにしか、うてない。敵が土手にはりついたとき、どうなるだろう。',[
  {k:'massugu',n:'まっすぐな、1本の線',svg:JI2D('M4 42 H96',AR17+tm([[20,56,0],[40,56,0],[60,56,0],[80,56,0]]))},
  {k:'hiraki',n:'まん中を、大きくあける',svg:JI2D('M4 42 H34 M66 42 H96',AR17+tm([[14,56,0],[26,56,0],[74,56,0],[86,56,0]]))},
  {k:'ok',n:'ぎざぎざに、出入りをつける',svg:JI2D('M4 50 L20 36 L36 52 L50 36 L64 52 L80 36 L96 50',AR17+tm([[14,58,40],[29,60,-38],[43,60,38],[57,60,-38],[72,60,38],[86,58,-40]]))}],
  {massugu:'敵が土手の下まで来ると、大砲のとどかない所に入ってしまう。そこから、のりこえられる。',hiraki:'「ここから入ってください」と言っているようなものだ。大砲をうばわれてしまう。'});
 await wkOk(D(1),'十字にうてる！','出っぱった所から、横むきにうてる。どこに近づいても、左右の大砲から、ねらわれることになる。');
 await wkAsk(D(2),'敵が見えたら、どうする？','大砲は、1発うつと、つぎの弾をこめるまで、しばらくかかる。敵は、遠くから走ってくる。',[
  {k:'sugu',n:'見えたとたん、全部の大砲でうつ',svg:JI2D('M4 58 H96','<path d="M20 48 v-14 M40 48 v-14 M60 48 v-14 M80 48 v-14" stroke="#ff8a2a" stroke-width="4"/><circle cx="50" cy="8" r="4" fill="#c8281e"/>')},
  {k:'detara',n:'陣から出て、走ってむかえうつ',svg:JI2D('M4 58 H96','<path d="M30 50 v-20 M25 35 l5 -6 l5 6 M70 50 v-20 M65 35 l5 -6 l5 6" stroke="#23458f" stroke-width="4" fill="none"/><circle cx="50" cy="10" r="4" fill="#c8281e"/>')},
  {k:'ok',n:'近くまで引きつけ、かわるがわるうつ',svg:JI2D('M4 58 H96','<path d="M20 48 v-14 M60 48 v-14" stroke="#ff8a2a" stroke-width="4"/><path d="M40 48 v-6 M80 48 v-6" stroke="#8a8a80" stroke-width="4"/><circle cx="34" cy="28" r="4" fill="#c8281e"/><circle cx="50" cy="24" r="4" fill="#c8281e"/><circle cx="66" cy="28" r="4" fill="#c8281e"/>')}],
  {sugu:'遠すぎて当たらない。弾をこめているあいだに、敵が土手まで来てしまう。',detara:'味方が前にいては、大砲がうてない。せっかくの陣が、むだになる。'});
 await wkOk(D(2),'引きつけて、うて！','アジャンクールでは、イングランドの長弓兵が、杭のうしろで待っていた。38年後、こんどは、フランスの大砲が待っている。');W.classList.remove('on');};
""")
# 戦い
bef("function spawnU(o,alt=[])","""/* ---------- 第17章 カスティヨン：大砲の陣を守りぬく ---------- */
const MAPKA=['PPPPPPPP','PPPPPPPP','FPPPPPPF','PPPPPPPP','PPPPPPPP','PPPPPPPP','oooooooo','XXPXXPXX','PPPPPPPP','PPBBBBPP'];
function mkUnitsKA(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),C=(id,x)=>R({id,hou:1,noatk:1,name:'フランスの大砲',sk:'fy',x,y:8,mhp:22,atk:0,def:3,mov:1});
 const a=[R({id:'hero',ld:1,name:'ビューロー',sk:'buk',x:3,y:9,mhp:30,atk:8,def:5,mov:4}),R({id:'ch',name:'シャバンヌ',sk:'cha',big:1,x:2,y:7,mhp:32,atk:9,def:5,mov:4}),R({id:'k1',name:'フランスの騎士',sk:'fsh',ban:'fr',x:5,y:7,mhp:28,atk:9,def:5,mov:4}),R({id:'k2',name:'フランスの歩兵',sk:'mil',x:0,y:7,mhp:26,atk:8,def:5,mov:4}),R({id:'k3',name:'フランスの歩兵',sk:'mi2',x:7,y:7,mhp:26,atk:8,def:5,mov:4}),
  C('c1',1),C('c2',3),C('c3',4),C('c4',6),
  enH('e1',1,1),enH('e2',3,1),enH('e3',4,0),enH('e4',6,1),enH('e5',2,0),
  bu({side:'e',ban:'en',id:'ta',name:'タルボット',sk:'tr2',cav:1,col:'white',deco:1,big:1,ld:1,ridge:1,x:4,y:1,mhp:40,atk:10,def:4,mov:3,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnKA(){
 const t=F.turn;S.busy=true;
 if(!U.some(u=>u.hou&&u.side==='r'&&!u.gone)){await lose('大砲を、すべて失った');return;}
 if(t===2){spawnU(enH('f1',5,0),[[6,0],[7,0]]);spawnU(enH('f2',0,0),[[0,1],[1,0]]);}
 if(t===3){await talk([{t:'タルボットの軍は、ばらばらに着くそばから、つぎつぎと突撃してくる。'}]);spawnU(enH('f3',3,0),[[2,0],[1,0]]);spawnU(enH('f4',7,0),[[6,0],[7,1]]);}
 if(t===4){const T=U.find(u=>u.id==='ta');if(T&&!T.gone){T.mode='atk';await talk([{sp:'talbot2',right:1,t:'ひるむな！ 旗を、あの土手の上に立てよ！ わしが、先に行く！'}]);pop(T,'突撃！','s');}spawnU(enH('f5',2,0),[[1,0],[3,0]]);spawnU(enH('f6',5,0),[[4,0],[6,0]]);}
 if(t===6){await talk([{t:'右の森から、どっと騎馬があらわれた。ブルターニュの騎兵、1000騎である！'}]);const J=(id,x,y,c)=>spawnU(bu({side:'r',id,name:'ブルターニュの騎兵',sk:'bre',cav:1,col:c,ban:null,x,y,mhp:26,atk:9,def:4,mov:6}),[[7,y+1],[6,y],[7,y-1]]);J('b1',7,3,'black');J('b2',7,4,'bay');healR(3);}
 S.busy=false;render();
}
function decorKA(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='o')for(let k=0;k<3;k++)ad(mesh(box(.98,.012,.08),M('#5a4a2e'),0,0,0,false),p.x,.008,p.z-.3+k*.3);if(c==='X'){const q=new THREE.Group();bx(q,1,.2,.26,'#8a7446',0,.1,0);for(let k=0;k<6;k++)cy(q,.045,.05,.5,k%2?'#7a5430':'#6a4826',-.42+k*.168,.32,-.06,-.1,0,0,6);ad(q,p.x,0,p.z-.36);}}
 for(const [x,z] of [[-3.0,H/2+.9],[3.1,H/2+.9],[-1.2,H/2+1.3],[1.3,H/2+1.3]])ad(tento('#f0e8d4',x<0?'#23458f':'#4a6a4a'),x,0,z,0,1.0);ad(hata('fr'),-.2,0,H/2+.5,0,1.4);
 for(const s of [-1,1])for(let i=0;i<5;i++)ad(place(kuiRow(4,.3),0,0,0),s*(W/2+.8+i*1.2),0,-H/2+7.3,0,.8);
 for(let i=0;i<9;i++)ad(soldier(['esh','ea','ec'][i%3],null,1),-2.6+i*.65,0,-H/2-1.0-(i%2)*.6,Math.PI,1.2);ad(hata('sg'),-1.6,0,-H/2-1.3,0,1.4);ad(hata('en'),1.6,0,-H/2-1.3,0,1.4);
 for(let i=0;i<40;i++){const s=i%2?1:-1;ad(zoki(rr(1.2,1.9)),s*rr(W/2+1.0,W/2+8),0,rr(-H/2-3,H/2+1));}for(const [x,z,r,h] of [[-12,-26,8,4],[3,-30,9,4.4],[14,-27,7,4]])hillAt(g,x,z,r*1.5,h*.6,'#9aa868',.5);
}
""")
bef("const DUEL1=[","""const B17=[
 {sp:'bureau',t:'あわてるな。土手のうしろから、出るのではないぞ。大砲の前に、敵がならぶのを待て！'}
];
const ROUT17=[
 {t:'タルボットの旗が、たおれた。大将を失ったイングランド軍は、川の方へくずれていく。'},
 {sp:'bureau',t:'うち方、やめ！ ……もう、よい。'}
];
const HOLD17=[
 {t:'右の森から出た騎馬が、イングランド軍の横をついた。1時間の戦いで、突撃は、すべてはね返された。'},
 {sp:'bureau',t:'うち方、やめ！ ……もう、よい。'}
];
const RAL17=[{sp:'bureau',t:'弾を運べ、火薬を運べ！ 1発ずつ、落ちついてこめるのだ。わたしたちの計算は、まちがっていない！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 kasu:{id:'kasu',pside:'フランス軍',name:'カスティヨン',era:'1453年7月',par:8,map:MAPKA,pre:B17,units:mkUnitsKA,decor:decorKA,onTurn:turnKA,holdT:8,holdTalk:HOLD17,ridge:true,routT:ROUT17,kui:true,winH:'守りぬいた',gcol:'#b0b45c',minR:.3,hou:true,can:true,stakes:true,stakeN:'大砲をうつ',
  bLose:'敵が、陣の中に入ってしまった',bHist:'<b>この時代</b>大砲は、弾をこめるのに時間がかかる。うたれる前に近づかれたら、もう、何の役にも立たない。だから、堀や土手で足を止めるくふうが大切だった。',lh:{'大砲を、すべて失った':'<b>この時代</b>3年前のフォルミニーの戦いでは、フランス軍の大砲が、イングランド軍にうばわれかけたことがあった。ビューローは、それをわすれず、しっかりした陣を作った。'},eauraT:'大将のはげまし',rally:true,rallyLabel:'兵をはげます',rallyTalk:RAL17,
  tn:{P:'平地',F:'林',o:'空堀',X:'土手と丸太',B:'陣の中'},top:{P:['#b0b45c','#abaf58'],o:['#75653f','#70603b'],X:['#a89058','#a38b54'],B:['#d8c890','#d3c38b']},
  tx:{o:'進みにくい・守-1',X:'馬は通れない。敵の歩兵は、のりこえるのに時間がかかる',B:'ここに敵が入ると負け'},
  note:'「大砲をうつ」と、同じ列の上のほう5マス先までにいる敵を、いっぺんにうてる。1発うつと、つぎのターンは弾ごめ。かわるがわるうてば、いつでも弾が出せる。大砲は1ターンに1マスだけ動け、敵のいる列に合わせられる。大砲が近づかれないように、土手のうしろを歩兵で守ろう。8ターン守りぬくか、オレンジの輪の「タルボット」を退ければ勝ち。',
  goal:['8ターン守りぬく（オレンジの輪の「タルボット」を退けても勝ち）','ビューロー（金の輪）が退く／陣の中（下のマス）に敵が入る／大砲をすべて失う'],
  fail:{unrest:{lines:[{bg:'kasu:yu',tag:['','カスティヨンの野'],sp:'bureau',t:'守りぬいた。だが、こちらの傷も深すぎる……。ボルドーまでは、進めない。'}],msg:'陣は守ったものの、のこった兵はわずかだった。',hist:'じっさいの戦いで、フランス軍の死者とけが人は、100人ほどだったといわれる。'},senate:{lines:[{bg:'kasu:yu',tag:['','カスティヨンの野'],sp:'bureau',t:'時間が、かかりすぎた。敵の本隊が着いてしまう。'}],msg:'手間どるうちに、敵が立て直してしまった。',hist:'じっさいには、戦いは1時間ほどで決まった。'}}},
""")
rep("const LOSETIP={","const LOSETIP={kasu:'大砲は、敵が2部隊以上ならんだ列に向けてうとう。左の2門と右の2門を、かわるがわるうつと、すきができない。歩兵は前に出ず、土手の切れめ（左から3番めと6番め）をふさごう。',")
chapter("next:'つぎの章：カスティヨン","""{short:'第17章',sub:'第17章',name:'カスティヨン',year:'1435年〜1453年',pre:CH17,battle:'kasu',post:POST17,
  did:'フランスの中の争いが終わり、パリとルーアンがもどった。1453年、大砲の陣がタルボットの突撃をやぶり、百年戦争は終わった。',
  learn:'長弓が騎士をやぶり、大砲が長弓をやぶった。武器が変わると、戦い方も、活やくする人も変わっていく。そして、フランスを立て直したのは、大砲だけではない。にくみ合っていた味方どうしが、もう一度、手をにぎったことだった。',
  next:'終章：名前をとりもどす（準備中）'}""")
save()
