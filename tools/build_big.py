# 도감 창에 크게 보일 그림: 작은 그림판과 같은 칸 배치로 16개씩 한 줄(big/<줄>.webp)
import json,os,sys
from multiprocessing import Pool
from PIL import Image
import numpy as np
SZ=300;ROOT=os.environ.get('ALL','/mnt/project-files/ALL')
def fit_cookie(sh,im,i,sz):
    a=np.array(im)[...,3]; ys,xs=np.where(a>24)
    im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    box=round(sz*104/120); r=box/max(im.width,im.height); im=im.resize((max(1,round(im.width*r)),max(1,round(im.height*r))),Image.LANCZOS)
    al=np.array(im)[...,3].astype(float); col=al.sum(0); mc=(col*np.arange(im.width)).sum()/col.sum()
    c=im.width/2+(mc-im.width/2)*0.8
    ox=max(0,min(sz-im.width,round(sz/2-c))); oy=(sz-im.height)//2
    sh.paste(im,(i%16*sz+ox,oy),im)
def files(d): return {f[:-4]:f'{ROOT}/{d}/{r}/{f}' for r in os.listdir(f'{ROOT}/{d}') for f in os.listdir(f'{ROOT}/{d}/{r}') if f.endswith('.png')}
def row(a):
    y,L,out=a; sh=Image.new('RGBA',(16*SZ,SZ))
    for i,k,p in L:
        if k.endswith('@small'):  # no original file: enlarge the small sheet's cell
            c={'cookie':120,'treasure':80,'pet':72}[k[:-6]]; m=Image.open(f'{out}/../{k[:-6]}.webp').convert('RGBA').crop((p%16*c,p//16*c,p%16*c+c,p//16*c+c)).resize((SZ,SZ),Image.LANCZOS); sh.paste(m,(i%16*SZ,0),m); continue
        im=Image.open(p).convert('RGBA')
        if k=='treasure':
            r=SZ/max(im.size); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS); sh.paste(im,(i%16*SZ+(SZ-im.width)//2,(SZ-im.height)//2),im)
        else: fit_cookie(sh,im,i,SZ)
    sh.save(f'{out}/{y}.webp','WEBP',quality=82,method=3); return y,len(L)
if __name__=='__main__':
    D=json.load(open(sys.argv[1])); out=sys.argv[2]; F={'cookie':files('cookie'),'treasure':files('treasure'),'pet':files('pet')}; rows={};miss=[]
    for n,r in enumerate(D):
        i=n; k='treasure' if r.get('treasure') else 'cookie' if r.get('cookie') else 'pet' if r.get('pet') else None
        if not k or r.get('noimg'): continue
        nm=r['petName'] if k=='pet' else r['name']; p=F[k].get(nm) or F[k].get('이'+nm) or F[k].get(nm.replace('회중시계','회전시계'))
        if p: rows.setdefault(i//16,[]).append((i,k,p))
        else: miss.append(r['name']); rows.setdefault(i//16,[]).append((i,k+'@small',r.get('si',n)))
    print('missing',miss)
    with Pool(4) as P: print(P.map(row,[(y,L,out) for y,L in sorted(rows.items())]))
