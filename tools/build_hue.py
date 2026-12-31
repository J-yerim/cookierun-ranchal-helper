"""data.json, skin.json, 그림판 -> hue.json: 상세 창과 도감 카드 접시 색 [색상각, 채도]. 쿠키나 스킨을 추가하면 다시 실행한다.
키: 도감 id, 스킨은 '쿠키|스킨이름'. 도감 카드 접시용: 쿠키의 펫은 'id|p'와 'id|q', 펫 스킨은 '쿠키|스킨이름|p'"""
import json,sys,colorsys,numpy as np
from PIL import Image
A=sys.argv[1] if len(sys.argv)>1 else '.'
d=json.load(open(A+'/data.json'));sk=json.load(open(A+'/skin.json'))['list']
S={k:Image.open(f'{A}/{k}.webp').convert('RGBA') for k in('cookie','pet','pet2','treasure','skin')}
def hue(s,i):
    z=s.width//16;x,y=i%16*z,i//16*z
    c=np.asarray(s.crop((x,y,x+z,y+z)).resize((48,48)));px=c[c[...,3]>200][:,:3]/255.
    h=np.zeros(36);t=np.zeros(36)
    for r,g,b in px:
        H,q,V=colorsys.rgb_to_hsv(r,g,b)
        if V<.18 or q<.18: continue
        w=q*V*(.35 if .04<H<.11 and .3<q<.85 else 1)  # 쿠키 반죽색은 거의 모두에게 있어서 덜 센다
        k=int(H*36)%36;h[k]+=w;t[k]+=q*w
    if len(px)==0 or h.sum()<len(px)*.03: return [30,12]
    n=h+np.roll(h,1)+np.roll(h,-1);k=int(n.argmax());ks=[(k-1)%36,k,(k+1)%36]
    a=sum(h[j]*np.exp(2j*np.pi*(j+.5)/36) for j in ks)
    return [int(np.degrees(np.angle(a))%360),int(min(70,30+60*t[ks].sum()/max(h[ks].sum(),1e-6)*min(1,n.max()/h.sum()*1.6)))]
o={}
for i,r in enumerate(d):
    if r.get('noimg'): continue
    k='treasure' if r.get('treasure') else 'cookie' if r.get('cookie') else 'pet' if r.get('pet') else None
    if k: o[r['id']]=hue(S[k],r.get('si',i))
    if r.get('pet'): o[r['id']+'|p']=hue(S['pet'],r.get('si',i))
    if r.get('pet2'): o[r['id']+'|q']=hue(S['pet2'],r.get('si',i))
for i,s in enumerate(sk):
    if s.get('g'): o[s['cookie']+'|'+s['name']+('|p' if s.get('pet') else '')]=hue(S['skin'],i)
import os
if os.path.exists(A+'/hue.json'): o.update({k:v for k,v in json.load(open(A+'/hue.json')).items() if k in o})  # 이미 있던 색은 그대로 둔다. 그림을 바꿨으면 그 줄을 지우고 실행
json.dump(o,open(A+'/hue.json','w'),ensure_ascii=False,separators=(',',':'));print(len(o))
