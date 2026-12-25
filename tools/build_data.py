import os
import csv,json
from PIL import Image
R={'커먼':0,'레어':1,'에픽':2,'레전더리':3}
rows=list(csv.DictReader(open('/mnt/project-files/knowledge-base/ALL_자료_목록.csv',encoding='utf-8-sig')))
K={'쿠키':'cookie','펫':'pet','마법사탕':'candy','보물':'treasure'}
ent={}
for x in rows:
    k=K.get(x['분류'])
    if not k or k=='pet': continue
    nm={'머스타드':'머스터드','엠버슈가':'앰버슈가','자일리톨':'자일리톨 노바'}.get(x['표준이름'],x['표준이름']); x['표준이름']=nm
    key=('t:' if k=='treasure' else 'c:')+nm
    e=ent.setdefault(key,{'name':x['표준이름'],'type':'treasure' if k=='treasure' else 'cookie','files':{}})
    if k in ('cookie','treasure'): e['rarity']=x['폴더등급']
    else: e.setdefault('prar',x['폴더등급'])
    p='/mnt/project-files/'+x['경로']
    if not os.path.exists(p): p=os.path.dirname(p)+'/'+x['표준이름']+'.png'
    if not os.path.exists(p): print('MISSING',p); continue
    e['files'].setdefault(k,p)
import glob
for k,folder in [('cookie','cookie'),('treasure','treasure'),('candy','magic_candy')]:
    for p in glob.glob(f'/mnt/project-files/ALL/{folder}/*/*.png'):
        nm=os.path.basename(p)[:-4]; rar=p.split('/')[-2]
        key=('t:' if k=='treasure' else 'c:')+nm
        if key in ent and k in ent[key]['files']: continue
        if any(p==f for e in ent.values() for f in e['files'].values()): continue
        e=ent.setdefault(key,{'name':nm,'type':'treasure' if k=='treasure' else 'cookie','files':{}})
        e['files'][k]=p
        if k in ('cookie','treasure'): e['rarity']=rar
        else: e.setdefault('prar',rar)
        print('added from folder',k,nm)
import re
cookies={e['name'] for e in ent.values() if e['type']=='cookie'}
def cname(c):
    c=c.strip()
    for v in [c,re.sub(r'맛 쿠키$','',c),re.sub(r' 쿠키$','',c),re.sub(r'맛 쿠키로봇$','맛 쿠키로봇',c)]:
        if v in cookies: return v
    return None
miss=[]
EXTRA=[('에픽','멈추지 마요','슬라이드맛 쿠키'),('에픽','산타보따리','구겔호프맛 쿠키')]
for x in list(csv.DictReader(open('/mnt/project-files/design/펫_이름_대응표.csv',encoding='utf-8-sig')))+[{'등급 폴더':a,'새 펫 이름':b,'짝 쿠키':c} for a,b,c in EXTRA]:
    p=f"/mnt/project-files/ALL/pet/{x['등급 폴더']}/{x['새 펫 이름']}.png"
    if not os.path.exists(p): miss.append(p); continue
    c=cname(x['짝 쿠키'] or '')
    if c:
        e=ent['c:'+c]
        if 'pet' in e['files']: continue
        e['files']['pet']=p; e['petName']=x['새 펫 이름']; e.setdefault('prar',x['등급 폴더'])
    else:
        e=ent.setdefault('p:'+x['새 펫 이름'],{'name':x['새 펫 이름'],'type':'cookie','files':{'pet':p},'prar':x['등급 폴더'],'petName':x['새 펫 이름']})
print('missing pet files',miss[:5],len(miss))
L=sorted(ent.values(),key=lambda e:(e['type']!='cookie',-R.get(e.get('rarity') or e.get('prar'),0),e['name']))
out=[];sheets={}
SZ={'cookie':120,'pet':72,'candy':80,'treasure':80}
for i,e in enumerate(L):
    import hashlib
    rec={'id':('t_' if e['type']=='treasure' else 'c_')+hashlib.md5(e['name'].encode()).hexdigest()[:10],'name':e['name'],'type':e['type'],'rarity':e.get('rarity') or e.get('prar')}
    if e.get('petName'): rec['petName']=e['petName']
    for k,f in e['files'].items():
        rec[k]=1
        sz=SZ[k]; sh=sheets.setdefault(k,Image.new('RGBA',(16*sz,((len(L)+15)//16)*sz)))
        im=Image.open(f).convert('RGBA'); im.thumbnail((sz,sz))
        sh.paste(im,((i%16)*sz+(sz-im.width)//2,(i//16)*sz+(sz-im.height)//2),im)
    out.append(rec)
for k,sh in sheets.items():
    bb=sh.getbbox(); sh=sh.crop((0,0,sh.width,bb[3])) if bb else sh
    sh.save(f'app/{k}.webp','WEBP',quality=85)
json.dump(out,open('app/data.json','w'),ensure_ascii=False,separators=(',',':'))
import collections;print(len(out),collections.Counter(r['type'] for r in out),sum('pet' in r for r in out),sum('candy' in r for r in out))
