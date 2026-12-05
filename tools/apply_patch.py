import json,sys
p,f=sys.argv[1],sys.argv[2]
R=json.load(open(p,encoding='utf-8'));d=open(f,encoding='utf-8',newline='').read()
for o,n in R:
    assert d.count(o)==1,o[:40]; d=d.replace(o,n)
open(f,'w',encoding='utf-8',newline='').write(d);print('ok')
