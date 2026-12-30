"""스킨 그림을 사이트용으로 묶는다.
  skin.webp   한 칸 128px, 한 줄 16칸 (목록과 캡처 비교용)
  skinb/N.webp  한 칸 256px, 한 장에 16칸 (스킨 창에서 크게 보기용, 등급이 있는 스킨만, 쿠키 다음에 펫)
  skin.json   {v, list:[{cookie, pet, name, g 스킨 등급, pn 쿠키 도감의 펫 이름, ps 펫 스킨 이름, m 짝 쿠키 스킨, b 큰 그림 번호, l 한정 종류, z 확대}]}
읽는 곳: ALL/cookie/스킨/등급/  쿠키이름_스킨이름.png        예) 감초_해골비술사.png
                              한정 스킨은 뒤에 종류를 붙인다. 예) 난초_달콤한 마음의 해결사_발렌타인.png
                              (신년 발렌타인 화이트데이 할로윈 9주년 그챔 월챔 쿠림픽 시즌 쿠모탑 젬 산리오 티니핑 새우깡 한정)
        ALL/pet/스킨/등급/     쿠키이름_스킨이름_펫 스킨 전체 이름.png  예) 달빛술사_최초의 빛_새벽빛 선캐쳐 별빛 드림캐쳐.png
                              한정 종류는 쿠키처럼 맨 뒤에 붙인다. 예) 알로에_행성 탐사대원_행성 탐사대원 알로드론_젬.png
        (스킨 이름을 모르면 감초_1.png 처럼 번호로 적는다. 사이트에는 "이름 확인 중"으로 나온다. F/W 처럼 / 가 든 이름은 F-W 로 적는다)
        cookie-ai/skin_from_captures/  캡처에서 오린 그림. 비교에만 쓰고 검색에는 안 나온다. 이름이 _펫 으로 끝나면 펫
쓰는 법: python3 build_skin.py data.json 결과폴더"""
import hashlib,json,sys,unicodedata
from pathlib import Path
from PIL import Image
P=Path('/mnt/project-files');data,out=Path(sys.argv[1]),Path(sys.argv[2])
# 지팡이나 더듬이가 길어 쿠키 몸이 작아 보이는 스킨은 목록과 스킨 창에서 이만큼 키운다
# '쿠키|스킨', or '쿠키|펫|스킨' for a pet's -> the day the skin came out (from cookierun.wiki); the site sorts by it inside a grade
DAYS=json.loads((Path(__file__).parent.parent/'data'/'skin_dates.json').read_text(encoding='utf-8'))
# '쿠키|펫|펫 스킨' -> the cookie skin it comes with (from cookierun.wiki); a pet skin sold on its own is not listed
PAIRS=json.loads((Path(__file__).parent.parent/'data'/'skin_pairs.json').read_text(encoding='utf-8'))
# '쿠키|펫|펫 스킨' -> the event of a pet skin whose file name says nothing; the same as its cookie skin's
PET_LIMITED=json.loads((Path(__file__).parent.parent/'data'/'pet_limited.json').read_text(encoding='utf-8'))
# file names that say only 한정, or nothing, for a skin whose event is known
LIMITED={'불량 선도부장': '크럼블',
    '빛나는 왕관': '로얄클럽',
    '절차탁마': '시즌 11',
    '도넛행성 에일리언 도넛킹': '할로윈',
    '쇼콜라떼 F/W 컬렉션 모델': '패션위크',
    '에시드 F/W 컬렉션 모델': '패션위크',
    '디저트 숲의 엘프가 된': '시즌스페셜',
    '치즈 광산의 드워프가 된': '시즌스페셜',
    '소다물총 개발자': '송끄란'}
ZOOM={('람부탄','천년숲의 길잡이'):1.13,('자두','경지에 다다른 권법'):1.09,('생일케이크','오색찬란 양초파티'):1.1,('요거트베리','자줏빛 밤의 권속'):1.1}
GRADES=['레전더리','슈퍼에픽','챔피언스','에픽','레어','커먼']
n=lambda s:unicodedata.normalize('NFC',s)
flat=lambda s:n(s).replace(' ','')
C=[r for r in json.loads(data.read_text(encoding='utf-8')) if r['type']=='cookie']
cook={flat(r['name']):r['name'] for r in C};pets={flat(r[k]):r['name'] for r in C for k in('petName','petName2') if r.get(k)}
for k in list(cook):cook.setdefault(k.removesuffix('쿠키') if len(k.removesuffix('쿠키'))>1 else k,cook[k])
def owner(stem,pet):
    head=flat(stem.split('_')[0]);head2=head.removesuffix('맛쿠키').removesuffix('쿠키')
    for t in ((pets,cook) if pet else (cook,)):
        for h in (head,head2):
            if h in t:return t[h]
        hit=[k for k in t if flat(stem).startswith(k)]
        if hit:return t[max(hit,key=len)]
found,bad=[],[]
for d,pet in((P/'ALL/cookie/스킨',0),(P/'ALL/pet/스킨',1),(P/'cookie-ai/skin_from_captures',None)):
    if not d.is_dir():continue
    for f in sorted(d.rglob('*')):
        if f.suffix.lower() not in('.png','.jpg','.jpeg','.webp'):continue
        s=n(f.stem);isp=pet if pet is not None else int(s.endswith('_펫'))
        c=owner(s,isp)
        if not c:bad.append(f.name);continue
        r=next(r for r in C if r['name']==c)
        part=s.removesuffix('_펫').split('_',3 if isp else 2)
        e={'cookie':c,'pet':isp,'name':(part[1] if len(part)>1 else '스킨').replace('F-W','F/W').replace('S-S','S/S')}
        g=next((g for g in GRADES if g in [n(x) for x in f.relative_to(d).parts[:-1]]),'')
        if g:e['g']=g
        # 펫이 둘인 쿠키는 파일 이름에 든 펫 이름으로 어느 펫의 스킨인지 안다
        pn=next((r[k] for k in('petName2','petName') if isp and r.get('petName2') and flat(r[k]) in flat(s)),'')
        if pn:e['pn']=pn
        if isp and len(part)>2:e['ps']=part[2]
        if len(part)>2+isp:e['l']=part[2+isp]
        if not isp and e['name'] in LIMITED:e['l']=LIMITED[e['name']]
        # a legendary pet skin comes out with the cookie skin of the same name
        day=DAYS.get('|'.join([c,pn or r['petName'],e['name']])) if isp else ''
        if isp and (m:=PAIRS.get('|'.join([c,pn or r['petName'],e['name']]))):e['m']=m
        if isp and (x:=PET_LIMITED.get('|'.join([c,pn or r['petName'],e['name']]))):e['l']=x
        if day:=day or DAYS.get(c+'|'+e['name']):e['d']=day
        elif g:print('no release day in data/skin_dates.json:',c,e['name'])
        if not isp and (c,e['name']) in ZOOM:e['z']=ZOOM[c,e['name']]
        found.append((e,f))
def trimmed(f,box):
    im=Image.open(f).convert('RGBA');b=im.getchannel('A').getbbox()
    if b:im=im.crop(b)
    if max(im.size)>box:im.thumbnail((box,box),Image.LANCZOS)
    return im
def sheet(ims,cell):
    S=Image.new('RGBA',(16*cell,max(1,-(-len(ims)//16))*cell),(0,0,0,0))
    for i,im in enumerate(ims):S.paste(im,(i%16*cell+(cell-im.width)//2,i//16*cell+(cell-im.height)//2))
    return S
S=sheet([trimmed(f,124) for _,f in found],128);S.save(out/'skin.webp',quality=80,method=6)
big=sorted(((e,f) for e,f in found if e.get('g')),key=lambda x:x[0]['pet'])
(out/'skinb').mkdir(exist_ok=True)
for old in (out/'skinb').glob('*.webp'):old.unlink()
tot=0
for k in range(0,len(big),16):
    for j,(e,_) in enumerate(big[k:k+16]):e['b']=k+j
    p=out/'skinb'/f'{k//16}.webp';sheet([trimmed(f,250) for _,f in big[k:k+16]],256).save(p,quality=82,method=5);tot+=p.stat().st_size
L=[e for e,_ in found]
v=hashlib.md5((out/'skin.webp').read_bytes()).hexdigest()[:8]
(out/'skin.json').write_text(json.dumps({'v':v,'list':L},ensure_ascii=False,separators=(',',':')),encoding='utf-8')
print(len(L),'장',S.size,(out/'skin.webp').stat().st_size,'바이트, 큰 그림',len(big),'장',tot,'바이트');print('쿠키 이름을 못 찾은 파일:',bad) if bad else None
