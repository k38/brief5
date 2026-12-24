exec(open('chapters/lib.py').read())
rep("const KN={","const KN={jgd:{c:'#dcae3c',st:'#dfe4ea',dk:'#a8b0b8',hl:'bare',hr:'#4a3020',hs:'bob',w:'bare',sk:'#efc6a2'},jgr:{c:'#dcae3c',st:'#dfe4ea',dk:'#a8b0b8',hl:'bare',hr:'#4a3020',hs:'bob',w:'flag',sk:'#efc6a2'},lux:{c:'#f2eee4',c2:'#c8281e',hl:'bare',hr:'#6a4a2e',hs:'bowl',be:1,w:'bare'},flv:{c:'#3a5a7a',c2:'#e8dcc0',hl:'bare',hr:'#2a221c',hs:'bowl',be:1,w:'bare'},pir:{c:'#8a6a3a',hl:'bare',hr:'#4a3020',hs:'bowl',w:'bare'},pik:{c:'#8a6a3a',hl:'bac',w:'sword'},")
# 味方が出口に着くと、町へ入る
rep("async function checkEnd(){\n if(F.over)return true;","""async function checkEnd(){
 if(F.over)return true;
 if(BD.escN){for(const u of U.filter(u=>u.esc&&!u.gone&&MAP[u.y][u.x]==='u')){F.esc=(F.esc||0)+1;pop(u,'町に入った '+F.esc+'/'+BD.escN,'s');await wait(250);await leaveU(u);}
  const n=U.filter(u=>u.esc&&!u.gone).length;if(!F.rout&&!n&&(F.esc||0)>=BD.escN){F.rout=true;S.busy=true;await talk(BD.escT);S.busy=false;await win();return true;}
  if(!F.rout&&(F.esc||0)+n<BD.escN){await lose(BD.escLose);return true;}}""")
rep("hp=rs.reduce((a,u)=>a+(u.gone?0:u.hp),0)","hp=rs.reduce((a,u)=>a+(u.gone&&!u.left?0:u.hp),0)")
rep("lost:rs.filter(u=>u.gone).length","lost:rs.filter(u=>u.gone&&!u.left).length")
rep("if(u.noatk&&!u.vip&&!u.hou)tags.push('旗を持ち、戦わない');","if(u.noatk&&!u.vip&&!u.hou)tags.push('旗を持ち、戦わない');if(u.esc)tags.push('橋のたもとまで、にがそう');")
rep("const ringC=u=>u.vip?'#ffd25a':","const ringC=u=>u.vip?'#ffd25a':u.esc?'#6ae08a':")
yomi("土手道:どてみち 土手:どて 草地:くさち 先ぽう:せんぽう 身代金:みのしろきん")
# 場面
bef("function scVoid()","""/* コンピエーニュ。base=川と町 mori=夜明け前の森 hasi=橋のたもと dote=土手道をかける agaru=橋が上がる tora=とらえられる kou=公が会いに来る */
function scComp(){seed=991;const g=new THREE.Group();const sD=sky('#6aa8e2','#f6ecd4','#8aac62'),sE=sky('#46507e','#f0a064','#6a6048'),sN=sky('#141c38','#5a5a80','#1a1e24');stars(sN);g.add(sD,sE,sN);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#94b058');
 /* 町・川・橋 */const T=new THREE.Group();g.add(T);{const w=water(110,8,'#4a7c9c');w.position.set(0,.04,-9.6);T.add(w);T.add(mesh(box(110,.5,16),M('#8aa060'),0,.0,-21.6));}const wc='#cabfa6';for(let i=0;i<13;i++){if(i===6)continue;T.add(place(jouheki(2.3,2.5,wc),-13.8+i*2.3,.2,-14.6));}for(const x of [-9.5,-4.6,4.6,9.5])T.add(place(maruto(3.4,.7,'#4e5870'),x,.2,-14.5));T.add(place(joumon(2.8),0,.2,-14.4,0,1.2));T.add(place(kyokai(1),-3.2,.6,-20,0,2.6));T.add(place(kyokai(),5,.5,-18.5,0,2.0));for(let i=0;i<20;i++)T.add(place(mati(i%4),-11.5+i*1.2,.4,-16.6-(i%3)*1.2,0,1.6));
 for(let i=0;i<4;i++)T.add(mesh(box(.5,1.0,.7),M('#a09888'),-.62,.35,-7.2-i*1.35),mesh(box(.5,1.0,.7),M('#a09888'),.62,.35,-7.2-i*1.35));T.add(mesh(box(1.7,.16,5.6),M('#b0a898'),0,.86,-8.9));for(const s of [-1,1])T.add(mesh(box(.1,.3,5.6),M('#a09888'),s*.82,1.05,-8.9));{const m=mesh(box(1.7,.1,2.4),M('#a89c80'),0,.44,-5.05);m.rotation.x=.36;T.add(m);}for(const s of [-1,1])T.add(place(maruto(2.2,.45,'#6a5040'),s*1.35,0,-6.0));
 const DB=new THREE.Group();{const m=mesh(box(1.5,.1,1.9),M('#8a6238'),0,0,.95);DB.add(m);for(let i=0;i<5;i++)bx(DB,.05,.03,1.86,'#6a4826',-.6+i*.3,.06,.95);place(DB,0,.92,-13.6);T.add(DB);}
 const BO=new THREE.Group();T.add(BO);for(const [x,z,r] of [[-2.8,-7.3,1.3],[2.9,-7.6,-1.2],[-4.6,-8.2,1.6]])BO.add(place(kogu(),x,-.1,z,r,1.15));
 /* 土手道とマルニーの村 */const O=new THREE.Group();g.add(O);O.add(mesh(box(2.4,.22,26),M('#b0a078'),0,.0,-9,false));for(const s of [-1,1])O.add(mesh(box(.5,.12,26),M('#8aa050'),s*1.4,.0,-9,false));for(const [x,z,w,d] of [[-4.2,-4,2.6,1.4],[4.6,-6,3.0,1.5],[-5.4,-10,3,1.4],[4.0,-1.6,1.6,.9]]){const q=water(w,d,'#6a98a8');q.position.set(x,.02,z);O.add(q);}for(let i=0;i<9;i++)O.add(place(ie(i%3),(i%2?1:-1)*(1.9+i*.45),0,-15-(i%3)*1.3,rr(-.3,.3),1.4));O.add(place(kyokai(),.4,0,-20,0,2.2));okaRow(O,6,-56,-48,-36,36,'#8aa670');
 /* 森 */const F=new THREE.Group();g.add(F);WD=['#2c4434','#345040'];for(let i=0;i<44;i++)F.add(place(zoki(rr(2.0,3.2)),(i%2?1:-1)*rr(2.2,11),0,rr(-22,1)));WD=WD_N;
 const P=PH(g,['base','mori','hasi','dote','agaru','tora','kou']);const K=[];const rd=(k,q,c,x,z,r,o={},go=0)=>{const m=rider(q,c,o);place(m,x,0,z,r,1.42);m.userData.b=rnd()*6;P[k].add(m);if(go)K.push([k,m,go]);return m;};
 put(P.base,'h4',-.4,.75,HL-.4,1.42);put(P.base,'w1',.5,.65,HR+.5,1.36);put(P.base,'mil',-1.3,-.4,HL-.5,1.42);put(P.base,'h3',1.3,-.3,HR+.5,1.42);
 rd('mori','jdr','white',-.1,.4,Math.PI-.25,{deco:1,flag:'jd'},2);rd('mori','pir','chest',.9,-.4,Math.PI-.15,{},2);rd('mori','auk','bay',-1.05,-.6,Math.PI-.3,{},2);for(const [x,z,k] of [[.2,-1.8,'fkn'],[1.2,-2.4,'fk2'],[-.8,-2.6,'fk3']])rd('mori',k,'dun',x,z,Math.PI-.2,{},2);glowL(P.mori,0,2.2,3.2,.8,9,'#c8d4ff');
 put(P.hasi,'jgd',-.45,.8,HL-.45,1.4);put(P.hasi,'flv',.5,.7,HR+.5,1.5);put(P.hasi,'fy',1.4,-.8,HR+.6,1.42);put(P.hasi,'mil',-1.45,-.6,HL-.5,1.42);rd('hasi','pir','chest',-1.2,-2.4,.2);
 rd('dote','jgr','white',-.35,.4,.1,{deco:1,flag:'jd'},10);rd('dote','xai','grey',.75,-.2,-.05,{deco:1},10);for(const [k,c,x,z] of [['auk','bay',-1.1,-1.2],['pir','chest',.2,-1.7],['fk2','dun',1.1,-2.3]])rd('dote',k,c,x,z,.05,{},10);for(const [x,z,r] of [[-.6,-9.5,.3],[.5,-10.2,-.2],[-1.4,-10.6,.5],[1.5,-9.8,-.4]])put(P.dote,'bsh',x,z,r,1.42);
 rd('agaru','jgr','white',-.45,-.5,.12,{deco:1});rd('agaru','auk','bay',.75,-.3,.25,{});for(const [k,x,z,r] of [['bsh',-1.5,-2.6,HL+.6],['esh',1.5,-2.9,HR-.6]])put(P.agaru,k,x,z,r,1.42);
 {const n=soldier('jgd');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,-.1,.16,1.0,.45,1.4);q.rotation.order='YXZ';q.rotation.x=-1.15;P.tora.add(q);put(P.tora,'eb',-.95,.3,HL-.5,1.44);for(const [k,x,z,r] of [['bsh',.85,.2,HR+.4],['bsh',-.35,-1.0,Math.PI],['ash',.55,-1.2,Math.PI+.2],['bsh',1.5,-.9,HR+.5],['esh',-1.6,-.9,HL-.4]])put(P.tora,k==='ash'?'lux':k,x,z,r,1.44);const h=horse('white',1);place(h,.3,0,-3.0,1.9,1.45);P.tora.add(h);const f=hata('jd');place(f,1.0,.08,-2.1,.3,1.4);f.rotation.z=1.42;P.tora.add(f);P.tora.add(place(hata('bu'),-1.3,0,-2.6,0,1.9));}
 put(P.kou,'jgd',-.5,.75,HL-.45,1.4);put(P.kou,'phb',.45,.7,HR+.45,1.48);put(P.kou,'lux',1.2,-.2,HR+.5,1.5);put(P.kou,'bsh',-1.35,-.3,HL-.5,1.42);put(P.kou,'bsh',-.35,-1.6,Math.PI,1.42);P.kou.add(place(tento('#e8dcc4','#a8281e'),.6,0,-4.0,0,2.0),place(hata('bu'),-1.6,0,-2.6,0,2.0),place(hata('bu'),2.2,0,-2.8,0,2.0));const TT=[];for(const x of [-1.1,1.3]){const t=torch();place(t,x,1.0,-1.0,0,1.4);P.kou.add(t);TT.push(t);}glowL(P.kou,0,1.8,1.8,.6,8,'#ffc898');
 const cams={base:[0,1.1,-1.8,-.3,1.1,6.1],mori:[0,1.05,-1.2,.3,1.05,6.1],hasi:[0,1.15,-1.6,-.3,1.1,6.0],dote:[0,1.1,-2.0,.35,1.1,6.2],agaru:[0,1.25,-2.8,.25,1.15,6.4],tora:[0,.8,-.6,-.3,1.4,5.6],kou:[0,1.0,-.9,.3,1.0,5.8]};
 return scRet({g,fog:['#f0ecd2',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='mori',e=k==='agaru'||k==='tora'||k==='kou',w=k==='base'||k==='hasi'||k==='agaru';vis(sN,n);vis(sE,e);vis(sD,!n&&!e);vis(T,w);vis(F,n);vis(O,!w&&!n);vis(BO,k!=='base');O.position.x=k==='tora'?-3.6:k==='kou'?-4.2:0;DB.rotation.x=k==='agaru'?-1.25:0;sun.intensity=n?.3:e?.65:.85;sun.color.set(n?'#a8b4ff':e?'#ffb078':'#fff2d6');hemi.intensity=n?.5:e?.56:.62;const f=n?'#3a4260':e?'#dca680':'#f0ecd2';this.fog=[f,n?9:18,n?34:80];if(scene.fog&&cur===this){scene.fog.color.set(f);scene.fog.near=this.fog[1];scene.fog.far=this.fog[2];}},update(t){K.forEach(([k,m,s])=>{if(P[k].visible)gallop(m.userData.h,t*s+m.userData.b,s>5?1:.15);});if(P.kou.visible)TT.forEach((q,i)=>q.userData.f.scale.y=.26*(1+.25*Math.sin(t*11+i)));}});}
""")
rep("fuyu:scFuyu,","fuyu:scFuyu,comp:scComp,")
# 立ち絵
bef(" louis:svgP(",""" flavi:svgP(kao('#dcaa82',26,31)+ita('#3a5a7a','#e8dcc0')+kamiS('#2a221c','bowl')+mayu(-2,3.6,'#1e1814')+me(76,.88)+hana()+siwa+kuti(-1)+hige('#2a221c',2)),
 luxem:svgP(kao('#e6bc94',25,31)+ita('#f2eee4','#c8281e')+kamiS('#6a4a2e','bowl')+mayu(0,3.2,'#4a3420')+me(75,.92)+hana()+siwa+kuti(1)+hige('#6a4a2e',2)),
 pierre:svgP(kao('#eebf98',23,29)+ita('#8a6a3a')+kamiS('#4a3020','bowl')+mayu(1,2.6,'#3a2618')+me2('#5a3a24',75,1.05)+hana()+kuti(1)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',flavi:'フラヴィ',luxem:'リュクサンブール',pierre:'兄ピエール',")
# 記録
people(""" flavi:{n:'フラヴィ',y:'Guillaume de Flavy',k:'コンピエーニュの町の隊長',t:'橋を上げて、町を守った。ジャンヌを見すてたのか、しかたがなかったのか、いまも意見が分かれている。町は、このあと半年近い包囲にたえぬいた。',ch:14,col:BL},
 luxem:{n:'リュクサンブール',y:'Jean de Luxembourg',k:'ブルゴーニュ公の武将',t:'ジャンヌをとらえた兵たちの大将。この時代のならわしで、とらえた人は、大将のあずかりものになった。',ch:14,col:RD},
 pierre:{n:'兄ピエール',y:'Pierre',k:'ジャンヌの兄',t:'オルレアンのころから、妹といっしょに戦ってきた。コンピエーニュで、妹とともにとらえられた。',ch:14,col:BL}""")
chart(""" {h:700,nodes:{flavi:[70,70],pierre:[285,70],jeanne:[180,240],aulon:[70,410],luxem:[285,410],philippe2:[180,580]},rels:[
  {a:'flavi',b:'jeanne',l:'橋を上げる',ev:'compi',t:'町を守るため、はね橋が上がった。ジャンヌは、外にのこされた。'},
  {a:'pierre',b:'jeanne',l:'兄と妹',ev:'compi',t:'さいごまで妹のそばにのこり、ともにとらえられた。'},
  {a:'aulon',b:'jeanne',l:'そばを、はなれない',ev:'compi',t:'ドーロンも、いっしょにとらえられた。しばらくのあいだは、ジャンヌの世話をゆるされていたという。'},
  {a:'luxem',b:'jeanne',l:'とらえる',ev:'compi',t:'ジャンヌは、リュクサンブールの城へつれて行かれた。'},
  {a:'philippe2',b:'jeanne',l:'会いに来る',ev:'kouto',t:'2人が何を話したのか。その場にいた記録係は「おぼえていない」と書いた。'},
  {a:'philippe2',b:'luxem',l:'公と武将',ev:'compi',t:'リュクサンブールは、公につかえ、コンピエーニュをせめる軍の先頭にいた。'}]}""")
events(""" {id:'compi',ch:14,b:1,y:'1430年 5月23日',n:'コンピエーニュの戦い',img:'comp:agaru',t:'敵の陣へ打って出たジャンヌは、数でまさる敵に押し返された。味方をにがすため、いちばんうしろにのこり、橋が上がったあと、とらえられた。'},
 {id:'kouto',ch:14,y:'1430年 5月23日 夜',n:'公とジャンヌ',img:'comp:kou',t:'ブルゴーニュ公フィリップが、とらえられたジャンヌに会いに来た。何を話したのかは、わかっていない。'},
 {id:'compi2',ch:14,y:'1430年 秋',n:'守りぬいた町',img:'comp',t:'コンピエーニュの町は、半年近くたえぬき、ついにブルゴーニュ公の軍を引きあげさせた。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH14=[
 {bg:'map:haru13',tag:['1430年 5月','コンピエーニュ'],t:'川のほとりの町コンピエーニュ。王は休戦のとき、この町をブルゴーニュ公にあずけると約束していた。ところが、町の人びとが、首を横にふった。'},
 {bg:'comp',tag:['1430年 5月','コンピエーニュ'],sp:'murabito',right:1,t:'わしらは、フランス王の町だ。王さまがわたすと言っても、わたされてたまるか！'},
 {bg:'comp',t:'おこった公は、大軍をひきいて町をかこみに来る。知らせを聞いたジャンヌは、数百人の仲間と、夜の森を走った。'},
 {bg:'comp:mori',tag:['1430年 5月23日 夜明け前','町のうしろの森'],pp:['pierre'],sp:'pierre',right:1,t:'ジャネット。こんなに少ない人数で、本当に行くのか？ 敵は、何千人もいるんだぞ。'},
 {bg:'comp:mori',sp:'jeanne',t:'人数なら、足りてるわ、ピエール兄さん。コンピエーニュの、大切な友だちが、待っているんだもの。'},
 {bg:'comp:hasi',tag:['1430年 5月23日 昼','コンピエーニュの橋'],pp:['flavi'],sp:'flavi',right:1,t:'川のむこうは、広い草地だ。土手道の先のマルニーの村に、敵の先ぽうがいる。まだ、ゆだんしている。……だが、左右の村にも、敵がひそんでいるぞ。'},
 {bg:'comp:hasi',sp:'jeanne',t:'いま、マルニーをたたきましょう。ほかの敵がかけつける前に、もどってくればいいんです。'},
 {work:'kaeri'},
 {bg:'comp:dote',tag:['1430年 5月23日 夕方','マルニーへの土手道'],t:'よろいの上に、金色の布の上着。午後5時ごろ、ジャンヌは旗を手に、500人ほどの先頭を走った。不意をつかれた敵は、2度、3度と押し返される。'},
 {bg:'comp:dote',pp:['luxem'],t:'ところがそのとき、敵の大将リュクサンブールが、たまたま、この村に来ていた。戦いを見た彼は、すぐに、まわりの陣へ助けをよぶ。'},
 {bg:'comp:dote',sp:'aulon',right:1,t:'敵がどんどんふえてくる！ もう引くんだ、ジャンヌ。町へもどれなくなるぞ！'},
 {bg:'comp:dote',sp:'jeanne',t:'……わかりました。みんなは、先に橋へ。わたしが、いちばんうしろを守ります！'}
];
const POST14=[
 {bg:'comp:agaru',tag:['1430年 5月23日 夕方','コンピエーニュの橋'],sp:'flavi',right:1,t:'敵が、味方にまじって入ってくる！ 橋を上げろ！ 町を守るんだ！'},
 {bg:'comp:agaru',ev:'compi',t:'はね橋が、ゆっくりと上がっていく。町は守られた。だが、いちばんうしろにいたジャンヌは、まだ、橋の外にいた。'},
 {bg:'comp:agaru',t:'フラヴィは、ジャンヌを見すてたのか。それとも、しかたがなかったのか。600年近くたったいまも、答えは出ていない。'},
 {bg:'comp:tora',tag:['1430年 5月23日 夕方','土手道の下の草地'],t:'ジャンヌは、ぬかるんだ草地に追いつめられた。ひとりの弓兵が、金色の上着のすそをつかみ、馬から引きずり落とす。まわりから、いっせいに声が飛んだ。「降参しろ！」'},
 {bg:'comp:tora',sp:'jeanne',t:'わたしは、もう、べつのお方に誓いを立てています。その誓いを、守るだけです。'},
 {bg:'comp:tora',t:'それでも、もう、にげ道はなかった。そばをはなれなかった兄ピエールと、ドーロンも、いっしょにとらえられた。'},
 {bg:'comp:tora',t:'敵の兵たちは、おどり上がってよろこんだ。500人の兵をとらえるより、この娘ひとりのほうが、うれしかったのだという。それほど、ジャンヌをおそれていたのである。'},
 {bg:'comp:kou',tag:['1430年 5月23日 夜','ブルゴーニュ軍の陣'],ev:'kouto',sp:'philippe2',right:1,t:'……そなたが、あの「乙女」か。'},
 {bg:'comp:kou',t:'ブルゴーニュ公フィリップが、自分からジャンヌに会いに来た。その場にいた記録係は、2人の話を「よくおぼえていない」とだけ書いている。わざと書かなかったのだと考える人もいる。'},
 {bg:'map:haru13',tag:['1430年 初夏','フランス'],t:'この時代、身分の高い捕虜は、お金をはらえば自由になれた。オルレアンの町では、人びとがジャンヌのために祈った。だが、王が身代金をはらおうとしたという記録は、見つかっていない。'},
 {bg:'map:haru13',ev:'compi2',t:'コンピエーニュの町は、秋まで戦いぬき、敵を引きあげさせた。ジャンヌが助けに来た町は、守られたのである。'},
 {bg:'comp:kou',tag:['1430年 5月23日 夜','ブルゴーニュ軍の陣'],bgm:'senate',hero:'jeanne',t:'聖ヨハネの祭りまで、あと1か月。旗をかかげて走った日々は、1年と少しで終わった。……ここから、ジャンヌの、もうひとつの戦いがはじまる。'}
];
""")
# 作業
bef("/* 上から見た野の図 */","""const CO2D=i=>`<svg viewBox="0 0 100 80"><rect width="100" height="80" fill="#94b058"/><path d="M0 52 Q50 46 100 54 V66 Q50 58 0 64Z" fill="#4a7c9c"/><path d="M30 66 h40 v14 h-40z" fill="#cabfa6"/><path d="M34 70 l5 -5 l5 5z M46 70 l5 -5 l5 5z M58 70 l5 -5 l5 5z" fill="#8a3a2e"/><path d="M47 48 h6 v18 h-6z" fill="#b0a898"/><path d="M47.5 12 h5 v36 h-5z" fill="#c8b888"/><path d="M42 12 l4 -5 l4 5z M51 11 l4 -5 l4 5z" fill="#c8281e"/><path d="M6 34 l4 -5 l4 5z" fill="#f4efe2" stroke="#c8281e" stroke-width="1.5"/><path d="M84 22 l4 -5 l4 5z" fill="#c8281e"/>${i}</svg>`;
const AR2D=(d)=>`<path d="${d}" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="4 2.5"/>`;
WORKS.kaeri=async function(){const W=$('#wk');W.classList.add('on');const D=n=>`<div class="wkday">打って出る前に　${n}/2</div>`;
 await wkAsk(D(1),'マルニーの村へ、どう行く？','草地は、春の雨で水びたしになっている。早く行って、早くもどりたい。（図の下が町、上がマルニー）',[
  {k:'sita',n:'左の村を通って、遠回りする',svg:CO2D(AR2D('M50 46 Q14 46 10 38 M12 28 Q24 12 40 10'))},
  {k:'ok',n:'高い土手道を、まっすぐ',svg:CO2D(AR2D('M50 46 V16'))},
  {k:'kusa',n:'広い草地に、横に広がって進む',svg:CO2D(AR2D('M30 46 V16')+AR2D('M70 46 V16')+'<ellipse cx="30" cy="32" rx="9" ry="4" fill="#6a98a8"/><ellipse cx="72" cy="36" rx="10" ry="4" fill="#6a98a8"/>')}],
  {sita:'左のヴネットの村には、イングランド兵がいる。村へ着く前に、見つかってしまう。',kusa:'ぬかるみに足を取られ、馬が走れない。敵に、用意の時間をあたえてしまう。'});
 await wkOk(D(1),'土手道を行こう！','土手道は、水につからないように、土をもり上げた道である。速く走れる。だが、道はせまく、左右からおそわれたら、にげ場がない。');
 await wkAsk(D(2),'もし、引くことになったら？','川をわたる橋は、1本だけ。隊長フラヴィが、町にのこって、帰り道を守ることになった。',[
  {k:'kowa',n:'敵が来ないように、橋をこわしておく',svg:CO2D('<path d="M43 50 l14 10 M57 50 l-14 10" stroke="#c8281e" stroke-width="4"/>')},
  {k:'zen',n:'町の兵を、ひとりのこらずつれて行く',svg:CO2D('<path d="M36 74 h28" stroke="#c8281e" stroke-width="3"/>'+AR2D('M50 60 V18'))},
  {k:'ok',n:'橋に弓兵を、川に小舟をならべておく',svg:CO2D('<path d="M22 56 h12 l-3 4 h-6z M68 56 h12 l-3 4 h-6z" fill="#8a5e34"/><path d="M42 44 q4 4 0 8 M58 44 q-4 4 0 8" stroke="#5a3a22" stroke-width="2" fill="none"/>')}],
  {kowa:'それでは、自分たちも町へもどれない。',zen:'町が空になったすきに、ほかの敵が入ってしまう。'});
 await wkOk(D(2),'帰り道を守れ！','弓兵が橋のたもとを守り、橋に入りきれない兵は、小舟でわたす。フラヴィは、そう用意していたと伝えられている。');W.classList.remove('on');};
""")
# 戦い
bef("function spawnU(o,alt=[])","""/* ---------- 第14章 コンピエーニュ：味方を橋までにがす ---------- */
const MAPCO=['FPPddPPF','PPPddPPP','PLPddPPP','PLPddPLP','PPPddPLP','LPPddPPP','PPPddPPL','PPPddPPP','RRRggRRR','RRRuuRRR'];
function mkUnitsCO(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),E=(id,x,y,sk)=>R({id,esc:1,name:'コンピエーニュの兵',sk,x,y,mhp:22,atk:6,def:4,mov:2});
 const a=[R({id:'hero',ld:1,noatk:1,name:'ジャンヌ',sk:'jgr',cav:1,col:'white',deco:1,ban:'jd',x:3,y:2,mhp:36,atk:0,def:5,mov:5}),R({id:'au',name:'ドーロン',sk:'auk',cav:1,col:'bay',x:2,y:1,mhp:30,atk:9,def:5,mov:5}),R({id:'pi',name:'兄ピエール',sk:'pik',cav:1,col:'chest',x:5,y:1,mhp:30,atk:9,def:5,mov:5}),R({id:'xa',name:'ザントライユ',sk:'xai',cav:1,col:'grey',deco:1,x:4,y:1,mhp:32,atk:10,def:5,mov:5}),
  E('m1',3,3,'mil'),E('m2',4,3,'mi2'),E('m3',2,2,'mil'),E('m4',5,2,'fy'),E('m5',4,2,'mi2'),
  enB('b1',2,0,{mhp:17}),enB('b2',4,0,{mhp:17}),enB('b3',5,0,{mhp:17}),bu({side:'e',ban:'bu',id:'lu',name:'リュクサンブール',sk:'lux',cav:1,col:'black',deco:1,big:1,ld:1,x:3,y:0,mhp:38,atk:10,def:5,mov:3,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnCO(){
 const t=F.turn;S.busy=true;
 if(t===3){await talk([{t:'右のクレロワの村から、ブルゴーニュ軍の新しい兵がかけつけてきた！'}]);spawnU(enB('c1',7,2),[[7,1],[7,3]]);spawnU(enB('c2',6,0),[[7,0],[6,1]]);}
 if(t===2){await talk([{t:'左のヴネットの村から、イングランド兵があらわれた！ 橋への道を、切ろうとしている！'},{sp:'aulon',right:1,t:'うしろへ回られるぞ！ 橋を、わたさせるな！'}]);spawnU(enH('n1',0,6,{mhp:14}),[[0,7],[1,6]]);spawnU(enH('n2',0,7,{mhp:14,mode:'goal',goal:[3,7]}),[[1,7],[0,6]]);}
 if(t===4)spawnU(enH('n3',7,7,{mhp:17}),[[7,6],[6,7]]);
 if(t===5){spawnU(enB('c3',7,4),[[7,5],[6,4]]);spawnU(enB('c4',2,0),[[4,0],[5,0]]);await talk([{sp:'jeanne',t:'ふり返らないで！ 橋まで、走って！'}]);}
 if(t===8)await talk([{sp:'flavi',right:1,t:'敵が、橋のすぐそばまで来ている。これ以上は、待てない！'},{t:'橋が上がるまで、あと2ターン！'}]);
 if(t===10){if((F.esc||0)>=BD.escN){F.rout=true;await talk(BD.escT);S.busy=false;await win();return;}await lose(BD.bLose);return;}
 S.busy=false;render();
}
function decorCO(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 for(const s of [-1,1]){const w=water(30,2.1,'#4a7c9c');w.position.set(s*16,.03,H/2-1);np(w);g.add(w);}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='L'){const q=water(.8,.6,'#6a98a8');q.position.set(p.x,.02,p.z);np(q);g.add(q);for(let i=0;i<3;i++)ad(mesh(cone(.03,.3,4),M('#6a8a3a')),p.x+rr(-.4,.4),.15,p.z+rr(-.4,.4));}
  if(c==='g'||c==='u')for(let i=0;i<4;i++)ad(mesh(box(.98,.02,.03),M('#6a4826'),0,0,0,false),p.x,.012,p.z-.36+i*.24);}
 for(const s of [-1,1]){ad(mesh(box(.08,.22,2),M('#a09888')),s*1.03,.12,H/2-1);ad(maruto(1.5,.36,'#6a5040'),s*1.5,0,H/2-2.0);}
 for(const [x,r] of [[-2.6,1.4],[2.7,1.7],[3.6,1.5]])ad(kogu(),x,-.12,H/2-.9,r,.75);
 for(const x of [-3.4,-1.9,1.9,3.4])ad(jouheki(1.5,1.0),x,0,H/2+.6);ad(hata('fr'),-1.2,0,H/2+.55,0,1.1);
 for(let i=0;i<8;i++)ad(ie(i%3),-3.6+i*1.0,0,-H/2-1.3-(i%3)*.8,rr(-.3,.3),1.0);ad(kyokai(),.4,0,-H/2-4,0,1.4);ad(hata('bu'),-1.4,0,-H/2-.5,0,1.3);ad(hata('bu'),1.6,0,-H/2-.5,0,1.3);
 for(let i=0;i<6;i++)ad(soldier('bsh',null,1),-1.6+i*.65,0,-H/2-.9-(i%2)*.5,Math.PI,1.2);
 for(let i=0;i<30;i++){const s=i%2?1:-1;ad(zoki(rr(1.2,1.9)),s*rr(W/2+1.2,W/2+8),0,rr(-H/2-3,H/2-2.8));}
}
""")
bef("const DUEL1=[","""const B14=[
 {sp:'jeanne',t:'みんな、橋へ！ あわてないで。うしろは、わたしたちが止めます！'}
];
const ESC14=[
 {t:'さいごの兵が、橋をわたりきった。町の人が、その手を引いて、門の中へ入れる。'},
 {sp:'pierre',right:1,t:'ジャネット！ つぎは、おまえだ！ 早く、橋へ！'}
];
const RAL14=[{sp:'jeanne',t:'だいじょうぶ、ふみとどまって！ みんなが、わたり終わるまで！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 compi:{id:'compi',pside:'フランス軍',name:'コンピエーニュ',era:'1430年5月',par:6,map:MAPCO,pre:B14,units:mkUnitsCO,decor:decorCO,onTurn:turnCO,needCapt:true,winH:'にがした',gcol:'#94b058',minR:.25,
  escN:4,escT:ESC14,escLose:'味方を、にがしきれなかった',bLose:'橋が上がってしまった',bHist:'<b>この時代</b>町の門やはね橋は、敵が味方にまじって入ってくる前に、閉じなければならなかった。閉じるのが早すぎれば味方を失い、おそすぎれば町を失う。',lh:{'味方を、にがしきれなかった':'<b>この時代</b>軍が引くとき、いちばんうしろで敵を止める部隊を「しんがり」という。もっともあぶない、そして、もっともほまれある役目とされた。'},eauraT:'大将のはげまし',rally:true,rallyLabel:'旗をかかげる',rallyTalk:RAL14,
  tn:{P:'草地',d:'土手道',L:'ぬかるみ',F:'林',R:'オワーズ川',g:'橋',u:'橋の出口'},top:{d:['#c4b484','#bfae7e'],L:['#7a9a5a','#769656'],R:['#4a7c9c','#467896'],g:['#a88a5a','#a48656'],u:['#e2cf86','#ddc97f']},
  tx:{d:'進みやすい',L:'進みにくい',R:'深くて、わたれない',g:'川をわたる、ただ1つの道',u:'緑の輪の兵が着くと、町へ入れる'},
  note:'敵をたおす戦いではない。緑の輪の「コンピエーニュの兵」5部隊のうち、4部隊以上を、下の橋の出口（黄色いマス）までにがそう。着いた兵は、町へ入って安全になる。ジャンヌたち4騎は、うしろと左右から来る敵を止める役目。10ターンめに、橋が上がる。',
  goal:['緑の輪の兵を、4部隊以上「橋の出口」へにがす','ジャンヌ（金の輪）が退く／緑の輪の兵を2部隊失う／10ターンめに橋が上がる'],
  fail:{unrest:{lines:[{bg:'comp:agaru',tag:['','橋の前'],sp:'aulon',right:1,t:'兵はにがした。だが、わたしたちも、もう立っていられない……。'}],msg:'兵はにがしたものの、守る側の傷が深すぎた。',hist:'じっさいの戦いでは、多くの兵が、橋と小舟で町へもどれたと伝えられる。'},senate:{lines:[{bg:'comp:agaru',tag:['','橋の前'],sp:'flavi',right:1,t:'もう待てない。橋のそばまで、敵が来ている！'}],msg:'手間どるうちに、敵が橋のそばまでせまってしまった。',hist:'じっさいには、戦いは夕方の短いあいだに終わった。'}}},
""")
rep("const LOSETIP={","const LOSETIP={compi:'緑の輪の兵は、戦わせずに、毎ターンまっすぐ橋へ進めよう。となりに敵がいると足が止まるので、ジャンヌたち4騎を、敵とのあいだにならべる。2ターンめに左からイングランド兵が来て、橋の入り口をふさごうとする。1騎か2騎を、すぐに橋の近くへもどそう。',")
chapter("next:'つぎの章：コンピエーニュ","""{short:'第14章',sub:'第14章',name:'コンピエーニュ',year:'1430年 5月23日',pre:CH14,battle:'compi',post:POST14,
  did:'ジャンヌは、コンピエーニュの町を助けに行き、敵の陣へ打って出た。押し返されると、味方をにがすためにいちばんうしろにのこり、とらえられた。',
  learn:'橋を上げたフラヴィは、町の何千人もの命をあずかっていた。ひとりを待てば、町を失うかもしれない。歴史には、どちらをえらんでも苦しい決断がある。だから、いまも人びとは、考えつづけている。',
  next:'つぎの章：ルーアンの裁判・上（準備中）'}""")
save()
