import json
p='/home/user/w/live/ability.json'
D=json.load(open('/home/user/w/live/data.json'));A=json.load(open(p));I=A['items']
def S(nm,v=None,b=None,e=None):
    r=[r for r in D if r['name']==nm];assert len(r)==1,nm;o=I[r[0]['id']]
    if v:o['v']=v
    if b:o['b']=o['b'].replace(*b) if isinstance(b,tuple) else b
    if isinstance(b,tuple):assert b[1] in o['b'],nm
    if e:assert e[0] in o['e'],nm;o['e']=o['e'].replace(*e)
S('거룩한 태양의 검','12레벨 장애물 베기 점수 688,500. 6각인: 장애물 베기 점수 810,000',('+96,000','+60,000'))
S('골드베리방울','12레벨 점등 점수 1,219,500. 6각인: 점등 점수 1,435,000')
S('낙원 나침반','12레벨 생명가루 덩어리 젤리 3,648,000. 6각인: 생명가루 덩어리 젤리 4,320,000')
S('다이너마이트 보물상자','12레벨 아이템 젤리 점수 138,000. 6각인: 아이템 젤리 점수 180,000',('+33,000','+25,000'))
S('단짝나비 브로치','12레벨 비늘가루 젤리 267,200. 6각인: 비늘가루 젤리 332,000',('+25,500','+32,000'))
S('말랑반죽 밀대','12레벨 반죽 젤리 1,742,500. 6각인: 반죽 젤리 2,050,000')
S('명예로운 기사의 검','12레벨 조각난 젤리 548,000. 6각인: 젤리 베기 점수 +202,500')
S('무지개젤리 물감','12레벨 물감 묻은 젤리 점수 86,500. 6각인: 물감 묻은 젤리 점수 102,000',('+14,100','+8,000'),('9.3초','8.3초'))
S('불꽃 고리 반지','12레벨 폭발 점수 4,760,000. 6각인: 폭발 점수 5,600,000')
S('상냥한 유령 곰인형','12레벨 유령곰젤리 519,000. 6각인: 모든 곰젤리 점수 +2,750',('+1,650','+1,350'))
S('생생 생과일주스','12레벨 과일 주스 젤리 2,860,500. 6각인: 과일 주스 젤리 3,630,000',('+400,000','+380,000'),('6.5초','6.16초'))
S('우유속에 초코샌드','12레벨 초코샌드 젤리 1,795,000, 우유 젤리 2,295,000. 6각인: 초코샌드 젤리 2,200,000, 우유 젤리 2,700,000',None,('100,000점','500,000점'))
S('유령퇴치 부적 스티커','12레벨 유령 눈물 젤리 511,700. 6각인: 유령 눈물 젤리 602,000','유령 눈물 젤리 점수 +44,600: 흑마늘, 김, 백김치')
S('일렉트릭쇼크 큐브','12레벨 전자 젤리 67,200. 6각인: 전자 젤리 84,000')
S('작은 별 무드등','12레벨 별빛 젤리 688,500. 6각인: 별빛 젤리 801,000',('밀키웨이','밀키웨이, 구겔호프'))
S('짝짝짝 응원수술','12레벨 응원 수술 젤리 99,300. 6각인: 응원 수술 젤리 117,000')
S('최신형 파프북','12레벨 해킹 젤리 130,900. 6각인: 해킹 젤리 154,100',None,('15초','16.5초'))
S('핫핫 스파이시 터보엔진','12레벨 바람 보호막 점수 768,000. 6각인: 바람 보호막 점수 1,020,500')
S('행운의 클로버 귀걸이','12레벨 행운의 클로버 젤리 209,500. 6각인: 행운의 클로버 젤리 247,000','행운의 클로버 젤리 점수 +18,500: 샤벳상어, 츄러스, 생크림담비')
json.dump(A,open(p,'w'),ensure_ascii=False,separators=(',',':'))
p='/home/user/w/live/index.html';h=open(p).read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
R("function renderDex(){","""/* badge for a change or release within the last month; k: c own, p/q pet. A note the user wrote wins */
function recentTag(r,k='c'){
  const n=notes[r.id]||{},a=AB[r.id]||{},q=k==='c'?'':k;
  if(!q&&n.change)return !n.changeDate||isRecent(n.changeDate)?n.change:'';
  return !q&&isRecent(a.r)?'신규':isRecent(a[q+'x'])?'조정':isRecent(a[q+'u'])?'버프':'';
}
const TAGC={버프:'b',너프:'n',조정:'x',신규:'w'};
const tagHtml=(t,inline,pre='')=>t?`<span class="tag ${TAGC[t]||'n'}"${inline?' style="position:static;margin-inline-start:4px"':''}>${esc(pre+t)}</span>`:'';
const changedNow=r=>['c','p','q'].some(k=>recentTag(r,k));
function renderDex(){""")
R(".tag.n{background:var(--nerf)}",".tag.n{background:var(--nerf)}.tag.x{background:#7a5c00}.tag.w{background:#2f62a0}")
R("const okM=r=>!fm||(fm==='memo')===hasMemo(r.id);","const okM=(r,k)=>!fm||(fm==='chg'?(k?!!recentTag(r,k):changedNow(r)):(fm==='memo')===hasMemo(r.id));")
R("&&okM(x.r)):[]","&&okM(x.r,x.k)):[]")
R("""const tag=n.change==='버프'?'<span class="tag b">버프</span>':n.change==='너프'?'<span class="tag n">너프</span>':'';""","const tag=tagHtml(recentTag(c));")
R("""<span class="dot" title="메모 있음"></span>':''}<span style="display:grid""","""<span class="dot" title="메모 있음"></span>':''}${tagHtml(recentTag(x.r,x.k))}<span style="display:grid""")
R('<button data-v="none" aria-pressed="false">메모 없음</button>','<button data-v="none" aria-pressed="false">메모 없음</button><button data-v="chg" aria-pressed="false">최근 한 달 변경</button>')
R("<b>${esc(c.name)}</b>${c.note?","<b>${esc(c.name)}</b>${r?tagHtml(recentTag(r),1)+tagHtml(recentTag(r,'p'),1,'펫 ')+tagHtml(recentTag(r,'q'),1,'펫 '):''}${c.note?")
R("note:`신쿠키 (${AB[r.id].r})`","note:`${AB[r.id].r} 출시`")
i=h.index("note:`${c.tag==='조정'?'조정':'상향'} (${c.d})");j=h.index("}));",i)
h=h[:i]+"note:`${c.d} ${c.tag==='조정'?'조정, 좋아진 점과 나빠진 점이 섞임':'상향'}`"+h[j:]
R("if(picks)renderPicks();","if(picks)renderPicks();")
R("abDate=a.date||'';renderChanges()","abDate=a.date||'';renderDex();renderChanges()")
R("map(c=>c.name+(c.note?'('+c.note+')':''))","map(c=>{const r=byName(c.name),t=r&&recentTag(r),pt=r&&(recentTag(r,'p')||recentTag(r,'q')),x=[c.note,t&&'최근 한 달 '+t,pt&&'펫 최근 한 달 '+pt].filter(Boolean).join(', ');return c.name+(x?'('+x+')':'')})")
i=h.index("""<span class="tag ${c.tag==='버프'""");j=h.index("</span>",i)+7
h=h[:i]+"${tagHtml(c.tag,1)}"+h[j:]
R('ability.json?v=9','ability.json?v=10')
open(p,'w').write(h)
h=open(p).read()
R(".tag.x{",".tag.adj{");R("조정:'x'","조정:'adj'");R(".tag.w{",".tag.nw{");R("신규:'w'","신규:'nw'")
R('<option>버프</option><option>너프</option>','<option>버프</option><option>조정</option><option>너프</option>')
open(p,'w').write(h)
