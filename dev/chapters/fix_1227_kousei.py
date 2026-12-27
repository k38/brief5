import re
F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
def arr(name):
    i=S.index('const '+name+'=[\n');j=S.index('\n];',i);return i,j+3,S[i:j].split('\n')[1:]
def ln(L,key):
    r=[x for x in L if key in x];assert len(r)==1,(key,len(r));return r[0].rstrip(',')
def put(name,L):
    global S
    i,j,_=arr(name);S=S[:i]+'const '+name+'=[\n'+',\n'.join(x.rstrip(',') for x in L)+'\n];'+S[j:]
P=arr('PRO')[2];C1=arr('CH1')[2];C3=arr('CH3')[2];C4=arr('CH4')[2];C5=arr('CH5')[2];C6=arr('CH6')[2]
g=lambda L:(lambda k:ln(L,k))
p,c1,c3,c4,c5,c6=map(g,(P,C1,C3,C4,C5,C6))
# ---------- 番外：長弓の側から ----------
i0=P.index(next(x for x in P if "bg:'map:crecy'" in x));i1=P.index(next(x for x in P if 'たどり着けなかった' in x))
BAN=[" {bg:'map:two',tag:['1337年〜','百年戦争'],ev:'hajimari',pp:['edward','philippe','igirisu','furansu'],t:'これは、ジャンヌの時代より前の話。ここからは、敵だったイングランドの側の目で、長弓の戦いを見てみよう。1337年に始まった戦争で、海をわたってきたのは、王エドワード3世だった。'}"]
BAN+=P[i0:i1+1]
if 'taichou' not in BAN[-1]: BAN.append(next(x for x in P if "sp:'taichou'" in x))
BAN.append(" {bg:'map:two',tag:['14世紀の後半','イングランドとフランス'],t:'そのあと、フランスは少しずつ土地を取りもどし、戦いは長い休みに入った。だが、クレシーから69年。ジャンヌが3歳ごろのことである。'}")
BAN+=C1
put('CH1',BAN)
# ---------- 序章 ----------
put('PRO',[
" {bg:'map:west',tag:['今から600年ほど前','ヨーロッパの西'],t:'せまい海をはさんで、2つの国が向かい合っていた。北の島のイングランド。そして、大陸のフランス。この2つの国は、もう90年近くも、戦いと休みをくり返していた。'}",
" {bg:'map:domr',tag:['1425年ごろ','ドンレミ'],t:'戦いのつづくフランスの、東のはずれ。ムーズ川のほとりに、ドンレミという小さな村があった。'}",
" {bg:'mura:uti',tag:['1425年ごろ','ドンレミの村'],hero:'jeannette',t:'――ジャンヌ・ダルク。のちに、この戦いの流れを変える人である。けれども、いまはまだ、だれもそのことを知らない。'}",
c3('この村の農家の娘').replace("tag:['1420年代','ドンレミの村'],","").replace("ジャンヌは、この村の農家の娘。","13歳くらいのジャンヌは、この村の農家の娘。"),
c3('まあ、きれいに'),c3('えへへ。'),c3('妖精の木'),c3('また教会へ行くの'),c3('うん、すぐもどるから'),
c3('子どものけんかだけではなかった'),c3('家畜がいなければ'),
c3('さいわい、領主の女性'),
" {bg:'mura:uti',sp:'jeannette',right:1,t:'ねえ、お父さん。イングランドの王さまは、どうして海をこえて、フランスに攻めてくるの？'}",
" {bg:'hall',fb:1,tag:['1328年','フランスの王宮'],pp:['charles4'],sp:'jacques',t:'ことの起こりは、100年ほど前だ。フランスの王さまが、息子のないまま、なくなってしまった。'}",
" {bg:'hall:phi',fb:1,ev:'keisyo',pp:['philippe','furansu'],sp:'jacques',t:'貴族たちは、いとこのフィリップさまを、つぎの王にえらんだ。ところが……。'}",
" {bg:'hall:edo',fb:1,tag:['1337年','イングランドの王宮'],ev:'hajimari',pp:['isabelle','edward','igirisu'],sp:'jacques',t:'なくなった王さまの妹は、イングランドへとついでいてな。その息子のエドワード王が、「フランスの本当の王は、わたしだ」と言いだしたんだ。'}",
" {bg:'crecy:ato',fb:1,tag:['1346年','クレシーの丘'],sp:'jacques',t:'イングランドの兵は、背たけより長い弓を使う。クレシーの丘では、フランスのほこる騎士たちが、その矢の前に、つぎつぎとたおれたそうだ。'}",
" {bg:'mura:pest',fb:1,tag:['1348年','フランスの村'],ev:'pest',sp:'romee',t:'それから、ペストというおそろしい病気もはやったの。おばあさんの、そのまたおばあさんのころよ。3人にひとりが、なくなったんですって。'}",
" {bg:'map:f22',tag:['1425年','いまのフランス'],sp:'jacques',t:'それでも、戦いはおわらん。いまでは、北はイングランド、東はその味方のブルゴーニュ公のものだ。王太子さまにのこったのは、川から南だけになってしまった。'}",
" {bg:'mura:uti',tag:['1425年','ドンレミの村'],sp:'jeannette',right:1,t:'……だれも、おわらせてくれないの？'}",
" {bg:'mura:uti',sp:'jacques',t:'王さまたちの争いは、わしらには、どうにもならんさ。さあ、日がくれる前に、羊を小屋に入れておいで。'}",
c3('夏の昼のことである').replace('ジャンヌが13歳くらいの、夏の昼のことである。','その夏の、ある昼のことである。'),
c3('父の庭にいたときでした'),c3('声は、よい行いをして'),c3('とんでもないことを言うように'),
c3('わたしは、ただの村の娘です'),
])
# ---------- 第1章 ドンレミの村 ----------
put('CH3',[
c3('いやな夢を見た').replace("bg:'mura:uti'","bg:'mura:uti'"),
c3('お父さんには、まだ言えない'),
" {bg:'map:meuse',tag:['1428年 5月','ムーズ川のほとり'],t:'ジャンヌは16歳くらいになっていた。ある日、村を出て、親せきのラクサールの家へ行き、だれにも言えなかったことを、うち明けたのである。'}",
c4('ジャンヌ、本気なのか'),c4('お願い、おじさん'),c4('荒っぽい軍人だった'),c4('神さまのお使いで来ました。わたしを'),c4('わっはっは'),
" {bg:'vau:haru',t:'まわりの兵たちも、声を上げてわらった。ジャンヌは、村へ帰るしかなかった。'}",
" {bg:'mura:uti',tag:['1428年 6月','ドンレミの村'],sp:'hauviette',t:'ねえ、ジャネット。となりのマクセ村の人たちは、どうしてブルゴーニュ公の味方なの？ 同じフランス人なのに。'}",
" {bg:'mura:uti',sp:'murabito',right:1,t:'それはな、イングランドが攻めてくる前から、フランスの中で、けんかが始まっていたからさ。'}",
" {bg:'hall:cho',fb:1,tag:['1407年','パリの王宮'],pp:['louis','jean'],sp:'murabito',right:1,t:'王さまが、重い心の病になられてな。かわりに国を動かそうと、王の弟のオルレアン公と、いとこのブルゴーニュ公が、にらみ合ったんだ。'}",
" {bg:'paris:yoru',fb:1,tag:['1407年 冬','パリの夜道'],ev:'yoru1407',sp:'murabito',right:1,t:'ある夜、オルレアン公が、帰り道で殺された。命じたのは、ブルゴーニュ公だったんだよ。'}",
" {bg:'map:futatsu',fb:1,tag:['それから','まっ二つのフランス'],ev:'futatsu',sp:'murabito',right:1,t:'それからは、しかえしの、くり返しさ。貴族も町も、2つに分かれてしまった。片方の人たちが、いま、王太子さまをささえている。'}",
" {bg:'map:meuse',tag:['1428年 6月','ドンレミのまわり'],t:'すぐ近くのマクセはブルゴーニュ派、ドンレミは王太子の味方。王宮の争いは、村と村のあいだにまで、線を引いていた。'}",
" {bg:'ki',tag:['1428年 6月','村はずれの森'],sp:'jeannette',right:1,t:'フランス人どうしで、にくみ合っているなんて……。'}",
c3('カン、カン、カン')," {work:'nigeru'}",c3('2時間あまりの道'),c3('町の宿にとまり'),c3('焼けていた'),c3('ひどいよ'),c3('にげて、もどって'),
" {bg:'map:meuse',tag:['1428年 夏','ドンレミ'],hero:'jeannette',t:'一度わらわれたくらいで、あきらめるわけにはいかない。ジャンヌの心は、もう決まっていた。'}",
])
# ---------- 第2章 ヴォークルール ----------
k=C4.index(next(x for x in C4 if "bg:'map:orl'" in x));L=C4[k:]
L[0]=L[0].replace('その秋、フランスに、さらに悪い知らせがかけめぐった。','村が焼けた年の秋、フランスに、さらに悪い知らせがかけめぐった。')
m=L.index(next(x for x in L if 'もう、どうにもならんさ' in x))
L[m]=L[m].replace('王太子は国を追われ、おれたちはイングランド人にされてしまう。もう、どうにもならんさ。','おれたちは、もうすぐイングランド人にされてしまう。どうにもならんさ。')
L[m+1:m+1]=[
" {bg:'vau:fuyu',sp:'jeannette',t:'イングランド人に……？ どうして、そんなことになったんですか。'}",
" {bg:'map:norm',fb:1,tag:['1417年〜1419年','ノルマンディー'],ev:'rouen',pp:['henry'],sp:'metz',right:1,t:'イングランドに、ヘンリー5世という強い王が出てな。フランスが仲間われをしているすきに、北の町を、かたっぱしから取ったんだ。'}",
" {bg:'seido',fb:1,tag:['1420年','トロワの大聖堂'],ev:'troyes',pp:['charles6','isabeau','philippe2'],sp:'metz',right:1,t:'そして9年前、約束がむすばれた。病気の王さまがなくなったら、フランスの王冠は、ヘンリー王のものになる、とな。'}",
" {bg:'seido:kon',fb:1,pp:['catherine','dauphin'],sp:'metz',right:1,t:'王さまの娘は、そのヘンリー王と結婚した。息子の王太子さまは、あとつぎから外されてしまったのさ。'}",
" {bg:'hall:aka',fb:1,tag:['1422年','イングランドの王宮'],ev:'futari',pp:['bedford'],sp:'metz',right:1,t:'ところが、2人の王は、同じ年につづけてなくなった。のこったのは、赤ん坊のヘンリー6世。いま7歳のその子が、2つの国の王ということになっている。'}",
" {bg:'map:f22',tag:['1429年 1月','いまのフランス'],sp:'metz',right:1,t:'王太子さまも、自分が王だと名のってはいる。だが、王冠をかぶる式も、あげられないままだ。ここでオルレアンまで落ちたら、もう、おしまいさ。'}",
]
q=next(i for i,x in enumerate(L) if '足がすりへって' in x);L[q]=L[q].replace("{bg:'vau:fuyu',","{bg:'vau:fuyu',tag:['1429年 1月','ヴォークルールの町'],").replace('いいえ、わたしが行きます。','だから、わたしが行きます。')
put('CH4',L)
# ---------- 第3章 シノンの城 ----------
L=C5[:]
m=next(i for i,x in enumerate(L) if '迷いつづけた2日のあと' in x)
L[m:m]=[
" {bg:'hiro:sou',sp:'dauphin',t:'それに……わたしは、人を信じるのが、こわいのだ。'}",
" {bg:'paris:nige',fb:1,tag:['1418年','パリ'],ev:'paris1418',pp:['tanneguy'],sp:'dauphin',t:'15歳のとき、ブルゴーニュ派の兵が、夜のパリになだれこんだ。家来にたたき起こされ、着がえるひまもなく、馬でにげた。'}",
" {bg:'hashi',fb:1,tag:['1419年','モントローの橋'],sp:'dauphin',t:'つぎの年、仲直りをしようと、橋の上でブルゴーニュ公に会った。力を合わせて、イングランドと戦うはずだったのだ。'}",
" {bg:'hashi:ato',fb:1,ev:'montereau',sp:'dauphin',t:'ところが、話し合いは言い争いになり、わたしの家来が、公を殺してしまった。公の息子は、わたしをゆるさず、敵と手を組んだ。'}",
" {bg:'hall:bou',fb:1,tag:['1420年','ブールジュ'],sp:'dauphin',t:'そして、父も母も、わたしではなく、敵の王をえらんだ。……わたしは、本当に、王になるべき者なのだろうか。'}",
]
L[m+5]=L[m+5].replace("{bg:'hiro:sou',","{bg:'hiro:sou',tag:['1429年 3月はじめごろ','シノンの城'],")
m=next(i for i,x in enumerate(L) if 'きみが、うわさの娘か' in x)
L[m]=" {bg:'shino:sima2',tag:['つぎの日','城の下の草地'],pp:['alenco2'],sp:'alenco2',right:1,t:'きみが、うわさの娘か。わたしは、アランソン公ジャン。イングランド軍を追いはらえるなら、だれの力でもかりたい。……父の、かたきなんだ。'}"
L[m+1:m+1]=[
" {bg:'no:fra',fb:1,tag:['1415年 10月','アジャンクール'],sp:'alenco2',right:1,t:'14年前、アジャンクール。フランス軍は、敵よりずっと多かった。だが、だれもが先頭に立ちたがり、まとめる人がいなかったそうだ。'}",
" {bg:'no',fb:1,pp:['yumi'],sp:'alenco2',right:1,t:'敵は、とがった杭をならべて、待ちかまえていた。味方の騎士は、どろに足を取られ、長弓のまとになった。'}",
" {bg:'no:ato',fb:1,pp:['alencon'],ev:'azin',sp:'alenco2',right:1,t:'父も、あの野で死んだ。何千人もの貴族を、フランスは1日で失ったんだ。わたしも大きくなって戦ったが、捕虜になって、やっと帰ってきたところさ。'}",
]
L[m+4]=L[m+4].replace("{bg:'shino:sima2',","{bg:'shino:sima2',tag:['1429年 3月','城の下の草地'],")
put('CH5',L)
# ---------- 第4章 オルレアンへ ----------
L=[
" {bg:'map:siege',tag:['1429年 4月','オルレアン'],t:'ロワール川の北の岸にあるオルレアンは、王太子の土地を守る、いちばん大切な町。イングランド軍にかこまれて、もう半年がたっていた。'}",
c6('パンが、また小さく').replace("tag:['1429年 春','オルレアンの町']","tag:['1429年 4月','オルレアンの町']").replace("sp:'onna',","sp:'onna',nm:'町の女',"),
c6('町をあずけることまで考えた'),c6('ロレーヌから来た娘').replace("sp:'murabito',","sp:'murabito',nm:'町の男',"),
c6('神父たちが歌をうたいながら').replace('そのころジャンヌは、食べ物を運ぶ軍とともに、ブロワを出発していた。','その娘、ジャンヌは、食べ物を運ぶ軍とともに、ブロワを出発していた。'),
c6('きたない言葉は禁止'),c6('まっすぐ進むつもりだった'),c6('どうして、こちらの岸を'),
" {bg:'kawa',t:'むかえに来たのは、町を守る大将のデュノワだった。'}",
c6('わたしが決めた'),c6('だまされたのは')," {work:'watasu'}",
" {bg:'torel',fb:1,tag:['1428年 10月','とりで　トゥレル'],ev:'houi',pp:['suffolk'],sp:'dunois',right:1,t:'半年前、敵は、橋のはしのとりで、トゥレルをうばった。それから町のまわりにも、とりでをいくつもきずいて、食べ物の道をふさいだのだ。'}",
" {bg:'nisin',fb:1,tag:['1429年 2月','町の北の野原'],ev:'nisin',sp:'dunois',right:1,t:'2月には、敵の食べ物の荷をおそった。だが、荷車をならべた壁と長弓に、はね返された。わたしも、足に傷を負ったよ。荷の中身は、塩づけのニシンだった。'}",
" {bg:'orle:nisin',fb:1,tag:['1429年 冬','オルレアンの町'],ev:'orleans',pp:['orleans'],sp:'dunois',right:1,t:'町のあるじは、わたしの兄だ。アジャンクールで捕虜になって、もう13年も帰れない。だから、この町だけは、わたしが守りぬく。'}",
" {bg:'kawa',tag:['1429年 4月29日','ロワール川の南の岸'],sp:'jeanne',t:'……わかりました。いっしょに、守りましょう。まずは、この食べ物を、町の人にとどけなくちゃ。'}",
c6('川上の村シェシー').replace("tag:['1429年 4月29日','ロワール川の南の岸'],",""),
c6('少しだけ、待って'),c6('本当に風の向き'),c6('望みをかけるように'),c6('25年以上たって'),c6('のこる問題は、ひとつ'),
]
put('CH6',L)
# 番外の戦いのあと
R("あるじのいない、オルレアンの町。その名は、14年後、ジャンヌの物語でふたたび聞くことになる。","あるじのいないオルレアンの町を、14年後、ジャンヌが救うことになる。")
# ---------- 章の一覧 ----------
i=S.index('const CH=[\n');j=S.index('\n];',i);T=S[i:j]
bl=re.split(r'\n(?= \{short:)',T);head,bl=bl[0],[b.rstrip(',') for b in bl[1:]];assert len(bl)==19
def ren(b,n):
    s='第%d章'%n;return re.sub(r"short:'[^']*',sub:'[^']*'","short:'%s',sub:'%s'"%(s,s),b,count=1)
new=[" {short:'序章',sub:'序章',name:'ドンレミの女の子',year:'1425年ごろ',pre:PRO,battle:null}"]
b=bl[3].replace("year:'1412年ごろ〜1428年'","year:'1428年'").replace("農家の娘ジャンヌは、羊の番や糸つむぎをしながら育った。声を聞いたと信じるようになり、1428年の夏には、村の人びとと家畜をつれて、軍からのがれた。","ジャンヌは、王太子の所へ行きたいと守備隊長にたのんだが、わらわれてしまった。その夏、村の人びとと家畜をつれて、軍からのがれた。")
new.append(ren(b,1))
new.append(ren(bl[4].replace("year:'1428年 5月〜1429年 3月ごろ'","year:'1428年 秋〜1429年 3月ごろ'"),2))
new.append(ren(bl[5],3));new.append(ren(bl[6].replace("year:'1428年 10月〜1429年 4月'","year:'1429年 4月'"),4))
for n in range(7,18): new.append(ren(bl[n],n-2))
new.append(bl[18].replace("好きな章を、もう一度遊べます。","好きな章を、もう一度遊べます。番外では、敵だったイングランドの側から、長弓の戦いを見られます。"))
b=re.sub(r"short:'[^']*',sub:'[^']*'","short:'番外',sub:'番外　長弓の側から'",bl[1],count=1).replace("year:'1415年 8月〜11月'","year:'1346年〜1415年'").replace("pre:CH1,","ex:1,from:'two',pre:CH1,").replace("next:'つぎの章：二つにわれた国'","next:'番外は、これでおしまいです。ジャンヌの物語は、「章をえらぶ」から遊べます。'")
assert "ex:1" in b;new.append(b)
S=S[:i]+head+'\n'+',\n'.join(new)+S[j:]
R("next:'つぎの章：オルレアンへ'","next:'つぎの章：オルレアンへ<br>アランソン公が話したアジャンクールの戦いは、「章をえらぶ」の番外で遊べます。'")
# ---------- 記録の章番号 ----------
mp=lambda n:n-2 if n>=4 else {0:0,1:17,2:1,3:0}[n]
EV={'crecy':17,'orleans':4,'rouen':2,'troyes':2,'futari':2,'paris1418':3,'montereau':3,'neuf':1,'vau1':1}
PC={'yumi':17,'kisi':17,'henry':2,'charles6':2,'orleans':4,'louis':1,'jean':1,'dauphin':2,'tanneguy':3,'philippe2':2,'isabeau':2,'catherine':2,'bedford':2,'laxart':1,'baudri':1}
i=S.index('const PEOPLE=');j=S.index('\nconst CHART=[');A=S[i:j]
def fp(m): return m[0][:m.start(3)-m.start(0)]+str(PC.get(m[1],mp(int(m[3]))))
A,k1=re.subn(r"(?m)^ (\w+):\{(n:.*?),ch:(\d+)",fp,A);print('people',k1);S=S[:i]+A+S[j:]
i=S.index('const EVENTS=[');j=S.index('\n];',i);A=S[i:j]
A,k2=re.subn(r"\{id:'(\w+)',ch:(\d+)",lambda m:"{id:'%s',ch:%d"%(m[1],EV.get(m[1],mp(int(m[2])))),A);print('events',k2)
A=re.sub(r"\n \{id:'(mura|gas)',.*","",A);S=S[:i]+A+S[j:]
# 関係図：章ごとに1枚＋昔話の2枚
i=S.index('const CHART=[\n');j=S.index('\n];',i);A=S[i:j]
cb=re.split(r'\n(?= \{h:)',A);h0,cb=cb[0],[b.rstrip(',') for b in cb[1:]];print('chart',len(cb));assert len(cb)==19
tg=lambda b,c,s='':b.replace(' {h:'," {c:%d,%sh:"%(c,"s:'%s',"%s if s else ''),1)
k0=cb[0].replace("h:690","h:510").replace(",kisi:[70,600],yumi:[285,600]","")
k0='\n'.join(x for x in k0.split('\n') if "'kisi'" not in x and "'yumi'" not in x).rstrip(',')
if not k0.endswith(']}'):k0+=']}'
new=[tg(cb[3],0),tg(k0,0,'昔話・王位'),tg(cb[2],1,'昔話・争い')]+[tg(cb[n],n-2) for n in range(4,19)]+[tg(cb[1],17)]
S=S[:i]+h0+'\n'+',\n'.join(new)+S[j:]
# ---------- しくみ ----------
R("PEOPLE[k].ch===ci&&ppOk(k))||!!(c.ev&&evOk(c.ev))||(ci===CURCH&&","PEOPLE[k].ch===c.c&&ppOk(k))||!!(c.ev&&evOk(c.ev))||(c.c===CURCH&&")
R("${CH.map((c,ci)=>vis[ci]?`<button data-c=\"${ci}\" class=\"${ci===recCh?'on':''}\">${c.short}</button>`:'').join('')}","${CHART.map((c,ci)=>vis[ci]?`<button data-c=\"${ci}\" class=\"${ci===recCh?'on':''}\">${c.s||CH[c.c].short}</button>`:'').join('')}")
R("SAVE.seen['story'+ch]||chCleared(ch+1))));","SAVE.seen['story'+ch]||(!CH[ch].ex&&CH[ch+1]&&!CH[ch+1].ex&&chCleared(ch+1)))));")
S=S.replace("if(ci<CH.length-1)btns.push([CH[ci+1]","if(CH[ci+1]&&!CH[ci+1].ex)btns.push([CH[ci+1]").replace("if(i<CH.length-1)btns.push([CH[i+1]","if(CH[i+1]&&!CH[i+1].ex)btns.push([CH[i+1]")
R("const okc=i=>prevOk(i-1);","const okc=i=>CH[i].ex||prevOk(i-1);")
R("<small>${l.tag[0]}</small>","<small>${l.fb?'むかし　':''}${l.tag[0]}</small>")
# セーブ：章の番号を、新しいならびに読みかえる
R("JSON.parse(localStorage.getItem('jeanne_v1')||'{}'));}catch(e){}","""JSON.parse(localStorage.getItem('jeanne_v1')||'{}'));if(!SAVE.v){const o=SAVE.seen,n={ev:o.ev||{},pp:o.pp||{}};for(let i=3;i<19;i++)if(o['story'+i]){if(i===3){n.intro=n.story0=n.story1=1;}else n['story'+(i-2)]=1;}SAVE.seen=n;SAVE.v=2;}}catch(e){}""")
R("recCh=CURCH;renderRec();","recCh=CHART.findIndex(c=>c.c===CURCH);renderRec();")
R("if(recCh==null||!vis[recCh])","if(recCh==null||recCh<0||!vis[recCh])")
open(F,'w').write(S)
