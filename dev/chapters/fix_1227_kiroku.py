F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
def line(key,new):
    global S
    L=[x for x in S.split('\n') if key in x and x.startswith(' {bg:')];assert len(L)==1,(key,len(L))
    S=S.replace(L[0],new)
# ---- 記録は、いまの場面の図・出来事から開く ----
R("function markLine(l){","""/* いまの場面に合う関係図をさがす。昔話では昔話の図、いまの話ではその章の図 */
let REC_AT={ch:null,ev:null};
function chartOf(ch){let i=CHART.findIndex(c=>c.c===ch&&!c.s);if(i<0)for(let n=ch-1;n>=0&&i<0;n--)i=CHART.findIndex(c=>c.c===n&&!c.s);return i;}
function recAim(l){const own=CHART.findIndex(c=>c.c===CURCH&&!c.s);if(!l.fb&&own>=0){REC_AT.ch=own;REC_AT.fb=false;if(l.ev)REC_AT.ev=l.ev;return;}const ks=[...(l.pp||[]),...(l.trio||[]),...(l.fb||!l.sp?[]:[l.sp])];let best=-1,bs=0;CHART.forEach((c,i)=>{const n=ks.filter(k=>c.nodes[k]).length+(l.ev&&c.rels.some(r=>r.ev===l.ev)?2:0);if(!n)return;const s=n+(c.c===CURCH?.6:0)+(!!c.s===!!l.fb?1.5:0)-(CH[c.c].ex&&!(CH[CURCH]||{}).ex?1:0)+(i===REC_AT.ch?.5:0);if(s>bs){bs=s;best=i;}});
 if(best>=0)REC_AT.ch=best;else if(!l.fb&&REC_AT.fb)REC_AT.ch=chartOf(CURCH);REC_AT.fb=!!l.fb;if(l.ev)REC_AT.ev=l.ev;}
function markLine(l){if(CURCH!==null)recAim(l);""")
R("recCh=CHART.findIndex(c=>c.c===CURCH);renderRec();","{const at=CURCH!==null?CURCH:SAVE.cur;recCh=REC_AT.ch!==null?REC_AT.ch:at!=null?chartOf(at):-1;}renderRec();")
R("function recTop(){const b=$('#rbody'),h=recTab!=='rel'&&CURCH!==null&&b.querySelector(`h3[data-ch=\"${CURCH}\"]`);","function recTop(){const b=$('#rbody'),at=CURCH!==null?CURCH:SAVE.cur,ei=EVENTS.findIndex(e=>e.id===REC_AT.ev),h=recTab!=='rel'&&at!=null&&((EVENTS[ei]&&b.querySelector(`.evr[data-e=\"${ei}\"]`))||b.querySelector(`h3[data-ch=\"${at}\"]`));")
R("const c=CH[i];CURCH=i;LASTMAP=null;","const c=CH[i];CURCH=i;LASTMAP=null;REC_AT={ch:chartOf(i),ev:null};SAVE.cur=i;save();")
R("if(recCh==null||recCh<0||!vis[recCh])recCh=vis.lastIndexOf(true);","if(recCh==null||recCh<0||!vis[recCh]){let j=Math.min(recCh==null||recCh<0?vis.length-1:recCh,vis.length-1);while(j>=0&&!vis[j])j--;recCh=j>=0?j:vis.indexOf(true);}")
# ---- 声の場面：ジャンヌの目で見る ----
line('その夏の、ある昼のことである。'," {bg:'niwa',tag:['1425年ごろの夏','ジャンヌの家の庭'],ev:'koe',pp:['seijin'],t:'その夏の、ある昼のこと。ジャンヌは、家の庭に出ていた。ここからは、のちに本人が語った話である。'},")
line('父の庭にいたときでした。'," {bg:'niwa',sp:'jeannette',t:'……だれ？ 教会の方から、声が聞こえる。それに、このまぶしい光は、何？ ……こわい。'},")
# ---- 第1章の始め：夢を見たのは父。ジャンヌは、それを聞かされる ----
line('いやな夢を見た。ジャンヌが、',""" {bg:'niwa',tag:['1428年','ジャンヌの家の庭'],pp:['jeannette'],t:'3年がたった。ジャンヌには、あの声が、いまも聞こえていた。けれども、家族のだれにも、話していなかった。'},
 {bg:'mura:uti',tag:['1428年','ドンレミの村'],sp:'romee',t:'ジャネット。お父さんがね、ゆうべ、いやな夢を見たんですって。あなたが、兵隊たちといっしょに、遠くへ行ってしまう夢を。'},
 {bg:'mura:uti',sp:'jeannette',right:1,t:'（えっ……。声のことは、だれにも言っていないのに。どうして、お父さんが、そんな夢を？）'},
 {bg:'mura:uti',sp:'jacques',t:'夢の話でも、わしは、ぜったいにゆるさんぞ。いいな、ジャンヌ。'},""")
i=S.index(" {id:'neuf',ch:1");j=S.index('\n',i);a=S[i:j+1];S=S[:i]+S[j+1:];i=S.index(" {id:'vau1',ch:1");j=S.index('\n',i);S=S[:j+1]+a+S[j+1:]
open(F,'w').write(S)
