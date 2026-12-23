exec(open('chapters/lib.py').read())
rep("const KN={","""const KN={
 ric:{c:'#f2eee4',c2:'#2a2a2e',hl:'bare',hr:'#4a3a2e',hs:'bowl',be:1,w:'flag'},ris:{c:'#f2eee4',c2:'#2a2a2e',hl:'bare',hr:'#4a3a2e',hs:'bowl',be:1,w:'bare'},fas:{c:'#e8dcb8',c2:'#3a6a5a',hl:'bare',hr:'#8a8278',hs:'bowl',be:1,w:'bare'},far:{c:'#e8dcb8',c2:'#3a6a5a',hl:'bare',hr:'#8a8278',hs:'bowl',be:1,w:'flag'},tak:{c:'#b8281e',c2:'#f0c84a',hl:'bac',hr:'#6a5a4a',be:1,w:'sword'},xai:{c:'#8a2a5a',c2:'#f2eee4',hl:'bac',w:'lance'},""")
# しか
bef("/* 荷車（前 -z） */","""function sika(){return baked('sika',()=>{const g=new THREE.Group(),c='#a8703c';bx(g,.2,.22,.5,c,0,.56,0);for(const x of [-.07,.07])for(const z of [-.19,.19])bx(g,.045,.46,.05,'#8a5a30',x,.23,z);bx(g,.1,.32,.11,c,0,.78,-.27,-.45);bx(g,.1,.11,.2,c,0,.95,-.4);bx(g,.06,.06,.06,'#2a1c14',0,.93,-.51);bx(g,.08,.1,.05,'#f0e8d8',0,.62,.27);for(const s of [-1,1]){bx(g,.08,.03,.04,c,s*.08,1.02,-.34,0,0,s*.4);cy(g,.012,.016,.36,'#d8c8a4',s*.09,1.18,-.33,-.15,0,s*-.45,5);cy(g,.009,.012,.2,'#d8c8a4',s*.18,1.3,-.38,-.7,0,s*-.2,5);cy(g,.009,.012,.18,'#d8c8a4',s*.12,1.2,-.4,-.9,0,s*-.3,5);}return g;});}
""")
# 地図
bef(" const labels=[",""" R.patay=grp(route([[1.62,47.78],[1.66,47.95],[1.7,48.04]],bur(),.055),flagM(1.95,48.6,'en',1.9));R.patay.add(hring(1.7,48.05,'#ff5a3c',.55),hring(1.6,47.75,'#ffffff',.4));
""")
bef("L('ドンレミ',5.95,48.46","L('パテー',1.42,48.13,'big',.2,'patay'),L('ボージャンシー',1.55,47.6,'hl',.2,'patay'),L('オルレアン',2.12,47.8,'hl',.2,'patay'),L('ファストルフの援軍',1.75,48.35,'pv',.2,'patay'),")
rep("kawa9:cm(1.95,47.45,8,4.4),","kawa9:cm(1.95,47.45,8,4.4),patay:cm(1.75,47.62,8.6,4.8),")
rep("kawa9:'f22',","kawa9:'f22',patay:'f22',")
# 場面
bef("function scVoid()","""/* パテーの野。ri=リッシュモンが来る ta=イングランドの大将2人 base=さがす騎馬 sika=しかと長弓兵 kui=杭を打つ to=突撃 ato=夕方 mi=みとる tal=タルボットとアランソン公 */
function scPata(){seed=941;const g=new THREE.Group();const sD=sky('#64a8e4','#f6eed4','#90a860'),sE=sky('#46507e','#ec9c68','#6a6048');g.add(sD,sE);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#a6b45c');okaRow(g,7,-58,-46,-38,38,'#92a866');for(let i=0;i<34;i++)g.add(place(zoki(rr(1.6,2.6)),(i%2?1:-1)*rr(5.5,17),0,rr(-22,-3)));mugi(g,-6.5,-2.5,4,6);mugi(g,7,-1,3.6,6);kusa(g,70);
 const HG=new THREE.Group();g.add(HG);for(let i=0;i<30;i++){const x=-6+i*.42;for(const y of [0,.35]){const q=mesh(sph(.38,6,5),M(i%2?'#4f8a38':'#5a9640'),x+rr(-.1,.1),.3+y,-4.6+rr(-.15,.15));q.scale.set(1,.9,.8);HG.add(q);}}
 const P=PH(g,['base','ri','ta','sika','kui','to','ato','mi','tal']);const K=[];const rd=(k,q,c,x,z,r,o={},s=1.44)=>{const m=rider(q,c,o);place(m,x,0,z,r,s);m.userData.b=rnd()*6;P[k].add(m);if(o.go)K.push([k,m,o.go]);return m;};
 rd('base','lah','black',-.35,.4,.25,{deco:1});rd('base','xai','grey',.85,.0,-.15,{deco:1});for(const [k,c,x,z] of [['fkn','bay',-1.3,-1.1],['fk2','chest',.3,-1.7],['fk3','dun',1.6,-1.9]])rd('base',k,c,x,z,.1);
 rd('ri','ric','black',.62,.3,HR+.5,{deco:1});rd('ri','jdr','white',-.6,.35,HL-.5,{deco:1,flag:'jd'});rd('ri','alr','chest',-1.45,-1.1,HL-.4,{deco:1});for(const [x,z] of [[1.5,-1.2],[.6,-1.9],[2.0,-2.4]])rd('ri','fk3','bay',x,z,HR+.4);P.ri.add(place(hata('#f2eee4'),1.1,0,-2.4,0,1.8));
 put(P.ta,'fas',-.4,.8,HL-.5,1.5);put(P.ta,'tal',.5,.75,HR+.5,1.52);for(const [k,x,z] of [['ea',-1.2,-.7],['esh',1.25,-.6],['ec',-.4,-2.0],['ea',.6,-2.2],['esh',0,-3.2]])put(P.ta,k,x,z,Math.PI,1.42);P.ta.add(place(hata('en'),-1.2,0,-2.6,0,1.9),place(hata('sg'),.9,0,-3.0,0,1.9));
 const SK=sika();place(SK,.1,0,-1.5,2.4,1.5);P.sika.add(SK);const AH=[];for(const [k,x,z] of [['ea',-1.6,-5.4],['ec',-.8,-5.5],['eb',0,-5.4],['ed',.8,-5.5],['ea',1.6,-5.4]])AH.push(put(P.sika,k,x,z,Math.PI,1.42,.12));rd('sika','lah','black',-.95,.35,.1,{});
 for(const [k,x,z,r] of [['ea',-.7,.55,2.5],['ec',.55,.5,-2.6],['eb',-1.5,-1.0,2.8],['ed',.1,-1.4,3.1],['ea',1.4,-1.1,-2.9]]){put(P.kui,k,x,z,r,1.44);}for(const [x,z,n] of [[-.1,1.25,3],[-1.7,-.3,2],[.95,-.45,3]]){const q=kuiRow(n,.7);place(q,x,0,z,Math.PI,1.15);P.kui.add(q);}put(P.kui,'tal',1.0,-2.2,Math.PI+.3,1.5);for(let i=0;i<5;i++){const s=kuiM();place(s,-.25+i*.1,.05,-.3,0,1);s.rotation.z=1.4;P.kui.add(s);}
 rd('to','lah','black',-.35,.5,.1,{deco:1,go:11});for(const [k,c,x,z] of [['xai','grey',.75,.0,],['fkn','bay',-1.25,-.7],['fk2','chest',.05,-1.3],['fk3','dun',1.5,-1.5]])rd('to',k,c,x,z,.05,{go:11});for(const [k,x,z,r] of [['ea',-1.0,-5.6,.3],['ec',.1,-6.2,-.2],['eb',1.1,-5.8,.1],['ea',-.3,-7.2,.2],['ed',.8,-7.6,-.1]])put(P.to,k,x,z,r,1.42);for(const x of [-.8,.6]){const q=kuiRow(2,.4);place(q,x,0,-4.9,Math.PI,1.1);P.to.add(q);}
 for(const [b,x,z,rz] of [['sg',-.7,-1.2,1.42],['en',.9,-2.3,-1.4]]){const f=place(hata(b),x,.06,z,.3,1.5);f.rotation.z=rz;P.ato.add(f);}rd('ato','jdr','white',-.4,.3,.2,{deco:1,flag:'jd'});rd('ato','alr','chest',.75,.0,-.15,{deco:1});for(let i=0;i<4;i++){const q=kuiRow(2,.4);place(q,-1.6+i*1.1,0,-3.2-(i%2)*.8,Math.PI,1.1);P.ato.add(q);}
 {const n=soldier('ea');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,.28,.15,.8,-.45,1.42);q.rotation.order='YXZ';q.rotation.x=-1.25;P.mi.add(q);const j=put(P.mi,'jds',-.35,.45,HL-.5,1.4,-.16);j.rotation.order='YXZ';j.rotation.x=-.3;put(P.mi,'p2',1.15,-.1,HR+.6,1.46);const h=horse('white',1);place(h,-1.1,0,-1.5,2.2,1.45);P.mi.add(h);put(P.mi,'kos',-1.3,-.2,HL-.4,1.3);}
 put(P.tal,'aly',-.45,.8,HL-.45,1.5);put(P.tal,'tal',.5,.75,HR+.5,1.52);put(P.tal,'jds',-1.15,-.1,HL-.5,1.4);put(P.tal,'las',1.3,-.3,HR+.5,1.5);put(P.tal,'fsh',.6,-1.6,Math.PI+.2,1.42);
 const cams={base:[0,1.1,-1.6,.35,1.2,6.3],ri:[0,1.0,-.8,-.3,1.0,6.0],ta:[0,.95,-.5,.3,.9,5.6],sika:[0,1.0,-1.8,.35,1.3,6.2],kui:[0,.9,-.8,-.3,1.35,5.8],to:[0,1.05,-1.8,.35,1.05,6.0],ato:[0,1.0,-1.2,-.35,1.1,6.0],mi:[0,.75,-.4,.3,1.25,5.3],tal:[0,.95,-.5,-.3,.9,5.6]};return scRet({g,fog:['#f2ecd2',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const e=k==='ato'||k==='mi'||k==='tal';vis(HG,k==='sika');vis(sE,e);vis(sD,!e);sun.intensity=e?.6:.85;sun.color.set(e?'#ffb080':'#fff2d6');hemi.intensity=e?.54:.62;const f=e?'#d8a884':'#f2ecd2';this.fog=[f,18,80];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){K.forEach(([k,m,s])=>{if(P[k].visible)gallop(m.userData.h,t*s+m.userData.b,1);});if(P.sika.visible){const u=(t*.5)%4;SK.position.x=-1.2+u*.5;SK.position.y=Math.abs(Math.sin(t*6))*.16;SK.rotation.y=HL-.2;AH.forEach((m,i)=>{m.position.y=.12+Math.abs(Math.sin(t*5+i))*.1;});}}});}
""")
rep("jar:scJar,","jar:scJar,pata:scPata,")
# 立ち絵
bef(" louis:svgP(",""" fastolf:svgP(kao('#e0b48e',25,31)+ita('#e8dcb8','#3a6a5a')+kamiS('#8a8278','bowl')+mayu(3,3.2,'#6a6258')+me(76,.85)+hana()+siwa+kuti(-2)+hige('#8a8278',2)),
 richemont:svgP(kao('#dcac84',26,31)+ita('#f2eee4','#2a2a2e')+kamiS('#4a3a2e','bowl')+mayu(-1,3.6,'#382a20')+me(75,.9)+hana()+siwa+kuti(-1)+hige('#4a3a2e',3)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',fastolf:'ファストルフ',richemont:'リッシュモン',")
# 記録
yomi("拍車:はくしゃ 先手:せんて 本隊:ほんたい 茂み:しげみ 角笛:つのぶえ 元帥:げんすい 突撃:とつげき")
people(""" fastolf:{n:'ファストルフ',y:'John Fastolf',k:'イングランドの援軍の大将',t:'ニシンの戦いで勝った、経験ゆたかな軍人。パテーでは味方がくずれるのを見て引きあげ、「にげた」と責められた。のちに、うたがいは晴れたという。',ch:10,col:RD},
 richemont:{n:'リッシュモン',y:'Arthur de Richemont',k:'フランスの大元帥',t:'王太子のそばの人たちと争い、遠ざけられていた。それでも、自分の兵をつれて助けに来た。のちに、フランス軍を立て直す中心になる。',ch:10,col:BL}""")
chart(""" {h:700,nodes:{lahire:[70,70],alenco2:[285,70],jeanne:[180,240],richemont:[70,410],talbot:[285,410],fastolf:[285,580]},rels:[
  {a:'lahire',b:'jeanne',l:'先手をつとめる',ev:'patay',t:'ラ・イールが先手の騎馬をひきいて走り、ジャンヌは本隊とともに、あとを追った。'},
  {a:'alenco2',b:'jeanne',l:'ならんで進む',ev:'patay',t:'「よい拍車を持っていますか？」 ジャンヌの言葉に、アランソン公はおどろいた。'},
  {a:'jeanne',b:'richemont',l:'むかえ入れる',ev:'boja',t:'王太子はリッシュモンをきらっていたが、ジャンヌは、助けに来た人を追い返さなかった。'},
  {a:'jeanne',b:'talbot',l:'戦う',ev:'patay',t:'オルレアンから戦ってきたタルボットは、この日、フランス軍にとらえられた。'},
  {a:'talbot',b:'fastolf',l:'意見がぶつかる',ev:'patay',t:'タルボットは戦おうとし、ファストルフは引こうとした。負けたあと、タルボットは、見すてられたとおこった。'}]}""")
events(""" {id:'boja',ch:10,y:'1429年 6月15日〜17日',n:'橋の町を取りもどす',img:'pata:ri',t:'フランス軍は、マンの橋を取り、ボージャンシーの城を降参させた。そのとちゅう、大元帥リッシュモンが、兵をつれて合流した。'},
 {id:'patay',ch:10,b:1,y:'1429年 6月18日',n:'パテーの戦い',img:'pata:to',t:'長弓兵が杭を打ち終わる前に、フランスの騎馬がおそいかかった。イングランド軍は2000人以上を失い、タルボットもとらえられた。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH10=[
 {bg:'map:kawa9',tag:['1429年 6月15日','ロワール川'],t:'ジャルジョーを取ったフランス軍は、休まず川を下った。マンの橋を取り、つづいて、ボージャンシーの城をかこむ。'},
 {bg:'pata:ri',tag:['1429年 6月','ボージャンシー'],ev:'boja',pp:['richemont'],t:'そこへ、1000人ほどの兵をつれた軍人があらわれた。大元帥リッシュモン。王太子にきらわれ、宮廷から遠ざけられていた男である。'},
 {bg:'pata:ri',sp:'alenco2',t:'こまったことになった。わたしは王太子さまから、あの男を軍に入れるなと、命じられているのだ。'},
 {bg:'pata:ri',sp:'jeanne',t:'大元帥さま。わたしがおよびしたのではありません。でも、来てくださったのなら、よろこんでおむかえします！'},
 {bg:'pata:ri',t:'城のイングランド兵は、これを見て降参した。そのころ、ファストルフの援軍に、タルボットがくわわっていた。'},
 {bg:'pata:ta',tag:['1429年 6月17日','イングランド軍'],pp:['fastolf'],sp:'fastolf',t:'兵たちは、つづけて負けて、すっかりおびえている。いまは戦わず、パリの方へ引いて、つぎの援軍を待つべきだ。'},
 {bg:'pata:ta',sp:'talbot',right:1,t:'引くだと？ 味方の城を見すててか！ わたしは、たとえわずかな兵でも、神の助けをかりて戦う！'},
 {bg:'pata:ta',t:'けれども、ボージャンシーが降参したと知ると、イングランド軍は、北へ引きあげはじめた。'},
 {bg:'map:patay',tag:['1429年 6月18日 朝','北の平野'],t:'フランス軍は、すぐにあとを追う。だが、広い平野には森や茂みが多く、敵がどこにいるのか、まるでわからない。'},
 {bg:'pata',tag:['1429年 6月18日','パテーの近く'],sp:'jeanne',t:'アランソン公。よい拍車を持っていますか？'},
 {bg:'pata',sp:'alenco2',right:1,t:'拍車だと？ まさか、わたしたちは、背中を向けてにげることになるのか？'},
 {bg:'pata',sp:'jeanne',t:'いいえ、にげるのは敵のほうです。追いかけるために、よい拍車がいるんですよ。たとえ雲にぶら下がっていたって、つかまえてみせます！'},
 {bg:'pata',t:'先手は、ラ・イール。足の速い馬に乗った騎士たちをつれて、敵をさがしに出た。ジャンヌは先頭を走りたがったが、このときは、うしろの本隊にのこされた。'},
 {bg:'pata:sika',tag:['1429年 6月18日 午後','パテーの近く'],t:'そのとき、馬の音におどろいた一頭のしかが、茂みの中へ飛びこんだ。すると、だれもいないはずの茂みから、わあっと大きな声が上がった！'},
 {bg:'pata:sika',sp:'lahire',nm:'ラ・イール',t:'イングランド兵だ！ あんなところにかくれていたか。しかにさわいで、自分で居場所を教えるとは！'},
 {bg:'pata:kui',tag:['1429年 6月18日 午後','茂みのむこう'],t:'タルボットは、500人ほどの長弓兵を道のわきにならべ、待ちぶせの用意をしていた。その手には、あの、とがった杭がある。'},
 {work:'totu'}
];
const POST10=[
 {bg:'pata:ato',tag:['1429年 6月18日 夕方','パテーの野'],ev:'patay',t:'戦いは、あっというまに終わった。イングランド軍は、2000人以上を失った。フランス軍の死者は、ほんのわずかだったという。'},
 {bg:'pata:ato',t:'14年前のアジャンクールとは、まったく反対だった。どんなに強い長弓兵も、杭と、ならぶ時間がなければ、身を守れなかったのである。'},
 {bg:'pata:tal',tag:['1429年 6月18日 夕方','パテーの町'],sp:'alenco2',t:'タルボットどの。けさ、こうなると思っていましたか？'},
 {bg:'pata:tal',sp:'talbot',right:1,t:'……戦いの運というものだ。'},
 {bg:'pata:tal',t:'とらえられたタルボットは、それだけ答えた。ファストルフは、のこった兵をつれてのがれたが、「味方を見すてた」と、きびしく責められることになる。'},
 {bg:'pata:mi',tag:['1429年 6月18日 夕方','パテーの野'],bgm:'senate',t:'おくれて着いたジャンヌは、ひとりのイングランド兵が、頭を打たれてたおれているのを見た。ジャンヌは、馬をおりた。'},
 {bg:'pata:mi',bgm:'senate',t:'そして神父をよび、最後の祈りが終わるまで、その頭を、そっと支えていたという。敵も味方も、死ぬときは同じだった。'},
 {bg:'pata:ato',hero:'jeanne',tag:['1429年 6月','パテーの野'],t:'ロワール川から、イングランド軍のすがたは消えた。パリへの道も、ランスへの道も、開いたのである。ジャンヌの目は、もう、東の空を見ていた。'}
];
""")
bef("/* 上から見た野の図 */","""WORKS.totu=async function(){const W=$('#wk');W.classList.add('on');const D='<div class="wkday">先手の大将　ラ・イール</div>',B=i=>KUI2D.call?`<svg viewBox="0 0 100 70"><rect width="100" height="70" fill="#a8cfe6"/><rect y="54" width="100" height="16" fill="#a0b060"/><path d="M78 56 l10 -16 M84 56 l10 -16" stroke="#8a5e34" stroke-width="3"/>${i}</svg>`:'';
 await wkAsk(D,'先手は、200人たらずの騎馬。どうする？','敵の弓兵は、ずっと多い。だが、こちらに気づいたばかりで、杭はまだ数本しか立っていない。うしろの本隊が着くまでには、もうしばらくかかる。',[
  {k:'matu',n:'本隊が着くまで待って、いっせいに攻める',svg:B(KS2D(20,56,.8)+KS2D(44,56,.8)+'<text x="62" y="28" font-size="17" fill="#5a4632">zzz</text>')},
  {k:'ori',n:'馬をおりて、歩いて近づく',svg:B(HT2D(22,34,'#23458f','#b4bcc4',0,.9)+HT2D(42,34,'#c8762e','#b4bcc4',0,.9)+'<path d="M54 44 h12 l-5 -5 M66 44 l-5 5" stroke="#2a1c10" stroke-width="2.6" fill="none"/>')},
  {k:'ok',n:'いますぐ、馬で突撃する',svg:B(KS2D(26,56,.9)+KS2D(52,56,.9)+'<path d="M4 40 h12 M2 48 h10 M6 32 h9" stroke="#fff" stroke-width="2.4"/>')}],
  {matu:'そのあいだに、杭の列ができあがってしまう。アジャンクールで、フランスの騎士たちがどうなったか、思い出そう。',ori:'重いよろいで歩くあいだ、1分に何本も、矢がふってくる。それも、アジャンクールで見た負け方だ。'});
 await wkOk(D,'突撃だ！','長弓兵がいちばん弱いのは、ならび終わる前。人数よりも、速さだ。ラ・イールは、槍を下げ、まっ先に馬を走らせた。');W.classList.remove('on');};
""")
# 戦い
bef("function spawnU(o,alt=[])","""/* ---------- 第10章 パテー：杭が立つ前に ---------- */
const MAPPA=['FPPPPPPF','FPPPPPPF','PPPPPPPP','FFPPPPFF','FPPPPPPF','PPPPPPPP','PHHHHHHP','PPPPPPPP','PPPPPPPP','FPPPPPPF'];
function mkUnitsPA(){
 const C=(id,name,sk,col,x,y,o={})=>bu(Object.assign({side:'r',ban:null,id,name,sk,cav:1,col,x,y,mhp:24,atk:9,def:4,mov:6},o));
 const a=[C('hero','ラ・イール','lak','black',3,8,{ld:1,deco:1,mhp:34,atk:10,def:5}),C('xa','ザントライユ','xai','grey',4,8,{deco:1,mhp:30,atk:10,def:5}),C('k1','先手の騎士','fkn','bay',2,8,{ban:'fr'}),C('k2','先手の騎士','fk2','chest',5,8),C('k3','先手の騎士','fk3','dun',1,9),C('k4','先手の騎士','fkn','bay',6,9),
  enY('y1',1,4,{mhp:15}),enY('y2',2,4,{mhp:15}),enY('y3',3,4,{mhp:15}),enY('y4',4,4,{mhp:15}),enY('y5',5,4,{mhp:15}),enY('y6',6,4,{mhp:15}),
  enH('b1',3,2,{mhp:18,mode:'hold'}),enH('b2',4,3,{mhp:18,mode:'hold'}),bu({side:'e',ban:'en',id:'ta',name:'タルボット',sk:'tak',big:1,ld:1,ridge:1,x:4,y:1,mhp:40,atk:10,def:5,mov:3,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnPA(){
 const t=F.turn;S.busy=true;const Y=U.filter(u=>u.side==='e'&&!u.gone&&u.mode==='snipe');
 if(t===2&&Y.length)await talk([{t:'カーン、カーン。木づちの音がひびく。長弓兵が、いそいで杭を打ちはじめた。つぎのターンには、打ち終わってしまう！'}]);
 if(t===3&&Y.length){for(const e of Y){if(MAP[e.y][e.x]==='X')continue;setTile(e.x,e.y,'X');const p=wp(e.x,e.y),q=kuiRow(5,.86);place(q,p.x,-.6,p.z+.3,Math.PI,.82);q.traverse(o=>o.userData.noPick=1);SC.battle_patay.g.add(q);tween(.5,k=>{q.position.y=-.6+.6*k;});pop(e,'杭を立てた！','d');}await wait(500);await talk([{sp:'talbot',right:1,t:'杭が立ったぞ！ これで馬は近づけぬ。射よ！'}]);}
 if(t===5){const dn=6-Y.length;if(dn>=4){F.nige=1;await talk([{t:'北から、ファストルフの軍がかけつけてくる。だが、まっ先にもどった兵のあわてぶりを見て、「もう負けた」と思いこんだ。軍は、列をくずしてにげはじめる！'},{sp:'fastolf',right:1,t:'待て、止まれ！ ……だめだ、もう止められぬ。'}]);for(const e of U.filter(e=>e.side==='e'&&!e.gone)){e.hp=Math.max(1,e.hp-5);paint(e);pop(e,'うろたえた','s');}}
  else{await talk([{t:'北から、ファストルフの軍がかけつけてきた！ 長弓兵が、まだふみとどまっているのを見て、いきおいづいている。'}]);for(const [id,x] of [['f1',2],['f2',3],['f3',5]])spawnU(enH(id,x,0,{mhp:18}),[[x+1,0],[x-1,0],[x,1]]);}}
 if(t===7){await talk([{t:'本隊が追いついた。白い旗が、丘の上にひるがえる！'},{sp:'jeanne',t:'追いつきました！ さあ、もうひと押しです！'}]);const J=(o,alt)=>spawnU(bu(Object.assign({side:'r'},o)),alt);J({id:'jd',noatk:1,ld:0,name:'ジャンヌ',sk:'jdr',cav:1,col:'white',deco:1,ban:'jd',x:3,y:9,mhp:28,atk:0,def:5,mov:6},[[4,9],[2,9],[5,9]]);J({id:'al',name:'アランソン公',sk:'alk',cav:1,col:'chest',deco:1,ban:'fr',x:4,y:9,mhp:30,atk:9,def:5,mov:6},[[5,9],[2,9],[1,9]]);healR(4);}
 if(t===11)await talk([{t:'日がかたむいてきた。のこりは、あと2ターン！'}]);
 if(t===13){await lose(BD.bLose);return;}
 S.busy=false;render();
}
function decorPA(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 for(let i=0;i<70;i++){const s=i%2?1:-1;ad(rnd()<.2?pine(rr(1.2,1.8)):zoki(rr(1.2,2.0)),s*rr(W/2+.6,W/2+8),0,rr(-H/2-6,H/2+3));}for(let i=0;i<14;i++)ad(zoki(rr(1.3,2)),rr(-5,5),0,rr(-H/2-8,-H/2-3));
 for(let y=3;y<5;y++)for(let x=1;x<7;x++){if(y===3&&(x<2||x>5))continue;if(rnd()<.55){const p=wp(x,y),q=mesh(sph(.13,5,4),M('#5a9640'),p.x+rr(-.4,.4),.08,p.z-.42);np(q);g.add(q);}}
 for(const y of [4]){for(let i=0;i<5;i++){const p=wp(1,y),k=kuiM();ad(k,p.x+.3+i*1.2,.04,p.z-.25,rnd()*3,.7);k.rotation.z=1.45;}}
 for(let i=0;i<9;i++)ad(soldier(['esh','ea','ec'][i%3],null,1),-2.4+i*.6,0,-H/2-1.2-(i%2)*.6,Math.PI,1.2);ad(hata('sg'),-1.5,0,-H/2-1.4,0,1.4);ad(hata('en'),1.6,0,-H/2-1.4,0,1.4);
 for(const [x,z,r,h] of [[-12,-28,8,4],[2,-31,9,4.4],[14,-29,7,4]])hillAt(g,x,z,r*1.5,h*.6,'#96a86a',.5);
}
""")
bef("const DUEL1=[","""const B10=[
 {sp:'lahire',t:'フランスの騎士みんなの、14年ごしの借りを返すぞ！ 杭を打たれる前に、ふみつぶせ！'},
 {t:'先手の騎馬が、丘の上から、いっせいにかけ下りる。'}
];
const ROUT10=[
 {t:'タルボットは、拍車もつけずに馬に乗ろうとしたところを、フランスの騎士たちにかこまれた。'},
 {t:'大将を失ったイングランド軍は、ちりぢりになって、北の森へにげていく。'}
];
const RAL10=[{sp:'lahire',t:'止まるな！ 止まれば、矢の的だぞ。わしにつづけえ！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 patay:{id:'patay',pside:'フランス軍',name:'パテーの戦い',era:'1429年6月',par:7,map:MAPPA,pre:B10,units:mkUnitsPA,decor:decorPA,scene:()=>{},onTurn:turnPA,kui:true,routT:ROUT10,gcol:'#9aa858',minR:.33,
  bLose:'日がくれて、敵をにがしてしまった',bHist:'<b>この時代</b>にげる軍を追うのは、騎馬のいちばん大切な役目だった。暗くなれば、敵も味方もわからなくなり、追うことはできない。',eauraT:'大将のはげまし',rally:true,rallyLabel:'兵をはげます',rallyTalk:RAL10,ridge:true,
  tn:{P:'野原',F:'茂み',H:'丘の上',X:'杭の列'},top:{P:['#9cab58','#98a754'],H:['#a8b862','#acbc66'],X:['#a8985e','#a39359']},
  tx:{X:'馬は入れない。騎馬で攻めても、傷が小さい（攻-4）',H:'高い所から攻めると 攻+2'},
  note:'オレンジの輪の「タルボット」を退ければ勝ち。はじめは、長弓兵に杭がない。3ターンめになると、のこっている長弓兵が杭を打ち終わり、馬で攻めにくくなる。それまでに、できるだけ多くの長弓兵を退けよう。5ターンめには、ファストルフの軍がやって来る。長弓兵は、となりに味方がいると射られない。',
  goal:['オレンジの輪の「タルボット」を退ける','ラ・イール（金の輪）が退く／13ターンめに日がくれる'],
  fail:{unrest:{lines:[{bg:'pata:ato',tag:['','パテーの野'],sp:'alenco2',right:1,t:'敵は追いはらった。だが、騎士を失いすぎた……。これでは、ランスまで行けない。'}],msg:'勝つには勝ったが、のこった騎士はわずかだった。敵の土地を通って、ランスへ行く力はない。',hist:'じっさいの戦いで、フランス軍の死者は、ほんのわずかだったと伝えられる。'},senate:{lines:[{bg:'pata:ato',tag:['','パテーの野'],sp:'alenco2',right:1,t:'手間どるあいだに、敵の本隊が陣を立て直してしまった。'}],msg:'杭の前で手間どるあいだに、敵の本隊がならび終わってしまった。',hist:'じっさいには、最初の突撃で長弓兵がくずれ、敵の本隊は、ならぶひまもなかった。'}}},
""")
rep("const LOSETIP={","const LOSETIP={patay:'1ターンめから、2騎で1つの長弓兵にとなり合おう。となりに味方がいれば、長弓兵は射てこない。5ターンめまでに4部隊以上を退けると、ファストルフの軍はにげだす。傷ついた騎士は、丘のうしろまで下げよう。',")
chapter("next:'つぎの章：パテー","""{short:'第10章',sub:'第10章',name:'パテー',year:'1429年 6月15日〜18日',pre:CH10,battle:'patay',post:POST10,
  did:'ラ・イールの騎馬が、長弓兵が杭を打ち終わる前におそいかかり、イングランド軍をやぶった。タルボットはとらえられ、ロワール川のまわりから敵が消えた。',
  learn:'長弓と杭は、守りをかためて待つときに、おそろしく強い。だが、用意する時間がなければ、力を出せなかった。フランス軍は、アジャンクールの負けから、「待たずに攻める」ことを学んでいたのである。',
  next:'つぎの章：ランスの戴冠（準備中）'}""")
save()
