exec(open('chapters/lib.py').read())
# 人（jne=よろいをぬいだジャンヌ、auk=戦うドーロン、kos=小姓、ekp=神父の服を着た兵）
rep("const KN={","""const KN={
 auk:{c:'#5a7a3a',hl:'bac',hr:'#4a3828',be:1,w:'sword'},tal:{c:'#b8281e',c2:'#f0c84a',hl:'bare',hr:'#6a5a4a',hs:'bowl',be:1,w:'bare'},""")
rep("const HT_={","const HT_={kos:{c:'#3a6ab0',h:'#c8b48a',hr:'#a8743a'},")
rep("const ON={","const ON={jne:{c:'#d8d0bc',c2:'#d8d0bc',hr:'#4a3020'},")
rep("const SP_={","const SP_={ek1:{c:'#e8e0cc',st:'#8a2a3a'},ek2:{c:'#5a6a8a',st:'#e8dcc0'},")
# しくみ：地形の説明を、戦いごとに変えられるようにする
rep("<span>${TX[MAP[S.look.y][S.look.x]]}</span>","<span>${(BD.tx||{})[MAP[S.look.y][S.look.x]]||TX[MAP[S.look.y][S.look.x]]}</span>")
# 橋の場面に「矢の手紙」を足す
rep("const P=PH(g,['base','yobu']);put(P.base,'eca'","const P=PH(g,['base','yobu','ya']);put(P.ya,'jds',-.4,.8,.3,1.4);put(P.ya,'fy:draw',.4,.45,.1,1.46);put(P.ya,'p2',1.15,.3,.4,1.44);for(const [x,k] of [[-.8,'ea'],[.1,'esh'],[.8,'eb']])put(P.ya,k,x,-10.5,Math.PI,1.42,2.45);const LT=new THREE.Group();{const a=arrowM(LT,0,0,0,0,0,.5);bx(LT,.09,.05,.12,'#f6f0dc',0,.0,.04);}P.ya.add(LT);put(P.base,'eca'")
rep("yobu:[0,1.25,-1.6,.35,1.2,6.2]};return scRet({g,fog:['#e4dccc',18,70],cams,on(v){const y=v==='yobu';vis(P.yobu,y);vis(P.base,!y);},update(){}});}","yobu:[0,1.25,-1.6,.35,1.2,6.2],ya:[0,1.25,-1.6,-.35,1.2,6.2]};let t0=0;return scRet({g,fog:['#e4dccc',18,70],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);t0=-1;},update(t){if(!P.ya.visible)return;if(t0<0)t0=t;const k=((t-t0)%4.5)/1.6;LT.visible=k<1;const z=.0-k*10,y=1.25+k*1.5+Math.sin(Math.min(1,k)*Math.PI)*1.1;LT.position.set(.3-k*.25,y,z);LT.rotation.x=.35-k*.7;}});}")
# 場面
bef("function scVoid()","""/* ブーシェの家。base=ねむる oki=とび起きる yoru=戦いの夜 mati=待つ昼 */
function scBou(){seed=891;const g=new THREE.Group();g.add(sky('#201812','#30241a','#14100c'));const sun=lights(g,{hs:'#f0e2cc',hg:'#5a4634',hi:.62,sc:'#fff0d4',si:.65,sp:[-4,8,6],sr:7}),hemi=g.children.find(o=>o.isHemisphereLight);flatGround(g,'#8a6846');for(let i=0;i<14;i++)g.add(mesh(box(8,.012,.03),M('#6a4e34'),0,.006,3-i*.5,false));g.add(mesh(box(8,3.6,.2),M('#dccba6'),0,1.8,-2.8));for(const x of [-2.3,-.9,.9,2.3])g.add(mesh(box(.14,3.6,.08),M('#6a4a2e'),x,1.8,-2.66));g.add(mesh(box(8,.14,.08),M('#6a4a2e'),0,2.75,-2.65));for(const s of [-1,1])g.add(mesh(box(.2,3.6,7),M('#ccb98f'),s*2.6,1.8,0,false));
 const wd=new THREE.Group(),wl=BM('#eaf4fa');g.add(wd);wd.add(mesh(box(.9,1.0,.05),wl,0,1.75,-2.68,false));for(const q of [-.22,0,.22])wd.add(mesh(box(.03,1.0,.07),M('#5a4632'),q,1.75,-2.65,false));for(const q of [-.25,.0,.25])wd.add(mesh(box(.9,.03,.07),M('#5a4632'),0,1.75+q,-2.65,false));
 /* 寝台 */const bd=new THREE.Group();bx(bd,1.0,.34,2.0,'#6a4426',0,.17,0);bx(bd,.92,.14,1.9,'#f0e8d8',0,.4,0);bx(bd,.94,.1,1.25,'#a83a3a',0,.47,.3);bx(bd,.7,.12,.34,'#fbf6ea',0,.52,-.72);bx(bd,1.05,.95,.1,'#5a3820',0,.48,-1.02);place(bd,-1.05,0,-1.35,.0,1.05);g.add(bd);
 const st=new THREE.Group();cy(st,.03,.04,1.3,'#5a3a22',0,.65,0);sp(st,.12,'#c4ccd4',0,1.42,0,1,1.15,1);bx(st,.36,.42,.2,'#c4ccd4',0,1.02,0);for(const s of [-1,1])sp(st,.09,'#b4bcc4',s*.22,1.16,0);place(st,1.75,0,-2.1,-.3,.95);g.add(st);const HB=hata('jd');place(HB,1.15,0,-2.4,0,1.45);g.add(HB);
 const P=PH(g,['base','oki','yoru','mati']);{const n=soldier('jne');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,-1.05,.7,-1.42,0,1.3);q.rotation.x=-Math.PI/2;P.base.add(q);P.base.add(mesh(box(.88,.24,1.0),M('#b04444'),-1.05,.68,-.95));}put(P.base,'kos',.6,.55,HR+.4,1.3);put(P.base,'w1',1.2,-.5,HR+.5,1.38);
 put(P.oki,'jds',-.15,.8,Math.PI-.3,1.4);put(P.oki,'aul',.6,.55,HR+.5,1.5);put(P.oki,'kos',-.95,.35,HL-.5,1.3);put(P.oki,'w1',1.3,-.4,HR+.4,1.38);
 put(P.yoru,'jds',-.4,.8,HL-.75,1.4);put(P.yoru,'aug',.5,.65,HR+.5,1.46);{const c=new THREE.Group();bx(c,.5,.05,.4,'#6a4426',0,.52,0);for(const a of [-1,1])for(const b of [-1,1])bx(c,.04,.52,.04,'#5a3a22',a*.2,.26,b*.15);cy(c,.035,.04,.14,'#f6f0dc',0,.61,0);sp(c,.026,'#ffd070',0,.72,0,1,1.8,1);place(c,1.35,0,-.6);P.yoru.add(c);}const L=glowL(P.yoru,1.1,1.0,-.2,1.5,6,'#ffb060');
 put(P.mati,'jds',-.4,.85,HL-.5,1.4);put(P.mati,'dus',.5,.75,HR+.5,1.5);put(P.mati,'aul',1.2,-.2,HR+.4,1.46);
 const cams={base:[-.3,.75,-.9,.45,2.1,4.9],oki:[0,.9,-.3,-.3,.85,5.4],yoru:[0,.85,-.2,.3,.75,5.2],mati:[0,.9,-.3,-.3,.8,5.4]};return scRet({g,fog:['#30241a',11,32],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru';vis(HB,k!=='oki');wl.color.set(n?'#26365a':'#eaf4fa');sun.intensity=n?.18:.65;sun.color.set(n?'#8aa0ff':'#fff0d4');hemi.intensity=n?.4:.62;},update(t){if(P.yoru.visible)L.intensity=1.4+.18*Math.sin(t*8);}});}
/* サン・ルーのとりでの前。base=せめあぐねる味方 kega=傷ついた兵 fuku=神父の服の兵 ato=とりでが落ちる */
function scSanru(){seed=901;const g=new THREE.Group();const sD=sky('#6a9cd0','#f2e8d0','#88a064'),sE=sky('#4a5478','#e8a074','#6a6a58');g.add(sD,sE);const sun=dayL(g,{sp:[-6,9,6]});flatGround(g,'#94ac62');okaRow(g,6,-56,-46,-36,36,'#8aa478');for(let i=0;i<30;i++)g.add(place(zoki(rr(1.6,2.5)),(i%2?1:-1)*rr(5.5,15),0,rr(-22,-4)));g.add(mesh(box(1.7,.02,14),M('#b4a27c'),0,.012,-3.5,false));
 const F=new THREE.Group();F.add(place((()=>{const c=new THREE.Mesh(new THREE.SphereGeometry(6,18,8,0,Math.PI*2,0,Math.PI/2),M('#8aa25a'));c.scale.y=.16;c.receiveShadow=true;return c;})(),0,-.05,0));for(let i=0;i<25;i++){const a=Math.PI*(i/24)-Math.PI/2,r=4.1;const p=new THREE.Group();cy(p,.17,.19,1.5,i%2?'#7a5a36':'#6a4c2c',0,.75,0,0,0,0,7);const t=mesh(cone(.175,.34,7),M('#8a6a42'),0,1.67,0);p.add(t);if(Math.abs(i-12)>1)F.add(place(p,Math.sin(a)*r,.45,Math.cos(a)*r*.7));}F.add(place(kyokai(),.2,.8,-.6,0,2.0));F.add(place(maruto(2.6,.6,'#6a5a4a'),-2.2,.7,-.2));{const f=place(hata('en'),-2.2,3.2,-.2,0,1.5);F.add(f);F.userData.f=f;}const FR=place(hata('fr'),-2.2,3.2,-.2,0,1.5);F.add(FR);place(F,0,0,-10.5);g.add(F);smoke(g,1.2,2.6,-10.5,9,1.5);smoke(g,-1.0,2.0,-9.5,7,1.2);
 const P=PH(g,['base','kega','fuku','ato']);for(const [k,x,z,r] of [['mil',-.75,-1.2,.2],['mi2',.1,-1.6,-.1],['fy:draw',.85,-1.1,-.15],['mil',-1.4,-2.3,.1],['mi2',.55,-2.7,0],['fsh',-.4,-3.3,0]])put(P.base,k,x,z,r,1.42);for(let i=0;i<5;i++){const a=arrowM(P.base,rr(-1.4,1.4),.13,rr(-1,1),-2.3,rr(-.4,.4),.4);}
 const r1=rider('jdr','white',{deco:1,flag:'jd'});place(r1,-.35,0,.1,HL-.55,1.42);P.kega.add(r1);{const a=put(P.kega,'mi2',.5,.75,Math.PI+.3,1.42);a.rotation.order='YXZ';a.rotation.z=.12;put(P.kega,'h1',.82,.7,Math.PI+.2,1.44);}{const c=niguruma();place(c,1.0,0,-1.3,Math.PI+.3,1.25);P.kega.add(c);}put(P.kega,'auf',-1.5,-.6,HL-.4,1.4);
 put(P.fuku,'jds',-.55,.85,HL-.4,1.4);put(P.fuku,'mil',-1.15,-.1,HL-.4,1.44);put(P.fuku,'ek1',.35,.6,HR+.4,1.44);put(P.fuku,'ek2',.95,.25,HR+.4,1.46);put(P.fuku,'ek1',.55,-.6,HR+.3,1.42);
 put(P.ato,'jds',-.25,.85,Math.PI-.35,1.4);put(P.ato,'dus',.55,.6,HR+.5,1.5);for(const [k,x,z] of [['mil',-1.2,-.7],['mi2',1.25,-.8],['fy',.2,-2.2],['mil',-.7,-2.7]])put(P.ato,k,x,z,Math.PI+(x>0?.3:-.3),1.42);
 const cams={base:[0,1.2,-2.4,-.3,1.15,6.2],kega:[0,.95,-.7,.3,.95,5.9],fuku:[0,.95,-.6,-.3,.9,5.6],ato:[0,1.15,-1.6,.3,1.0,6.0]};return scRet({g,fog:['#ece4d0',18,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const a=k==='ato'||k==='fuku';vis(F.userData.f,!a);vis(FR,a);vis(sE,a);vis(sD,!a);(g.userData.smoke||[]).forEach(p=>vis(p,a));sun.intensity=a?.6:.85;sun.color.set(a?'#ffc090':'#fff2d6');const f=a?'#d8a888':'#ece4d0';this.fog=[f,18,75];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){smokeTick(g,t);if(P.kega.visible)gallop(r1.userData.h,t*6,.5);}});}
""")
rep("kawa:scKawa,","kawa:scKawa,bou:scBou,sanru:scSanru,")
# 立ち絵
bef(" louis:svgP(",""" talbot:svgP(kao('#dcac86',25,31)+ita('#b8281e','#f0c84a')+kamiS('#6a5a4a','bowl')+mayu(-1,3.4,'#4a3e34')+me(75,.85)+hana()+siwa+kuti(-1)+hige('#6a5a4a',3)),
 kosyo:svgP(kamiU('#a8743a','')+kao('#f4ccaa',22,27)+humei('#3a6ab0','#f4efe2')+kamiS('#a8743a','bowl')+mayu(2,2.2,'#7a5426')+me2('#5a7a4a',76,1.2)+hana(80)+kuti(-1,94)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',talbot:'タルボット',kosyo:'小姓ルイ',")
# 記録
yomi("小姓:こしょう 矢文:やぶみ 涙:なみだ 祭り:まつり 門:もん")
rep("['位','岸',","['位','涙','門','岸',")
people(""" kosyo:{n:'小姓ルイ',y:'Louis de Coutes',k:'ジャンヌの身のまわりの世話をする少年',t:'14〜15歳くらいの少年。小姓とは、主人のそばではたらく見習いのこと。のちに、この日あわてて起こされた話を語っている。',ch:7,col:BL},
 talbot:{n:'タルボット',y:'John Talbot',k:'イングランド軍の大将',t:'フランスでおそれられた、勇ましい軍人。町の北と西のとりでの兵をひきいていた。このあとも、長く戦いつづける。',ch:7,col:RD}""")
chart(""" {h:560,nodes:{kosyo:[70,70],aulon:[285,70],jeanne:[180,240],dunois:[70,410],talbot:[285,410]},rels:[
  {a:'kosyo',b:'jeanne',l:'世話をする',ev:'sanlu',t:'戦いが始まったことを知らせず、ジャンヌにしかられた。窓から旗を手わたした。'},
  {a:'aulon',b:'jeanne',l:'守る',ev:'sanlu',t:'いそいでジャンヌによろいを着せ、いっしょに馬を走らせた。'},
  {a:'jeanne',b:'dunois',l:'仲間になる',ev:'sanlu',t:'デュノワは、この日から、ジャンヌの力をはっきりとみとめるようになった。'},
  {a:'jeanne',b:'talbot',l:'手紙を送る',ev:'yabumi',t:'ジャンヌは、とりでのイングランド軍に、国へ帰るよう3度も手紙を書いた。'},
  {a:'dunois',b:'talbot',l:'戦う',ev:'sanlu',t:'タルボットは、サン・ルーを助けようと兵を出したが、町の軍にはばまれた。'}]}""")
events(""" {id:'sanlu',ch:7,b:1,y:'1429年 5月4日',n:'サン・ルーのとりで',img:'sanru:ato',t:'東のとりでを、およそ3時間の戦いで取った。町の東の道が開き、食べ物や兵が入りやすくなった。イングランド軍の死者は100人あまり、捕虜は40人ほどだったという。'},
 {id:'yabumi',ch:7,y:'1429年 5月5日',n:'さいごの手紙',img:'torel:ya',t:'キリスト教の祭りの日で、戦いは休みだった。ジャンヌは3通めの手紙を矢に結び、敵のとりでへ射させた。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH7=[
 {bg:'bou:mati',tag:['1429年 5月1日','ジャンヌのとまる家'],sp:'dunois',right:1,t:'ブロワへもどった軍を、わたしがつれてくる。それまで、町をたのみます。戦いは、始めないように。'},
 {bg:'bou:mati',sp:'jeanne',t:'わかりました。でも、早くしてくださいね。待つのは、にがてなんです。'},
 {bg:'orle:yoru',tag:['1429年 5月2日','オルレアンの町'],t:'ジャンヌは、馬で町のまわりを回り、敵のとりでを、自分の目でひとつひとつ見て歩いた。そのあとを、町の人が、ぞろぞろとついてくる。'},
 {bg:'kawa:kou',tag:['1429年 5月4日 朝','オルレアンの外'],t:'5月4日。デュノワが、軍をつれてもどってきた。こんどは北の岸を、敵のとりでの目の前を通って進む。それなのに、イングランド軍は、だれも出てこなかった。'},
 {bg:'bou',tag:['1429年 5月4日 昼','ジャンヌのとまる家'],pp:['kosyo'],t:'朝早くから軍をむかえに出たジャンヌは、つかれて、昼のひとねむりをしていた。家の中は、しんと静まりかえっている。'},
 {bg:'bou:oki',sp:'jeanne',bgm:'battle',t:'起きて、ドーロン！ 声が、敵のところへ行けと言っています。……でも、どこへ？'},
 {bg:'bou:oki',sp:'aulon',right:1,t:'外がさわがしい。東の門の方です。もう、戦いが始まっているようだ！'},
 {bg:'bou:oki',sp:'jeanne',t:'ルイ！ フランス人の血が流れているのに、どうして教えてくれなかったの！ 馬を、早く！'},
 {bg:'bou:oki',sp:'kosyo',right:1,t:'す、すみません！ ぼくも、知らなかったんです！'},
 {bg:'bou:oki',ev:'sanlu',t:'大将たちは、ジャンヌに知らせないまま、東のとりでサン・ルーをせめていた。ジャンヌは馬にとび乗り、わすれた旗を2階の窓から受け取ると、石だたみに火花をちらして、かけ出した。'},
 {bg:'sanru:kega',tag:['1429年 5月4日 午後','東の門の外'],t:'門の外で、ジャンヌの馬が止まった。傷ついた味方が、つぎつぎに運ばれてくる。'},
 {bg:'sanru:kega',sp:'jeanne',bgm:'senate',t:'……フランス人の血を見ると、髪がさか立つ思いがします。'},
 {bg:'sanru:kega',bgm:'senate',t:'旗をかかげて走ってきたジャンヌにとって、これが、はじめて見る本当の戦場だった。'},
 {bg:'sanru',tag:['1429年 5月4日 午後','サン・ルーのとりで'],sp:'murabito',right:1,t:'だめだ、さくが高すぎる！ 上から矢がふってくるぞ。引け、引けえ！'},
 {bg:'sanru',sp:'aulon',right:1,t:'味方が、くずれはじめています。ここで引いたら、うしろから、ねらいうちにされますぞ！'}
];
const POST7=[
 {bg:'sanru:ato',tag:['1429年 5月4日 夕方','サン・ルーのとりで'],t:'およそ3時間の戦いのすえ、とりでは落ちた。包囲が始まってから、オルレアンが敵のとりでを取ったのは、これがはじめてである。'},
 {bg:'sanru:ato',sp:'dunois',right:1,t:'知らせずに始めて、すまなかった。あなたが旗を見せたとたん、にげかけた兵が、向きを変えた。……あんなことは、見たことがない。'},
 {bg:'sanru:fuku',tag:['1429年 5月4日 夕方','とりでの教会'],sp:'murabito',t:'教会のおくに、神父が何人もかくれていました！ ……いや、待てよ。こいつら、くつが兵士のものだぞ！'},
 {work:'sinpu'},
 {bg:'bou:yoru',tag:['1429年 5月4日 夜','ジャンヌのとまる家'],bgm:'senate',t:'町じゅうの鐘が、勝利をいわって鳴りひびいた。けれども、ジャンヌは部屋で泣いていた。'},
 {bg:'bou:yoru',sp:'jeanne',bgm:'senate',t:'イングランドの人たちも、たくさん死にました。お祈りをする時間も、なかったんです……。'},
 {bg:'bou:yoru',sp:'pasq',right:1,bgm:'senate',t:'では、その人たちのためにも、いっしょに祈りましょう。'},
 {bg:'torel:ya',tag:['1429年 5月5日','橋の上'],ev:'yabumi',pp:['talbot'],t:'つぎの日は、キリスト教の大切な祭りの日。戦いは休みになった。ジャンヌは、3通めの手紙を書かせ、矢に結んで、敵のとりでへ射させた。'},
 {bg:'torel:ya',sp:'jeanne',t:'読みなさい、知らせです！ 手紙は、これが最後です！'},
 {bg:'torel:ya',t:'返ってきたのは、ひどい悪口だけだった。ジャンヌは涙を流し、それから、顔を上げた。のこるは、川のむこう。橋のとりで、トゥレルである。'}
];
""")
bef("/* 上から見た野の図 */","""WORKS.sinpu=async function(){const W=$('#wk');W.classList.add('on');const D='<div class="wkday">とりでの教会</div>';
 await wkAsk(D,'神父の服を着た、敵の兵をどうする？','教会にあった服を着て、神父のふりをしていたらしい。味方の兵は、なかまを殺されて、いきり立っている。武器は、もう持っていない。',[
  {k:'yaru',n:'だまそうとしたばつに、ここで切る',svg:YO2D('<path d="M50 8 V44 M38 38 h24 M50 44 v10" stroke="#8a929a" stroke-width="5"/>')},
  {k:'nige',n:'そのまま、とりでの外へにがす',svg:YO2D('<path d="M20 58 V20 h22 v38z" fill="#6a4c2c"/>'+HT2D(66,34,'#e8e0cc','#5a4636',0,1)+'<path d="M78 34 h12 l-5 -5 M90 34 l-5 5" stroke="#2a1c10" stroke-width="2.6" fill="none"/>')},
  {k:'ok',n:'捕虜にして、町へつれて帰る',svg:YO2D(HT2D(32,34,'#e8e0cc','#5a4636',0,1)+HT2D(54,34,'#c4ccd4','#5c3c26',0,1)+'<path d="M72 58 V32 h20 v26z M72 32 l10 -12 l10 12z" fill="#cfc6b2"/>')}],
  {yaru:'武器をすてた人を殺すのは、戦いではない。ジャンヌが、いちばんきらうことだ。',nige:'となりのとりでへもどって、また矢を射てくる。つぎに傷つくのは、町の人かもしれない。'});
 await wkOk(D,'命を助ける！','「教会の人から、何かをうばってはいけません」 ジャンヌは、わざとそう言ってかばい、自分のとまる家まで、無事に送りとどけさせたという。');W.classList.remove('on');};
""")
# 戦い
bef("function spawnU(o,alt=[])","""/* ---------- 第7章 サン・ルー：さくをこわして、とりでを取る ---------- */
const MAPSL=['FQQQQQQF','FQzzzzQF','FYPPPPYF','PYPPPPYP','PQYYYYQP','PoooooPP','PPPPPPPP','PPPPPPPF','FPPPPPPP','PPPPPPPP'];
function mkUnitsSL(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o));
 const a=[R({id:'m1',name:'オルレアンの町の兵',sk:'mil',ban:'or',x:2,y:6,mhp:26,atk:8,def:5,mov:4}),R({id:'m2',name:'オルレアンの町の兵',sk:'mi2',x:4,y:6,mhp:26,atk:8,def:5,mov:4}),R({id:'k1',name:'フランスの騎士',sk:'fsh',ban:'fr',x:5,y:7,mhp:27,atk:9,def:5,mov:4}),R({id:'k2',name:'フランスの騎士',sk:'fs3',x:1,y:7,mhp:27,atk:9,def:5,mov:4}),R({id:'g1',name:'弓兵',sk:'fy',x:3,y:7,mhp:20,atk:6,def:3,mov:4,pila:7,sling:true}),
  enH('e1',3,5,{mhp:15}),enH('e2',5,5,{mhp:15}),enH('e3',3,3,{mode:'hold'}),enH('e4',4,2,{mode:'hold'}),bu({side:'e',ban:'en',id:'tc',name:'とりでの隊長',sk:'eca',big:1,ld:1,x:3,y:2,mhp:24,atk:8,def:5,mov:3,mode:'hold'}),enY('y1',2,3,{mhp:12,bow:3}),enY('y2',5,3,{mhp:12,bow:3})];
 a.forEach(u=>{u.hp=u.mhp;if(u.id==='m1'||u.id==='m2')u.hp-=5;u.done=false;u.gone=false;});return a;
}
async function turnSL(){
 const t=F.turn;S.busy=true;const R=(o,alt)=>spawnU(bu(Object.assign({side:'r',ban:null},o)),alt),E=(u,alt)=>spawnU(u,alt);
 if(t===2){await talk(T7A);R({id:'hero',ld:1,noatk:1,name:'ジャンヌ',sk:'jdr',cav:1,col:'white',deco:1,ban:'jd',x:3,y:9,mhp:26,atk:0,def:5,mov:5},[[4,9],[2,9],[5,9]]);R({id:'au',name:'ドーロン',sk:'auk',big:1,x:4,y:9,mhp:28,atk:9,def:5,mov:4},[[5,9],[2,9],[1,9]]);R({id:'k3',name:'フランスの騎士',sk:'fs2',x:2,y:9,mhp:24,atk:9,def:5,mov:4},[[1,9],[5,9],[6,9]]);}
 if(t===5){await talk(T7B);E(enH('f1',0,7,{mhp:15}),[[0,6],[0,9],[1,8]]);E(enH('f2',0,9,{mhp:15}),[[1,9],[0,6],[1,8]]);}
 if(t===6){await talk(T7C);R({id:'du',name:'デュノワ',sk:'duk',cav:1,col:'black',deco:1,ban:'or',x:6,y:9,mhp:28,atk:9,def:5,mov:5},[[7,9],[5,9],[7,8]]);R({id:'k4',name:'フランスの騎士',sk:'fkn',cav:1,col:'bay',x:7,y:9,mhp:22,atk:8,def:5,mov:5},[[7,8],[5,9],[6,8]]);}
 if(t===13)await talk([{sp:'dunois',right:1,t:'日がかたむいてきた。あと2ターンで、暗くなってしまうぞ！'}]);
 if(t===15){await lose(BD.bLose);return;}
 S.busy=false;render();
}
function decorSL(g){
 const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,c=1)=>{place(o,x,y,z,r,c);np(o);g.add(o);return o;};
 const sk=(n,w,h=.78)=>{const f=new THREE.Group();for(let i=0;i<n;i++){const u=-w/2+w*(i+.5)/n;cy(f,w/n*.42,w/n*.47,h,i%2?'#7a5a36':'#6a4c2c',u,h/2,0,0,0,0,6);f.add(mesh(cone(w/n*.43,.17,6),M('#8a6a42'),u,h+.08,0));}return f;};
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='Y'){const q=new THREE.Group();const s=sk(5,.98);const side=x===1||x===6;s.rotation.y=side?Math.PI/2:0;q.add(s);for(const v of [.25,.52]){const b=side?bx(q,.05,.05,.98,'#8a6a42',.1,v,0):bx(q,.98,.05,.05,'#8a6a42',0,v,.1);}q.position.set(p.x,0,p.z+(side?0:.2));np(q);g.add(q);STK[key(x,y)]=q;}
  if(c==='Q'&&y===4){ad(sk(5,.98,1.0),p.x,0,p.z+.2);ad(mesh(box(.86,.5,.7),M('#8a7650'),0,.25,0),p.x,0,p.z);}
  if(c==='o')for(let k=0;k<2;k++){const m=mesh(box(.96,.02,.16),M('#5a4a30'),p.x,.01,p.z-.2+k*.4,false);np(m);g.add(m);}}
 for(let x=1;x<7;x++){const p=wp(x,0);ad(sk(5,.98,1.05),p.x,0,p.z-.3);}for(const x of [1,6]){const p=wp(x,1);const s=sk(5,.98,.95);ad(s,p.x,0,p.z,Math.PI/2);}
 ad(kyokai(),.1,0,-H/2+.45,0,.92);ad(maruto(1.7,.4,'#6a5a4a'),-1.7,0,-H/2+.55);ad(hata('en'),-1.7,1.7,-H/2+.55,0,1.1);ad(maruto(1.4,.36,'#6a5a4a'),1.85,0,-H/2+.55);ad(tento('#e8e0cc','#8a3a30'),2.3,0,-H/2+1.5,0,.55);
 for(let i=0;i<62;i++){const s=i%2?1:-1;ad(rnd()<.25?pine(rr(1.2,1.8)):zoki(rr(1.2,1.9)),s*rr(W/2+.6,W/2+8),0,rr(-H/2-6,H/2+3));}for(let i=0;i<14;i++)ad(zoki(rr(1.3,1.9)),rr(-4,4),0,rr(-H/2-6,-H/2-1.4));
 for(const [x,z,r,h] of [[-12,-28,8,4],[3,-31,9,4.4],[14,-29,7,4]])hillAt(g,x,z,r*1.5,h*.7,'#8aa274',.5);
}
""")
bef("const DUEL1=[","""const B7=[
 {t:'とりでは、丸太のさくで、ぐるりとかこまれている。味方は、さくの前で足を止められ、傷つく者ばかりがふえていく。'},
 {sp:'murabito',t:'さくをこわせ！ 丸太をたおせば、中へ入れるぞ！'}
];
const T7A=[
 {t:'そのとき、うしろから、ひづめの音がひびいた。白い旗だ！'},
 {sp:'jeanne',t:'にげないで！ とりでは、かならず取れます。わたしの旗についてきて！'}
];
const T7B=[
 {sp:'talbot',right:1,t:'サン・ルーを見すてるな！ 北のとりでから兵を出せ。フランス軍を、うしろからつくのだ！'}
];
const T7C=[
 {sp:'dunois',right:1,t:'敵の助けは、わたしたちが引き受けた！ あなたたちは、とりでを！'}
];
const CAPT7=[
 {t:'味方が、教会の前へなだれこんだ。フランスの旗が、とりでの上に立つ。'},
 {sp:'aulon',right:1,t:'取ったぞ！ サン・ルーは、われらのものだ！'}
];
const RAL7=[{sp:'jeanne',t:'もう少しです！ さくのむこうに、あと少しで手がとどきます！'}];
""")
rep("const BATTLES={\n","""const BATTLES={
 sanlu:{id:'sanlu',pside:'フランス軍',name:'サン・ルーのとりで',era:'1429年5月',par:9,map:MAPSL,pre:B7,units:mkUnitsSL,decor:decorSL,onTurn:turnSL,capt:'z',captN:2,captPop:'教会の前に着いた',captT:CAPT7,stakes:true,stakeN:'さくをこわす',stakeP:'さくをこわした！',winH:'とりでを取った',gcol:'#86a458',minR:.35,
  bLose:'日がくれて、とりでを取れなかった',bHist:'<b>この時代</b>夜は、味方と敵の見分けがつかない。そのため、日がくれると、戦いをやめて引きあげるのがふつうだった。',eauraT:'隊長のはげまし',rally:true,rallyLabel:'旗をかかげる',rallyTalk:RAL7,
  tn:{P:'野原',F:'林',Q:'高いさく',Y:'丸太のさく',o:'空堀',z:'教会の前'},top:{Q:['#8a7650','#867250'],Y:['#8a7a52','#86764e'],o:['#75603e','#705b3a'],z:['#e2cf96','#ddc98f']},
  tx:{Q:'通れない。こわせない',Y:'通れない。となりから「さくをこわす」ことができる',o:'進みにくい・守-1',z:'味方の2部隊が入ると勝ち'},
  note:'丸太のさくのとなりへ行くと、「さくをこわす」ことができる（その部隊の行動は終わる）。こわれた所から中へ入り、おくの「教会の前」（黄色いマス）に2部隊が着けば勝ち。長弓兵は、さくの中から3マス先まで射てくる。空堀の中では、守りが弱くなる。戦いのとちゅうで、敵にも味方にも、助けが来る。15ターンめには日がくれて、負けになる。',
  goal:['「教会の前」（黄色いマス）に、2部隊を入れる（敵をすべて退けても勝ち）','ジャンヌ（金の輪）が退く／15ターンめに日がくれる'],
  fail:{unrest:{lines:[{bg:'sanru:kega',tag:['','東の門の外'],sp:'dunois',right:1,t:'とりでは取った。だが、傷ついた者が多すぎる……。これでは、つぎのとりでをせめられない。'}],msg:'とりでは取ったものの、のこった兵はわずかだった。これでは、包囲をやぶれない。',hist:'じっさいの戦いは、およそ3時間つづいた。フランス軍の損害は、それほど多くなかったといわれる。'},senate:{lines:[{bg:'sanru:kega',tag:['','東の門の外'],sp:'dunois',right:1,t:'日が落ちる。敵の助けが、大軍になってもどってくるぞ！'}],msg:'さくの前で手間どるあいだに、北のとりでから、敵の大軍が着いてしまった。',hist:'じっさいには、助けに来たイングランド兵は、町から出た軍を見て引き返している。'}}},
""")
rep("const LOSETIP={","const LOSETIP={sanlu:'まず、さくの外にいる敵を2部隊でかこもう。そのあと、2か所以上のさくを同時にこわすと、敵の守りが分かれる。ジャンヌは、うしろから来る敵に近づけず、せめる味方のとなりに置こう。',")
chapter("next:'つぎの章：サン・ルーのとりで","""{short:'第7章',sub:'第7章',name:'サン・ルーのとりで',year:'1429年 5月1日〜5日',pre:CH7,battle:'sanlu',post:POST7,
  did:'ジャンヌは、知らされずに始まった戦いへかけつけ、くずれかけた味方を立ち直らせた。オルレアンの東のとりでサン・ルーを取り、町への道を開いた。',
  learn:'ジャンヌは、剣をふるって強かったわけではない。「もうだめだ」と思った人たちの前に、にげずに立ちつづけた。そして戦いのあと、敵の死にも涙を流した。勇気とやさしさは、同じ人の中に、いっしょにあった。',
  next:'つぎの章：トゥレル（準備中）'}""")
save()
