F='src.html';s=open(F,encoding='utf-8').read()
def chk(a):
    assert s.count(a)==1,(s.count(a),a[:90])
def aft(a,new):
    global s
    chk(a);s=s.replace(a,a+new)
def bef(a,new):
    global s
    chk(a);s=s.replace(a,new+a)
def rep(a,b):
    global s
    chk(a);s=s.replace(a,b)
def people(new): bef("\n};\nconst CHART=[",",\n"+new)
def chart(new): bef("\n];\nconst EVENTS=[",",\n"+new)
def events(new):
    global s
    i=s.index("const EVENTS=[");j=s.index("\n];",i);s=s[:j]+",\n"+new+s[j:]
def yomi(new): rep("命令:めいれい'","命令:めいれい "+new+"'") if s.count("命令:めいれい'")==1 else rep("/*YOMI*/'"," "+new+"/*YOMI*/'")
def chapter(prev_next,new):
    rep(prev_next+"（準備中）'}",prev_next+"'},\n "+new)
def save():
    open(F,'w',encoding='utf-8').write(s)
