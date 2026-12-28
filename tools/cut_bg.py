"""배경이 붙은 스킨 그림(jpeg, webp, 화면 캡처)을 투명 배경 png로 만든다.
쓰는 법: python3 cut_bg.py 그림 결과.png [여백으로 볼 색 차이, 기본 14]
이미 투명한 그림은 그대로 png로만 바꾼다. 네 귀퉁이가 한 가지 색(검정, 흰색 등)일 때만 지운다."""
import sys
import numpy as np
from PIL import Image,ImageOps
from scipy import ndimage as N
src,out=sys.argv[1:3];tol=int(sys.argv[3]) if len(sys.argv)>3 else 14
im=ImageOps.exif_transpose(Image.open(src)).convert('RGBA');a=np.asarray(im).astype(float)
if (a[...,3]<10).mean()>.05:im.crop(im.getchannel('A').getbbox()).save(out);print('이미 투명해요',im.size);sys.exit()
c=a[...,:3];cor=np.array([c[:4,:4],c[:4,-4:],c[-4:,:4],c[-4:,-4:]]).reshape(-1,3);bg=np.median(cor,0)
if np.abs(cor-bg).max()>40:sys.exit('귀퉁이 색이 서로 달라서 배경을 정할 수 없어요')
c=np.pad(c,((4,4),(4,4),(0,0)));c[:4]=c[-4:]=bg;c[:,:4]=c[:,-4:]=bg # 그림이 가장자리에 닿아 있어도 되게
d=np.abs(c-bg).max(2);lab,n=N.label(d<=tol)
edge=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])-{0}
# 가장자리와 이어진 곳, 그리고 팔과 지팡이 사이처럼 갇힌 배경(완전히 배경색이고 넓은 곳)을 지운다
size=N.sum(np.ones_like(lab),lab,range(n+1));flat=N.median(d,lab,range(n+1))
mask=np.isin(lab,[i for i in range(1,n+1) if i in edge or size[i]>=12 and flat[i]<=6])
# jpeg 얼룩으로 살짝 떠 있는 배경 찌꺼기까지 넓힌다
mask=N.binary_dilation(mask,iterations=5,mask=mask|(d<=tol*2))
# 떨어져 남은 부스러기도 지운다
l2,k=N.label(~mask);z=N.sum(np.ones_like(l2),l2,range(k+1));mask|=np.isin(l2,[i for i in range(1,k+1) if z[i]<14])
# 경계 두 픽셀은 안쪽 색을 기준으로 반투명하게 되돌린다
dist,idx=N.distance_transform_edt(~mask,return_indices=True);inner=dist>=2.5
ii=N.distance_transform_edt(~inner,return_distances=False,return_indices=True);fc=c[ii[0],ii[1]]
rim=(dist>0)&(dist<2.5);v=fc-bg;al=np.clip(((c-bg)*v).sum(2)/np.maximum((v*v).sum(2),1),0,1)
A=np.where(mask,0,1.);A[rim]=np.where(dist[rim]<1.5,al[rim],np.maximum(al[rim],.9))
rgb=c.copy();r1=rim&(A<1);rgb[r1]=np.clip((c[r1]-bg*(1-A[r1])[:,None])/np.maximum(A[r1],.15)[:,None],0,255)
o=Image.fromarray(np.dstack([rgb,A*255]).round().astype('uint8'),'RGBA');o=o.crop(o.getchannel('A').point(lambda x:255*(x>20)).getbbox());o.save(out);print(im.size,'→',o.size,'배경색',bg,'지운 넓이 %.0f%%'%(mask.mean()*100))
