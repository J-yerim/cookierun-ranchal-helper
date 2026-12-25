import json,glob,re
d=json.load(open('data.json'));d=d if isinstance(d,list) else d.get('items')
nz=lambda s:s.replace(' ','')
C={};P={}
for f in sorted(glob.glob('s/c*.txt')):
  for l in open(f):
    if l.strip():
      a=l.strip().split('|');assert len(a)==4,(f,l);assert a[0] not in C,a[0];C[a[0]]=a[1:]
for f in sorted(glob.glob('s/p*.txt')):
  for l in open(f):
    if l.strip():
      a=l.strip().split('|');assert len(a)==2,(f,l);P[nz(a[0])]=a[1]
out={};mc=[];mp=[];mm=[];used=set()
for x in d:
  o={}
  if x.get('cookie'):
    c=C.get(x['name'])
    if not c: mc.append(x['name'])
    else:
      used.add(x['name']);o['c']=c[0]
      if c[1] and c[1]!='-':o['m']=c[1]
      if c[2] and c[2]!='-':o['b']=c[2]
      if bool(o.get('m'))!=bool(x.get('candy')):mm.append((x['name'],c[1]))
  for k,t in(('petName','p'),('petName2','q')):
    if x.get(k):
      v=P.get(nz(x[k]))
      if v:o[t]=v
      else:mp.append(x[k])
  if o:out[x['id']]=o
print('cookies',len(used),'missing',mc);print('pets missing',mp);print('candy mismatch',mm);print('unused',set(C)-used)
json.dump({'source':'나무위키 쿠키런: 오븐브레이크 문서를 읽고 요약 (CC BY-NC-SA 2.0 KR)','date':'2026-12-24','items':out},open('ability.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),sum('p' in v for v in out.values()),sum('q' in v for v in out.values()),sum('m' in v for v in out.values()))
