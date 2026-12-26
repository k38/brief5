import re
F='src.html';S=open(F).read()
def R(a,b,n=1):
    global S
    assert S.count(a)==n,(a[:90],S.count(a)); S=S.replace(a,b)
R("function knight(o,pose){const g=new THREE.Group(),","""/* ジャンヌの顔とかみ。ふだんは、あごで切りそろえた短いかみ。L=1 は村にいたころの長いかみ */
function kaoJ(g,sk,h,y,L){const e=L?.05:0;sp(g,.06,sk,0,y-.004,-.004,.96,1.04,1);bx(g,.072,.06,.02,sk,0,y-.024,-.052);bx(g,.046,.018,.02,sk,0,y-.056,-.05);
 for(const s of [-1,1]){bx(g,.013,.015,.006,'#2a1a14',s*.021,y-.008,-.064);bx(g,.019,.004,.007,'#2a1a14',s*.022,y+.002,-.064);bx(g,.014,.007,.004,'#e8a08c',s*.029,y-.027,-.0625);}bx(g,.016,.005,.004,'#b8544a',0,y-.044,-.0625);
 sp(g,.071,h,0,y+.014,.012,1.02,.98,1);bx(g,.1,.026,.02,h,0,y+.034,-.05);for(const s of [-1,1]){bx(g,.022,.034,.022,h,s*.041,y+.016,-.052,0,0,s*-.35);bx(g,.024,.072+e,.08,h,s*.058,y-.014-e/2,.01,0,0,s*.12);sp(g,.019,h,s*.061,y-.047-e,.0,.95,.8,1.9);}bx(g,.112,.082+e,.034,h,0,y-.014-e/2,.054);}
/* ジャンヌ（男の服でも、女の人とわかる体つき）：なで肩でせまい肩、首、腰のくびれ、細い腕と足。nu=よろいでなく布の服 */
function jeanneM(o,pose){const g=new THREE.Group(),st=o.st,dk=o.dk,c=o.c,ride=pose==='ride',nu=!/^#d/.test(st),sl=nu?(o.sl||'#4a5270'):st,sk=o.sk,W=o.w;
 for(const s of [-1,1]){if(ride){bx(g,.052,.13,.066,st,s*.09,.15,-.035,-.75,0,s*.12);if(!nu)sp(g,.031,dk,s*.104,.115,-.085);bx(g,.044,.13,.052,st,s*.108,.045,-.075,.15);bx(g,.042,.026,.1,dk,s*.108,-.025,-.105);}
  else{bx(g,.054,.095,.064,st,s*.043,.152,0);if(!nu)sp(g,.03,dk,s*.043,.105,-.018);bx(g,.045,.09,.052,st,s*.043,.055,0);bx(g,.043,.026,.094,dk,s*.043,.013,-.018);}}
 cy(g,.074,.132,.1,nu?c:st,0,.228,0,0,0,0,12);cy(g,.128,.136,.016,dk,0,.184,0,0,0,0,12);if(!nu)cy(g,.072,.112,.05,c,0,.256,0,0,0,0,12);
 cy(g,.078,.079,.02,'#5a3a22',0,.284,0,0,0,0,12);bx(g,.026,.026,.012,'#d9b04a',0,.284,-.079);
 const tor=(a,b,h,y,q)=>{const m=cy(g,a,b,h,q,0,y,0,0,0,0,12);m.scale.z=.82;return m;};
 tor(.084,.072,.07,.327,c);tor(.07,.084,.034,.379,c);tor(.036,.07,.022,.406,nu?c:st);if(nu)tor(.041,.05,.014,.415,'#e8e0cc');cy(g,.024,.028,.05,sk,0,.425,.004,0,0,0,8);
 for(const s of [-1,1]){const hx=ride||W==='flag'?.144:.122;udeM(g,[s*.07,.382,0],[s*.108,.325,.006],[s*hx,ride?.265:.272,ride?-.115:-.092],{w:.036,c:sl,sh:nu?.026:.032,sc:sl,el:nu?sl:dk,hc:nu?sk:dk,hr:.021});}
 if(W==='lance')poleM(g,.165,.4,-.12,'lance',-.32);
 if(!o.ns)bx(g,.016,.02,.24,'#3a2418',-.1,.225,.07,.35);
 kaoJ(g,sk,o.hr,.482);return g;}
function knight(o,pose){if(o.sk)return jeanneM(o,pose);const g=new THREE.Group(),""")
R("sp(g,.062,'#eec4a0',0,.455,0);EY(g,.458,-.061);","if(o.jn){kaoJ(g,'#efc6a2',o.hr,.462,o.jn>1);cy(g,.024,.03,.04,'#efc6a2',0,.41,.004,0,0,0,8);return g;}sp(g,.062,'#eec4a0',0,.455,0);EY(g,.458,-.061);")
R("jne:{c:'#d8d0bc'","jne:{jn:1,c:'#d8d0bc'")
R("jg:{c:'#c8402e'","jg:{jn:2,c:'#c8402e'")
open(F,'w').write(S)
