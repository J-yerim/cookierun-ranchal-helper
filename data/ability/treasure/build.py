import json,re,sys
P='/home/user/w/pub/'
d=json.load(open(P+'data.json'));A=json.load(open(P+'ability.json'));it=A['items']
ck={x['name'] for x in d if x.get('cookie')};T={x['name']:x['id'] for x in d if x['type']=='treasure'}
seen=set();f=lambda n:f'{n:,}'
for l in open('tr/a.txt').read().splitlines()+open('tr/b.txt').read().splitlines():
  p=l.split('|');assert len(p)==4,l
  n,e,s,b=p;assert n in T and n not in seen,n;seen.add(n)
  L=[];S=[];X=[]
  for q in s.split(';'):
    m=re.fullmatch(r'(.+?):(\d+),(\d+)(?:,(\d+),(\d+))?',q)
    if m:
      lab=m[1];v=[int(z) if z else None for z in m.groups()[1:]];mx=v[0]+11*v[1];L.append(f'{lab} {f(mx)}')
      if v[2]:
        S.append(f'{lab} {f(v[2]+6*v[3])}')
        if abs(v[2]-mx)>mx*.001:print('CHK',n,lab,mx,v[2])
    else:X.append(q.lstrip('+'))
  t=''
  if L:t='12레벨 '+', '.join(L)
  if S:t+='. 6각인: '+', '.join(S)
  if X:t=(t+'. ' if t else '')+'. '.join(X)
  o={'e':e,'v':t}
  if b:
    o['b']=b;bb=b.rsplit(': ',1)[1].split(', ')
    for c in bb:
      if c not in ck:print('cookie?',n,c)
  it[T[n]]=o
  if re.search(r'요[.)]|요$|다\.',e+t):print('tone',n)
print(len(seen),'missing',[n for n in T if n not in seen])
json.dump(A,open(P+'ability.json','w'),ensure_ascii=False,separators=(',',':'))
