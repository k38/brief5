exec(open('chapters/lib.py').read())
rep("const SP_={","const SP_={lad:{c:'#f0ece0',hr:'#5a4430'},")
rep("const KN={","const KN={war:{c:'#c8281e',c2:'#f0c84a',hl:'bare',hr:'#5a4a3a',hs:'bowl',be:1,w:'bare'},")
yomi("墓地:ぼち 火刑:かけい 罪:つみ 十字架:じゅうじか 項目:こうもく 医者:いしゃ 神父:しんぷ 広場:ひろば")
rep("['位','牢',","['位','罪','牢',")
# 妖精の木に、母だけの場面
rep("const cams={base:[0,1.0,-.7,-.35,1.0,6.0]};return scRet({g,fog:['#eef2dc',18,95],cams,update(t)","const e=put(g,'rom',-.3,-.2,.1,1.42),f=put(g,'jac',.6,-.5,.0,1.48);const cams={base:[0,1.0,-.7,-.35,1.0,6.0],haha:[0,1.05,-1.2,.3,1.0,6.0]};return scRet({g,fog:['#eef2dc',18,95],cams,on(v){const h=v==='haha';[a,b,c,d,FL].forEach(o=>vis(o,!h));vis(e,h);vis(f,h);},update(t)")
# 牢の場面を足す
rep("const P=PH(g,['base','toi','syoki','rou','siro','kosho']);","""const P=PH(g,['base','toi','syoki','rou','siro','kosho','byo','fuku','asa']);
 {const n=soldier('jop');n.rotation.y=Math.PI;const q=new THREE.Group();q.add(n);place(q,-1.5,.44,-1.6,-Math.PI/2,1.3);q.rotation.order='YXZ';q.rotation.x=-1.5;P.byo.add(q);put(P.byo,'p1',-.35,-1.1,HR+.5,1.44);put(P.byo,'war',.45,.2,HR+.5,1.5);put(P.byo,'esh',1.6,-1.2,HR+.4,1.42);}
 put(P.fuku,'jop',-.45,.45,Math.PI-.35,1.38);put(P.fuku,'cau',.6,.45,HR+.55,1.52);put(P.fuku,'man',1.3,-.4,HR+.5,1.44);put(P.fuku,'lad',.35,-1.0,Math.PI+.3,1.44);{const d=new THREE.Group();bx(d,.62,.05,.42,'#d8d0bc',0,0,0);bx(d,.3,.05,.3,'#c8bfa8',.05,.05,0);place(d,-1.3,.4,-1.6,.2,1.2);P.fuku.add(d);}
 {const j=put(P.asa,'jne',-.4,.5,HL-.45,1.36,-.16);j.rotation.order='YXZ';j.rotation.x=-.16;}put(P.asa,'lad',.4,.45,HR+.45,1.46);{const t=torch();place(t,.95,.9,-.6,0,1.1);P.asa.add(t);P.asa.userData.t=t;}glowL(P.asa,-.2,2.0,1.6,1.0,7,'#ffd8a8');glowL(P.asa,-.9,2.6,-1.6,1.1,6,'#d8e4ff');
 for(const k of ['byo','fuku'])glowL(P[k],-.5,2.2,1.6,.95,7,'#c8d4ec');""")
rep("kosho:[0,.9,-.3,-.3,.85,5.4]};\n return scRet({g,fog:['#4a4038'","kosho:[0,.9,-.3,-.3,.85,5.4],byo:[-.45,.85,-.9,.3,1.2,5.4],fuku:[0,.9,-.4,-.25,.95,5.4],asa:[0,.85,-.4,.3,.95,5.2]};\n return scRet({g,fog:['#4a4038'")
rep("const c=k==='rou',r=k==='siro'","const c=k==='rou'||k==='byo'||k==='fuku'||k==='asa',r=k==='siro'")
rep("if(P.rou.visible)P.rou.userData.t.userData.f.scale.y=.26*(1+.25*Math.sin(t*11));","if(P.rou.visible)P.rou.userData.t.userData.f.scale.y=.26*(1+.25*Math.sin(t*11));if(P.asa.visible)P.asa.userData.t.userData.f.scale.y=.26*(1+.2*Math.sin(t*9));")
# 外の場面：墓地・広場・川の夕ぐれ
bef("function scVoid()","""/* 1431年5月。base=教会の墓地 syo=署名 hiro=広場の人びと（十字架だけ） yu=川の夕ぐれ */
function scGoge(){seed=1011;const g=new THREE.Group();const sD=sky('#8aa8c4','#efe6d2','#8a9a78'),sG=sky('#8a94a4','#d8d4cc','#8a8478'),sE=sky('#3e4676','#ec9c68','#4a4a58');g.add(sD,sG,sE);const sun=dayL(g,{sp:[-6,9,6]}),hemi=g.children.find(o=>o.isHemisphereLight);
 const B=new THREE.Group(),H=new THREE.Group(),Y=new THREE.Group();g.add(B,H,Y);
 /* 墓地 */flatGround(B,'#93a868');B.add(place(kyokai(1),0,0,-15,0,3.2));for(let i=0;i<9;i++)B.add(place(jouheki(2.3,1.3,'#b8ae98'),-9.2+i*2.3,0,-9.5));for(let i=0;i<12;i++){const c=new THREE.Group();bx(c,.09,.72,.09,'#b4ac9a',0,.36,0);bx(c,.42,.09,.09,'#b4ac9a',0,.5,0);place(c,(i%2?1:-1)*rr(2.3,5),0,rr(-7,-2),rr(-.2,.2),1.1);B.add(c);}for(const [x,z] of [[-4.5,-7],[4.8,-6.5],[-6,-3]])B.add(place(zoki(2.3),x,0,z));
 {const t=new THREE.Group();bx(t,3.4,.5,1.7,'#7a5636',0,.25,0);for(let i=0;i<8;i++)bx(t,.4,.03,1.7,i%2?'#94703e':'#a07c4c',-1.45+i*.415,.515,0);place(t,0,0,-3.6);B.add(t);}
 /* 広場：石だたみと家なみ */flatGround(H,'#a09684');for(let i=0;i<90;i++)H.add(mesh(box(rr(.25,.5),.012,rr(.2,.36)),M(i%2?'#90866f':'#b0a68e'),rr(-4,4),.005,rr(-9,3),false));for(let i=0;i<8;i++)H.add(place(mati(i%4),-6.6+i*1.9,0,-11.5,0,2.4));for(const s of [-1,1])for(let i=0;i<4;i++)H.add(place(mati((i+(s>0?1:0))%4),s*4.6,0,-2.5-i*2.1,-s*Math.PI/2,2.2));H.add(place(kyokai(),2.6,0,-15.5,0,3.0));
 /* 川の夕ぐれ */flatGround(Y,'#5e6a4a');{const w=water(120,22,'#7a7a92');w.position.set(0,.03,-15);Y.add(w);const r=mesh(box(.9,.01,20),M('#f0b080'),1.0,.05,-15,false);r.material=r.material.clone();r.material.transparent=true;r.material.opacity=.4;Y.add(r);Y.add(mesh(box(120,.5,8),M('#4a5448'),0,.05,-29));for(let i=0;i<14;i++)Y.add(place(mati(i%4),-13+i*2.0,.25,-28,0,1.5));Y.add(place(kyokai(1),-3,.25,-31,0,3.0));}WD=['#3a4a38','#42523e'];for(const [x,z,s] of [[-3.0,-3.4,2.6],[3.4,-4.2,2.4],[5,-2.6,2.2]])Y.add(place(zoki(s),x,0,z));WD=WD_N;kusa(Y,40);{const m=mesh(sph(1.1,14,10),BM('#ffd8a0'),1.6,3.0,-60,false);m.scale.setScalar(2.2);Y.add(m);}
 {const c=new THREE.Group();bx(c,.045,.42,.04,'#8a6238',0,.21,0);bx(c,.24,.045,.04,'#8a6238',0,.29,0);cy(c,.032,.032,.03,'#d8c8a0',0,.29,0,Math.PI/2,0,0,7);place(c,.1,0,.0,.15,1.5);Y.add(c);for(const [x,z,q] of [[-.12,.12,'#ffffff'],[.02,.2,'#f4e8c0'],[.22,.16,'#ffffff'],[.32,.05,'#e8d0e0']])Y.add(mesh(sph(.045,6,5),M(q),x,.05,z,false));}
 const P=PH(g,['base','syo','hiro','yu']);
 put(P.base,'jop',-.35,-3.2,Math.PI-.2,1.4,.52);put(P.base,'cau',.75,-3.5,Math.PI+.35,1.54,.52);put(P.base,'gak',-1.15,-3.7,HL-.6,1.46,.52);put(P.base,'man',1.4,-3.9,Math.PI+.2,1.44,.52);[['w1',-.9,.2],['h4',.1,.4],['esh',1.2,.1],['h3',-1.7,-.7],['w2',-.4,-.8],['h1',.65,-.9],['g2',1.7,-1.0],['w3',-1.2,-1.7],['esh',.2,-1.8],['h3',1.3,-1.9]].forEach(([k,x,z])=>put(P.base,k,x,z,rr(-.15,.15),1.4));
 {const t=new THREE.Group();bx(t,.95,.06,.5,'#6a4426',0,.58,0);for(const a of [-1,1])for(const b of [-1,1])bx(t,.06,.58,.06,'#5a3a22',a*.4,.29,b*.18);bx(t,.36,.012,.28,'#fbf6e4',0,.62,.02,0,-.1);for(let i=0;i<5;i++)bx(t,.25,.006,.011,'#4a4438',0,.63,-.07+i*.035,0,-.1);cy(t,.04,.05,.08,'#2a2a34',.34,.65,-.1);place(t,0,0,.5);P.syo.add(t);}put(P.syo,'jop',-.35,-.1,Math.PI-.3,1.4);put(P.syo,'man',.5,-.15,Math.PI+.35,1.46);put(P.syo,'cau',1.15,-.9,HR+.7,1.52);put(P.syo,'esh',-1.35,-.8,HL-.5,1.42);for(const [k,x,z] of [['w1',-.7,-2.4],['h4',.1,-2.6],['h3',.9,-2.5]])put(P.syo,k,x,z,Math.PI,1.4);
 [['w1',-.85,.3],['h4',-.1,.5],['h3',.7,.25],['w3',1.4,.0],['w2',-1.5,-.5],['esh',-.5,-.6],['g2',.3,-.7],['h1',1.0,-.9],['gak',-1.1,-1.6],['w1',-.2,-1.7],['ea',.6,-1.8],['h4',1.5,-1.9],['h3',-1.7,-2.6],['w2',-.7,-2.7],['p2',.2,-2.8],['h1',1.0,-2.9]].forEach(([k,x,z])=>{const m=put(P.hiro,k,x,z,rr(-.12,.12),1.4);m.rotation.order='YXZ';m.rotation.x=-.1;});put(P.hiro,'lad',.25,-3.7,.0,1.46,.1);const CX=new THREE.Group();bx(CX,.06,2.6,.06,'#7a5a34',0,1.3,0);bx(CX,.09,.95,.07,'#e8c04a',0,2.75,0);bx(CX,.58,.09,.07,'#e8c04a',0,2.92,0);sp(CX,.075,'#f6e4a0',0,2.92,.03);place(CX,.12,.2,-3.8,0,1.2);P.hiro.add(CX);
 const cams={base:[0,1.35,-2.6,.25,1.25,6.4],syo:[0,.95,-.6,-.25,1.25,5.5],hiro:[0,2.0,-3.0,-.2,.75,6.6],yu:[0,.95,-2.0,.25,1.05,5.0]};
 return scRet({g,fog:['#e8e2d2',18,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const h=k==='hiro',y=k==='yu';vis(B,!h&&!y);vis(H,h);vis(Y,y);vis(sD,!h&&!y);vis(sG,h);vis(sE,y);sun.intensity=h?.5:y?.45:.8;sun.color.set(h?'#eceae6':y?'#ffa878':'#fff2d6');hemi.intensity=h?.66:y?.5:.62;const f=h?'#d4d0c8':y?'#d09a7c':'#e8e2d2';this.fog=[f,18,y?110:75];if(scene.fog&&cur===this){scene.fog.color.set(f);scene.fog.far=this.fog[2];}},update(){}});}
""")
rep("saiban:scSaiban,","saiban:scSaiban,goge:scGoge,")
# 立ち絵
bef(" louis:svgP(",""" jeanne_d:svgP(kamiU('#5c3c26','bob')+kao('#f0c8a4',22,28)+humei('#d8d0bc','#f4efe2')+kamiS('#5c3c26','bob')+mayu(4,2.2,'#4a2f1c')+me2('#4a6a8a',76,1.15)+hana(80)+kuti(-1,94)),
 ladv:svgP(kao('#e8bc96',24,30)+`<path d="M12 170 C16 130 44 114 70 112 C96 114 124 130 128 170Z" fill="#f0ece0"/><path d="M40 112 Q70 138 100 112 L95 102 Q70 122 45 102Z" fill="#2e2a2c"/>`+`<path d="M44 68 C40 46 48 40 54 42 C60 48 80 48 86 42 C92 40 100 46 96 68 C94 58 90 56 86 56 C76 60 64 60 54 56 C50 56 46 58 44 68Z" fill="#5a4430"/>`+mayu(3,2.6,'#4a3626')+me2('#4a4a4a',75,1)+hana()+kuti(-1)),
 warw:svgP(kao('#e4b690',26,31)+ita('#c8281e','#f0c84a')+kamiS('#5a4a3a','bowl')+mayu(-1,3.4,'#3a2e24')+me(76,.9)+hana()+siwa+kuti(0)+hige('#5a4a3a',2)),
""")
rep("dunois:'デュノワ',","dunois:'デュノワ',jeanne_d:'ジャンヌ',ladv:'神父ラドヴニュ',warw:'ウォリック伯',")
# 記録
people(""" ladv:{n:'神父ラドヴニュ',y:'Martin Ladvenu',k:'ルーアンの修道士',t:'さいごの朝、ジャンヌの告白を聞いた。のちの裁判のやり直しで、ジャンヌは最後まで、声は神さまからのものだと信じていた、と語った。',ch:16,col:GD},
 warw:{n:'ウォリック伯',y:'Earl of Warwick',k:'ルーアン城をあずかるイングランドの貴族',t:'幼い王ヘンリー6世の教育係でもあった。ジャンヌが病気になると、すぐに医者をよんだ。裁判が終わる前に死なせるわけには、いかなかったのである。',ch:16,col:RD}""")
chart(""" {h:700,nodes:{warw:[70,70],manchon:[285,70],jeanne:[180,240],cauchon:[70,410],ladv:[285,410],romee:[180,580]},rels:[
  {a:'warw',b:'jeanne',l:'見はる',ev:'byouki',t:'王は、大金をはらって、ジャンヌを手に入れた。城をあずかるウォリック伯には、にがせない相手だった。'},
  {a:'manchon',b:'jeanne',l:'書きとめる',ev:'modoru',t:'さいごまで記録をつづけた書記は、ジャンヌの死のあと、1か月も泣いてすごしたという。'},
  {a:'cauchon',b:'jeanne',l:'罪をみとめさせる',ev:'syomei',t:'司教は、罪をみとめて教会にもどれば、たましいが救われると考えていた。'},
  {a:'ladv',b:'jeanne',l:'さいごの祈り',ev:'gogatu',t:'5月30日の朝、告白を聞き、広場までつきそった。'},
  {a:'romee',b:'jeanne',l:'母と娘',ev:'gogatu',t:'母は、娘に罪はないと信じつづけた。20年以上たってから、立ち上がることになる。'}]}""")
events(""" {id:'byouki',ch:16,y:'1431年 4月',n:'牢の中の病気',img:'saiban:byo',t:'ジャンヌは重い病気になったが、医者の手当てで助かった。'},
 {id:'syomei',ch:16,y:'1431年 5月24日',n:'墓地での署名',img:'goge:syo',t:'大勢の人の前で判決が読み上げられるとちゅう、ジャンヌは罪をみとめる紙に、しるしをつけた。何が書いてあったのかは、証言が食いちがっている。'},
 {id:'modoru',ch:16,y:'1431年 5月28日',n:'言葉を取り消す',img:'saiban:fuku',t:'ジャンヌは、また男の服を着ていた。そして、声は本当に神から来たものだと、あらためて言った。'},
 {id:'gogatu',ch:16,b:1,y:'1431年 5月30日',n:'ルーアンの広場',img:'goge:yu',t:'ジャンヌは、火刑によって命を終えた。19歳くらいだった。'}""")
# 台本
bef("/* 絵：丘の戦い */","""const CH16=[
 {bg:'saiban',tag:['1431年 3月の終わり','ルーアン城'],t:'これまでの問いと答えをもとに、罪だとされたことが、70もの項目にまとめられた。声のこと、男の服のこと、戦ったこと……。やがてそれは、12にしぼられる。'},
 {bg:'saiban:byo',tag:['1431年 4月','ルーアンの城の牢'],ev:'byouki',pp:['warw'],t:'4月、ジャンヌは重い病気になった。高い熱が出て、起き上がることもできない。'},
 {bg:'saiban:byo',sp:'warw',right:1,t:'よく手当てをするのだ。王は、この娘に大金をはらわれた。裁判が終わらぬうちに死なれては、こまる。'},
 {bg:'saiban:byo',sp:'jeanne_o',t:'もし、このまま死ぬのなら……どうか、教会の墓地に、うめてください。'},
 {bg:'saiban:toi',tag:['1431年 5月','ルーアン城'],sp:'cauchon',right:1,t:'なぜ、わからないのだ。教会にしたがうと言えば、たましいは救われる。わたしは、おまえをほろぼしたいのではない。'},
 {bg:'saiban:toi',sp:'jeanne_o',t:'わたしは、よいキリスト教徒です。でも、神さまに言われてしたことを、まちがいだったとは言えません。'},
 {bg:'saiban',t:'人を苦しめる道具を見せて、おどすことも行われた。使うかどうかを学者たちに聞くと、ほとんどの人が、反対した。裁く人の中にも、さまざまな思いがあった。'},
 {bg:'saiban:syoki',t:'やがて、パリ大学から返事がとどいた。「その声は、神のものではない」。フランスでいちばん学問のある人びとの答えだった。'},
 {bg:'goge',tag:['1431年 5月24日','教会の墓地'],bgm:'senate',t:'5月24日。ジャンヌは、教会の墓地につれ出された。大勢の人が見守る中で、判決が読み上げられていく。罪をみとめなければ、火刑である。'},
 {bg:'goge',bgm:'senate',sp:'cauchon',right:1,t:'さあ、ここで決めなさい。みとめるのか、みとめないのか。'},
 {bg:'goge',bgm:'senate',sp:'jeanne_o',t:'…………わかりました。教会の、言うとおりにします。'},
 {bg:'goge:syo',bgm:'senate',ev:'syomei',t:'ジャンヌは、さし出された紙に、丸と、ばつのような十字のしるしをつけた。そのとき、かすかに笑っていたという人もいる。'},
 {bg:'goge:syo',bgm:'senate',t:'紙は、ほんの数行だった、と何人もが証言している。だが、裁判の記録にのこる文は、ずっと長い。字の読めないジャンヌが、何をみとめたつもりだったのか。いまも、はっきりとはわからない。'},
 {bg:'goge:syo',bgm:'senate',t:'命は助かった。ただし、一生、牢の中でくらすこと。女の服を着て、もう二度と、男の服を着ないこと。……つれもどされたのは、教会の牢ではなく、もとの城の牢だった。'},
 {bg:'saiban:fuku',tag:['1431年 5月28日','ルーアンの城の牢'],ev:'modoru',bgm:'senate',t:'その4日後。司教たちが牢へ行くと、ジャンヌは、また男の服を着ていた。'},
 {bg:'saiban:fuku',bgm:'senate',t:'わけは、いくつも伝わっている。兵士ばかりの牢で、身を守るためだったという話。女の服を取り上げられ、ほかに着るものがなかったという話。どれが本当か、一つだけだったのかも、わからない。'},
 {bg:'saiban:fuku',bgm:'senate',sp:'jeanne_o',t:'約束が、守られなかったからです。ミサにも行けず、鉄の輪も、つけられたまま。……やさしい牢に入れてくださるなら、おとなしくして、教会の言うとおりにします。'},
 {bg:'saiban:fuku',bgm:'senate',sp:'cauchon',right:1,t:'あれから、「声」を聞いたか？'},
 {bg:'saiban:fuku',bgm:'senate',sp:'jeanne_o',t:'……はい。命がおしくて、わたしは、自分にうそをつきました。火が、こわかったんです。でも、声は、本当に、神さまから来たものです。'},
 {bg:'saiban:syoki',bgm:'senate',t:'書記のペンが、止まった。記録のはしには、小さく、こう書きこまれている。「命とりの答え」。'},
 {bg:'saiban:syoki',tag:['1431年 5月29日','ルーアン'],bgm:'senate',t:'一度みとめた罪にもどった者は、もう、ゆるされない。それが、教会のきまりだった。40人ほどの学者が集められ、多くの人が「もう一度、よく言って聞かせてから」と意見をつけた。だが、結論は、変わらなかった。'},
 {bg:'saiban:asa',tag:['1431年 5月30日 早朝','ルーアンの城の牢'],pp:['ladv'],bgm:'senate',sp:'ladv',right:1,t:'……ジャンヌ。きょう、なのだ。'},
 {bg:'saiban:asa',bgm:'senate',t:'ジャンヌは、声を上げて泣いた。長いあいだ、泣いていた。それから、神父に、静かに告白をした。'},
 {bg:'saiban:asa',bgm:'senate',sp:'jeanne_d',t:'神父さま。……わたしは今夜、どこにいるんでしょう？'},
 {bg:'saiban:asa',bgm:'senate',sp:'ladv',right:1,t:'神さまを、信じているのでしょう？'},
 {bg:'saiban:asa',bgm:'senate',sp:'jeanne_d',t:'はい。……それなら、きっと、天国にいます。'},
 {bg:'goge:hiro',tag:['1431年 5月30日 朝','ルーアンの広場'],bgm:'senate',t:'広場は、人でいっぱいだった。十字架がほしい、とジャンヌがたのむと、ひとりのイングランドの兵士が、木切れで小さな十字架を作って、手わたした。'},
 {bg:'goge:hiro',bgm:'senate',t:'さいごまで見えるように、と、教会の十字架が、高くかかげられた。見ていた人びとも、裁いた人の中にも、泣いている者がいた。'},
 {bg:'goge:yu',tag:['1431年 5月30日','ルーアン'],ev:'gogatu',bgm:'senate',t:'1431年5月30日。ジャンヌは、火刑によって、その命を終えた。19歳くらいだった。'},
 {bg:'goge:yu',bgm:'senate',t:'……'},
 {bg:'saiban:syoki',tag:['1431年 6月','ルーアン'],bgm:'senate',sp:'manchon',t:'わたしは、あれから1か月、泣いてばかりいた。……けれど、この記録だけは、のこさなければならない。あの娘の言った、そのままの言葉で。'},
 {bg:'ki:haha',tag:['1431年 夏','ドンレミの村'],bgm:'senate',t:'知らせは、ふるさとの村にもとどいた。妖精の木の下には、もう、花かざりをあむ子どもたちの声はない。'},
 {bg:'ki:haha',bgm:'senate',sp:'romee',t:'あの子は、お祈りのすきな、やさしい子だった。まちがったことなど、していません。……いつか、きっと、わかってもらえる日が来る。'},
 {bg:'ki:haha',bgm:'senate',hero:'jeannette',t:'その日が来るまでに、25年の月日がかかる。戦争は、まだ、終わっていなかった。'}
];
""")
chapter("next:'つぎの章：ルーアンの裁判・下","""{short:'第16章',sub:'第16章',name:'ルーアンの裁判・下',year:'1431年 3月〜5月30日',pre:CH16,battle:null,
  did:'ジャンヌは、墓地で一度は罪をみとめたが、4日後に、声は本当に神から来たものだと言いなおした。1431年5月30日、ルーアンで、短い一生を終えた。',
  learn:'こわくて、うそをついた。けれども、やはり本当のことを言わずには、いられなかった。ジャンヌは、おそれを知らない英雄ではなく、こわがりながら自分の言葉をえらんだ、ひとりの人だった。',
  next:'つぎの章：カスティヨン（準備中）'}""")
save()
