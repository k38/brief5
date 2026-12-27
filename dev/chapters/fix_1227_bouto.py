p='src.html'
s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,a
  s=s.replace(a,b)
# 章の題のうしろに、はじめから1枚めの画面を用意する
R("{const fb=!skipStory&&c.pre&&c.pre.find(l=>l.bg);if(fb)setTimeout(()=>{show(fb.bg.split(':')[0]);},500);}",
  "/* 題のうしろで、1枚めの画面を（変化もふくめて）用意しておく。地図だけは、前の章の場所から動きだすので、変化なしで出す */const fb=!skipStory&&c.pre&&c.pre.find(l=>l.bg),[fn,fv]=fb?fb.bg.split(':'):[];let ready=!fb;const prep=()=>{if(ready)return;ready=true;if(fn==='map'){show(fn);return;}LBGM=fb.bgm||'';setFB(!!fb.fb);show(fn,fv);};setTimeout(prep,500);")
R(" await chapterTitle(c);\n if(!skipStory)await talk(c.pre);",
  " await chapterTitle(c);prep();if(fb&&fn!=='map'&&cur&&cur.setVariant){cur.setVariant(fv||'base');DAY0=clock;}/* 動きを、題が消えたときから始める */\n if(!skipStory)await talk(c.pre);")
R("el.classList.add('on');let done=false;const fin=()=>{if(done)return;done=true;el.classList.remove('on');el.onclick=null;res();}",
  "el.classList.remove('off');el.classList.add('on');let done=false;const fin=()=>{if(done)return;done=true;el.classList.add('off');el.onclick=null;setTimeout(()=>{if(el.classList.contains('off'))el.classList.remove('on','off');},520);res();}")
R(".chap.on{display:grid}",".chap.on{display:grid}.chap.off{opacity:0;pointer-events:none;transition:opacity .5s ease}")
open(p,'w').write(s)
