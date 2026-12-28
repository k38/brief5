p='src.html'
s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:110])
  s=s.replace(a,b)
R("/* 夜の窓あかり（mati にかさねる） */",r"""/* 横にならぶ家なみ。屋根の幅（1.17×倍率）だけあけるので、となりの屋根とめりこまない。
   x0〜x1 の間に、おくへ rows 列（1列ごとに半分ずらす）。no=[[教会のx,z,倍率]…] と重なる家は置かない */
function ienami(T,x0,x1,z,s,o={}){const st=1.17*s,rows=o.rows||2;for(let q=0;q<rows;q++){const n=Math.floor((x1-x0)/st)+(q%2?0:1),a=(x0+x1)/2-(n-1)*st/2;for(let i=0;i<n;i++){const x=a+i*st,Z=z-q*1.32*s;if((o.no||[]).some(([cx,cz,k])=>Math.abs(x-cx)<.58*s+.92*k&&Z-.56*s<cz+1.06*k&&Z+.62*s>cz-1.68*k))continue;const m=mati((i+q*2+(o.v||0))%4,o.far??q);place(m,x,(o.y||0)+q*.12*s,Z,0,s);m.scale.y=s*[1,1.07,.95,1.03][(i*3+q)%4];T.add(m);}}}
/* 夜の窓あかり（mati にかさねる） */""")
R("for(let i=0;i<12;i++)T.add(place(mati(i%4),-5.4+i*.95,.2,-1.4-(i%3)*.8,0,1.25));","ienami(T,-5.6,5.4,-1.4,1.25,{y:.2,no:[[1.5,-2.6,1.7]]});")
R("for(let i=0;i<12;i++)g.add(place(mati(i%4),-7+i*1.25,.5,-10-(i%3)*.9,0,1.5));","ienami(g,-7,7,-10,1.5,{y:.5,no:[[-2.6,-11.5,2.0]]});")
R("for(const x of [-1,1])for(let i=0;i<11;i++)g.add(place(mati((i*3+(x>0?1:0))%4),x*(2.55+(i%3)*.08),0,1.6-i*1.72,-x*Math.PI/2,rr(1.75,2.0)));","for(const x of [-1,1]){let e=2.7;for(let i=0;i<11;i++){const k=rr(1.75,2.0),z=e-.585*k;e-=1.17*k;if(z>-17)g.add(place(mati((i*3+(x>0?1:0))%4,i>3),x*(2.55+(i%3)*.08),0,z,-x*Math.PI/2,k));}}")
R("for(let i=0;i<9;i++)g.add(place(mati(i%4),-5+i*1.3,0,-13.2-(i%2)*1.2,0,1.5));","ienami(g,-6,6,-13.0,1.5,{no:[[-3,-14.5,1.9]]});")
R("for(let i=0;i<9;i++)g.add(place(mati((i*3+(x>0?1:2))%4),x*(4.75+i*.27),0,-8.9-i*2.25,-x*Math.PI/2+x*.1,2.1+(i%3)*.12));for(let i=0;i<3;i++)g.add(place(mati((i+(x>0?1:2))%4),x*(7.4+i*2.3),0,-32-(i%2)*1.2,0,2.4));","let e=-7.7;for(let i=0;i<8;i++){const k=2.1+(i%3)*.12,z=e-.59*k;e-=1.18*k;g.add(place(mati((i*3+(x>0?1:2))%4),x*(4.75-(z+8.9)*.12),0,z,-x*Math.PI/2+x*.1,k));}for(let i=0;i<3;i++)g.add(place(mati((i+(x>0?1:2))%4),x*(7.6+i*2.82),0,-32,0,2.4));")
R("for(let i=0;i<4;i++)g.add(place(mati((i+(x>0?2:0))%4),x*(3.7+i*.15),0,-1-i*1.9,-x*Math.PI/2+x*.25,1.9));","for(let i=0;i<3;i++)g.add(place(mati((i+(x>0?2:0))%4),x*(3.7+i*.18),0,-1-i*2.32,-x*Math.PI/2+x*.12,1.9));")
R("for(let i=0;i<8;i++)T.add(place(mati(i%4),-4.4+i*1.2,.4,-1.8-(i%2),0,1.3));","ienami(T,-4.6,4.6,-1.8,1.3,{y:.4,no:[[-2,-2.6,1.6]]});")
R("for(let i=0;i<11;i++)MA.m.add(place(mati(i%4),-6.2+i*1.25,0,-8.4-(i%2)*1.5,0,1.25));","ienami(MA.m,-6.6,6.6,-8.4,1.25,{far:0,no:[[-4.2,-6.6,1.7]]});")
R("for(let i=0;i<4;i++)MA.m.add(place(mati((i+(x>0?1:3))%4),x*(2.9+i*.3),0,-.6-i*1.9,-x*Math.PI/2+x*.2,1.9));","for(let i=0;i<3;i++)MA.m.add(place(mati((i+(x>0?1:3))%4),x*(2.9+i*.35),0,-.4-i*2.3,-x*Math.PI/2+x*.12,1.9));")
R("for(let i=0;i<13;i++)T.add(place(mati(i%4),-7+i*1.15,.2,-1.4-(i%3)*.8,0,1.35));","ienami(T,-7.4,7.4,-1.4,1.35,{y:.2,no:[[1.0,-2.6,2.2],[-4,-2.4,1.7]]});")
R("for(let i=0;i<9;i++)B.add(place(mati(i%4),-6+i*1.5,.25,-16,0,1.6));","ienami(B,-6.6,6.6,-16,1.6,{y:.25,far:1,no:[[1.4,-18.5,2.0]]});")
R("for(let i=0;i<15;i++)T.add(place(mati(i%4),-8+i*1.2,.2,-11.8-(i%3)*1.1,0,1.55));","ienami(T,-9,9.4,-11.8,1.55,{y:.2,no:[[-2.4,-14,2.2]]});")
R("for(let i=0;i<15;i++)T.add(place(mati(i%4),-8+i*1.2,.2,-11.9-(i%3)*1.1,0,1.55));","ienami(T,-9,9.4,-11.9,1.55,{y:.2,no:[[2.2,-15,2.4],[-3.4,-13.5,2.0]]});")
R("for(let i=0;i<26;i++)T.add(place(mati(i%4),-12.5+i*1.0,.3,-13.9-(i%3)*1.2,0,1.7));","ienami(T,-13,13,-13.9,1.7,{y:.3,no:[[4.2,-19,2.6],[-8,-17,2.0]]});")
R("for(let i=0;i<13;i++)T.add(place(mati(i%4),-7.5+i*1.25,.1,-11-(i%2)*1.2,0,1.5));","ienami(T,-8.4,8.4,-10.9,1.5,{y:.1,no:[[3.0,-14,2.0]]});")
R("for(let i=0;i<14;i++)T.add(place(mati(i%4,1),-8.4+i*1.25,.4,-16.6-(i%3)*1.2,0,1.6));","ienami(T,-9,9,-16.4,1.6,{y:.4,far:1,no:[[-3.2,-20,2.6],[5,-18.5,2.0]]});")
R("for(let i=0;i<8;i++)H.add(place(mati(i%4),-6.6+i*1.9,0,-11.5,0,2.4));for(const s of [-1,1])for(let i=0;i<4;i++)H.add(place(mati((i+(s>0?1:0))%4),s*4.6,0,-2.5-i*2.1,-s*Math.PI/2,2.2));H.add(place(kyokai(),2.6,0,-15.5,0,3.0));","ienami(H,-7.1,7.1,-11.5,2.4,{rows:1,far:0});for(const s of [-1,1])for(let i=0;i<3;i++)H.add(place(mati((i+(s>0?1:2))%4),s*4.6,0,-2.3-i*2.6,-s*Math.PI/2,2.2));H.add(place(kyokai(),2.6,0,-16.2,0,3.0));")
# オルレアンの通り：窓あかりもいっしょにずらす。左のおくは教会の前をあける
R("for(const x of [-1,1])for(let i=0;i<9;i++){const v=(i*3+(x>0?2:0))%4,k=rr(1.75,2.0),X=x*(2.75+(i%3)*.08),Z=1.4-i*1.75;","for(const x of [-1,1]){let e=2.5;for(let i=0;i<9;i++){const v=(i*3+(x>0?2:0))%4,k=rr(1.75,2.0),X=x*(2.75+(i%3)*.08),Z=e-.585*k;e-=1.17*k;if(Z<(x<0?-9:-13.4))continue;")
R("HV.push([X,Z,k]);}","HV.push([X,Z,k]);}}")
open(p,'w').write(s)
s=open(p).read()
R("ienami(H,-7.1,7.1,-11.5,2.4,{rows:1,far:0});","ienami(H,-7.1,7.1,-11.5,2.4,{});")
R("H.add(place(kyokai(),2.6,0,-16.2,0,3.0));","H.add(place(kyokai(),2.6,0,-20,0,3.4));")
open(p,'w').write(s)
