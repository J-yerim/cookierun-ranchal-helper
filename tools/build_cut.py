"""큰 그림판을 화면에 바로 쓰는 작은 조각으로 자른다. 페이지는 보이는 칸이 든 조각만 불러온다.
  cookie.webp skin.webp              -> cut/c/N.webp cut/s/N.webp           한 조각에 8칸
  treasure.webp pet.webp candy.webp  -> cut/t/N.webp cut/p/N.webp cut/m/N.webp  한 조각에 16칸(그림판 한 줄)
  big/N.webp skinb/N.webp            -> cut/b/N.webp cut/k/N.webp           한 조각에 8칸 (창에서 크게 보는 그림)
조각 번호 = 칸 번호 // 한 조각의 칸 수. 빈 조각은 만들지 않는다. index.html의 CUT, BIGN과 칸 수가 같아야 한다.
그림판(cookie.webp 등)을 바꾸면 이것을 다시 돌리고, cut/ 폴더를 같이 올리고, index.html의 CUTV를 1 올린다.
원래 그림판은 캡처 인식에 쓰므로 cookie, treasure, pet, pet2, skin은 사이트에 그대로 둔다. big, skinb, candy는 올리지 않아도 된다.
쓰는 법: python3 build_cut.py app폴더 [종류 글자들, 예: cb]"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
app=Path(sys.argv[1]);want=sys.argv[2] if len(sys.argv)>2 else 'cstpmbk'
K={'c':('cookie.webp',120,8),'s':('skin.webp',128,8),'t':('treasure.webp',80,16),'p':('pet.webp',72,16),'m':('candy.webp',80,16),'b':('big',300,8),'k':('skinb',256,8)}
jobs=[]
for k in want:
    src,c,n=K[k];out=app/'cut'/k;out.mkdir(parents=True,exist_ok=True)
    for old in out.glob('*.webp'):old.unlink()
    sheets=[(0,app/src)] if src.endswith('.webp') else [(int(f.stem)*16,f) for f in (app/src).glob('*.webp')]
    for base,f in sheets:
        S=Image.open(f).convert('RGBA')
        for y in range(-(-S.height//c)):
            for x in range(0,16,n):
                im=S.crop((x*c,y*c,(x+n)*c,(y+1)*c))
                if im.getchannel('A').getbbox():jobs.append((im,out/f'{(base+y*16+x)//n}.webp'))
def save(j):
    j[0].save(j[1],'WEBP',quality=90,alpha_quality=90,method=6);return j[1].parent.name,j[1].stat().st_size
with ThreadPoolExecutor(4) as P:R=list(P.map(save,jobs))
for k in want:
    z=[b for a,b in R if a==k];print(k,len(z),'개, 평균',sum(z)//len(z)//1024,'KB, 합계',sum(z)//1024,'KB')
