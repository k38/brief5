p='src.html'
s=open(p).read()
a='body.fb #gl,body.fb .dpor,body.fb #trio{'
assert s.count(a)==1
s=s.replace(a,'body.fb #gl,body.fb #trio{')
open(p,'w').write(s)
