import json,hashlib,sys,re
from PIL import Image
sys.path.insert(0,'/home/user/w')
import importlib.util
src=open('/mnt/project-files/cookie-ai/build_data_uniform.py').read()
import numpy as np
exec(src[src.index('def fit_cookie'):src.index("R={'")])
T='/home/user/t/';O='/home/user/w/pub/'
d=json.load(open(T+'data.json'));assert len(d)==399 and all(x['name']!='수박' for x in d)
i=399;id='c_'+hashlib.md5('수박'.encode()).hexdigest()[:10]
for k,sz,f,ver in(('cookie',120,'cookie',0),('pet',72,'pet',0),('candy',80,'candy',0)):
  s=Image.open(T+k+'.webp').convert('RGBA');n=Image.new('RGBA',(s.width,max(s.height,25*sz)));n.paste(s,(0,0))
  im=Image.open('/home/user/w/img/'+f+'.webp').convert('RGBA');print(k,im.size)
  if k=='candy':
    im.thumbnail((sz,sz));n.paste(im,(i%16*sz+(sz-im.width)//2,i//16*sz+(sz-im.height)//2),im)
  else: fit_cookie(n,im,i,sz)
  n.save(O+k+'.webp','WEBP',quality=90)
d.append({'id':id,'name':'수박','type':'cookie','rarity':'에픽','petName':'수박트리','petRar':'에픽','cookie':1,'candy':1,'pet':1})
json.dump(d,open(O+'data.json','w'),ensure_ascii=False,separators=(',',':'))
