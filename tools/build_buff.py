# 버프 아이콘 기준표(buff.png): ALL/축복 폴더의 그림에 이름을 붙여 한 장으로 만든다. 사용: python3 build_buff.py [저장 위치]
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
S='/mnt/project-files/ALL/축복/'
# 분홍 시계는 랜챌 캡처에서 잘라낸 그림이고, 뜻은 사용자가 '아마'라고 알려 준 추정이다
L=[('광속질수시 모든 젤리 점수 증가','광속질주 중 모든 젤리 점수'),('거대화시 모든 젤리 점수 증가','거대화 중 모든 젤리 점수'),('거대화시 장애물 파괴점수 증가','거대화 중 장애물 파괴 점수'),('장애물 파괴 점수 증가','장애물 파괴 점수'),('장애물 통과 점수 증가','장애물 통과 점수'),
('모든 곰젤리 점수 증가','모든 곰젤리 점수'),('노란곰젤리 점수 증가','노란곰젤리 점수'),('분홈곰젤리 점수 증가','분홍곰젤리 점수'),('얼음곰젤리 점수 증가','얼음곰젤리 점수'),('일반 젤리 점수 증가','일반 젤리 점수'),
('모든 코인 점수 증가','모든 코인 점수'),('10초마다 점수 증가','10초마다 점수'),('보호막','보호막'),('구멍구출','구멍 구출'),('점프 추가','점프 추가'),('/mnt/project-files/cookie-ai/buff_icon/분홍 시계','아이템 지속시간 (추정)'),
# 아래 둘도 캡처에서 오린 그림. 왕곰젤리는 게임 말풍선으로, 해골은 사용자가 뜻을 확인해 줬다
('/mnt/project-files/cookie-ai/buff_icon/왕곰젤리','왕곰젤리 점수'),('/mnt/project-files/cookie-ai/buff_icon/해골','디버프: 충돌 피해 증가')]
fp=subprocess.run(['fc-match','-f','%{file}','sans:lang=ko'],capture_output=True,text=True).stdout
F=ImageFont.truetype(fp,17);W,H,N=190,150,6
C=Image.new('RGB',(W*N,H*3),'#3f2508');d=ImageDraw.Draw(C)
for i,(f,n) in enumerate(L):
    im=Image.open((f if f[0]=='/' else S+f)+'.png').convert('RGBA');im=im.crop(im.getchannel('A').getbbox() or None);k=92/max(im.size);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    x,y=i%N*W,i//N*H;C.paste(im,(x+(W-im.width)//2,y+10+(92-im.height)//2),im)
    t=[n] if d.textlength(n,font=F)<W-8 else n.split(': ',1) if ': ' in n else [n[:n.index(' 중')+2],n[n.index(' 중')+3:]]
    for j,s in enumerate(t):d.text((x+(W-d.textlength(s,font=F))/2,y+106+j*20),s,fill='white',font=F)
C.save(sys.argv[1] if len(sys.argv)>1 else 'buff.png');print(C.size)
