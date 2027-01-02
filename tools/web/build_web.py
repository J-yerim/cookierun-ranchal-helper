"""원본 original/ -> AI 없이 도는 웹사이트 web/ (Vercel로 배포). 쓰는 법: 저장소 맨 위 폴더에서 python3 tools/web/build_web.py [내보낸 폴더]
원본에서 적고 고치는 기능을 빼고(read_only.py) 캡처 인식과 추천을 AI 없는 것으로 바꾼다. 그림과 목록은 original/ 것을 그대로 복사한다.
추천 쿠키 목록은 picks.json에서 고친다. 시즌 정보와 보물 팁(guide.json)은 원본 사이트 저장소에만 있다. 그 내용을 내보낸 notes.jsonl, meta.jsonl, seasons.jsonl이 든 폴더를 주면 새로 만들고, 안 주면 지금 web/guide.json을 그대로 쓴다.
추천 기준과 시즌 조합 이벤트는 judge.js, 카드 찾기는 find.js와 scan.js, 그림 비교는 rank.js, 그 안의 무거운 계산은 fast.js와 fast.wat, 버프 읽기는 buff.js."""
import base64,hashlib,json,re,shutil,sys,pathlib
import read_only,tone
here=pathlib.Path(__file__).resolve().parent;root=here.parent.parent;src,out=root/'original',root/'web'
guide=json.dumps(read_only.guide(sys.argv[1]),ensure_ascii=False,indent=1) if len(sys.argv)>1 else (out/'guide.json').read_text('utf-8')
g=json.loads(guide);g['picks']=json.loads((here/'picks.json').read_text('utf-8'));guide=json.dumps(g,ensure_ascii=False,indent=1)  # 추천 쿠키는 웹 버전 것을 쓴다
if out.exists():shutil.rmtree(out)
shutil.copytree(src,out,ignore=shutil.ignore_patterns('buff.png','index.html'))
(out/'guide.json').write_text(guide,'utf-8')
s=read_only.html;URL='https://cookierun-ranchal-helper.vercel.app'  # 사이트 주소가 바뀌면 여기도 고친다
J=lambda n:(here/n).read_text('utf-8')
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def cut(a,z,b=''):
    """a부터 z 앞까지를 b로"""
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); i=s.index(a); j=s.index(z,i+1); s=s[:i]+b+s[j:]
# --- 글 ---
r('<title>랜챌 도우미</title>','<title>쿠키런 랜챌 도우미</title>')
DESC='랜챌 화면을 캡처해 올리면 쿠키, 보물, 버프를 읽고 셋 중 누구를 고를지 알려 드려요.'
n=len(s);s=re.sub(r'<meta name="claude:search"[^>]*>',lambda m:f'''<meta name="description" content="{DESC}">
<meta property="og:type" content="website"><meta property="og:title" content="쿠키런 랜챌 도우미"><meta property="og:description" content="{DESC}">
<meta property="og:image" content="{URL}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.png"><link rel="apple-touch-icon" href="icon.png">''',s);assert len(s)!=n
r('<i class="knob" aria-hidden="true"></i>질문하기</button>','<i class="knob" aria-hidden="true"></i>카드 고르기</button>')
r('랜챌 화면을 캡처해 올리면 쿠키와 보물을 알아보고 골라 드려요.','랜챌 화면을 캡처해 올리면 쿠키, 보물, 버프를 읽고 골라 드려요. ')
r('질문에 답할 때도 이 목록을 참고해요.','카드를 고를 때도 이 목록을 참고해요.',2)
r(' multiple hidden>',' hidden>')
r('끌어 놓거나 Ctrl+V로 붙여 넣어도 돼요. </span>최대 4장.','끌어 놓거나 Ctrl+V로 붙여 넣어도 돼요. </span>주자 선택 화면 전체가 나오게 찍어 주세요.')
cut('        <label class="l" for="q">','        <label class="l">비교할 쿠키','''        <div class="l" id="rollsL" style="margin-top:16px">다시 뽑기가 남아 있나요?</div>
        <div class="seg" id="rolls" role="group" aria-labelledby="rollsL"><button type="button" data-v="1" aria-pressed="true">남아 있어요</button><button type="button" data-v="0" aria-pressed="false">없어요</button></div>
''')
r('<button class="btn" id="go">물어보기</button>','<button class="btn" id="go">추천 보기</button>')
cut('        <p class="hint" style="margin:12px 0 0">캡처를 올리면 각자의','        <p class="status" id="askStatus">','''        <div class="row" style="margin-top:8px"><button class="btn alt" id="hand3">캡처 없이 직접 적기</button><button class="btn alt" id="toEv">시즌 이벤트 선택지 찾기</button></div>
        <p class="hint" style="margin:12px 0 0">캡처는 이 기기 안에서만 읽고 어디에도 보내지 않아요.</p>
''')
r('<h2>답변</h2><button class="btn alt" id="stop" hidden>멈추기</button>','<h2>추천</h2>')
r('<div id="res" hidden></div>','<p class="dis">선택을 돕기 위한 참고 자료일 뿐, 정답은 아닙니다.</p>\n        <div id="res" hidden></div>')
r('.hint{font-size:14px;color:var(--mute)}','.hint{font-size:14px;color:var(--mute)}.dis{margin:4px 0 0;font-size:14px;color:var(--mute);word-break:keep-all}.dis:has(+#res[hidden]){display:none}')
r('\n          <button class="btn alt" id="redo">고친 이름으로 다시 답하기</button>','')
r('잘못 읽은 이름은 직접 고칠 수 있어요.','잘못 읽은 이름과 버프는 직접 고칠 수 있어요.')
r('추천하는 카드에 왕관을 씌우고 이유를 알려 드려요.','추천하는 카드에 왕관을 씌우고 이유를 알려 드려요. 셋 다 아쉬우면 다시 뽑기를 권해요.')
r('답변 복사</button>','추천 복사</button>')
r('자주 쓰는 보물에는 팁도 적어 뒀어요.','맵이나 상황에 맞춰 쓰는 빌드 보물에는 팁도 적어 뒀어요.')
# --- 동작 ---
cut('function tBest(R,f){','function tTop(R,f){')
# 오래 걸리는 준비도 잘게 나눈다
r("pet,label,pn)=>{const im=await sheetImg(k)","pet,label,pn)=>{if(due())await nap();const im=await sheetImg(k)")
r("  for(const r of D){if(!r.cookie||!r.petName2)continue;const X","  for(const r of D){if(!r.cookie||!r.petName2)continue;if(due())await nap();const X")
r("async function refs(){\n  if(refCache)return refCache;","const refs=()=>refCache||(refCache=readRefs().catch(e=>{refCache=null;throw e}));\nasync function readRefs(){")
r("if(r.treasure&&!r.noimg){const i=r.si;","if(r.treasure&&!r.noimg){if(due())await nap();const i=r.si;")
r("return refCache={T};","return {T};")
# 큰 그림판은 화면을 멈추지 않는 방법으로 풀고, 30초 동안 안 쓰면 메모리에서 내린다
r("const sheetImg=k=>sheets[k]||(sheets[k]=new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=({c:","""const sheetNow={};let sheetT=0;
const freeSheets=()=>{if(busy){sheetT=setTimeout(freeSheets,30000);return}for(const k in sheets){delete sheets[k];sheetNow[k]?.close?.();delete sheetNow[k]}};
const openSheet=async u=>{try{const r=await fetch(u);if(!r.ok)throw 0;const b=await createImageBitmap(await r.blob());b.naturalWidth=b.width;b.naturalHeight=b.height;return b}catch(e){return new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=u})}};
const sheetImg=k=>{clearTimeout(sheetT);sheetT=setTimeout(freeSheets,30000);return sheets[k]||(sheets[k]=openSheet(({c:""")
r("'skin.webp?v='+(SK.v||1)})[k]}));","'skin.webp?v='+(SK.v||1)})[k]).then(i=>sheetNow[k]=i,e=>{delete sheets[k];throw e}))};")
r("out.push({cookie,pet,label,pn,im,x:","out.push({cookie,pet,label,pn,sk:k,x:")
r("d=pix(e.im,e.x,e.y,e.w,e.h,w,h)","d=pix(e.im||sheetNow[e.sk],e.x,e.y,e.w,e.h,w,h)")
r("d=two.map(n=>c.petD?.[e.name+'|'+n]??0)","d=two.map(n=>c.petD?.(e.name)[e.name+'|'+n]??0)")
r("return {cv:c,blob:await new Promise(ok=>c.toBlob(ok,'image/jpeg',.92))};",'return {cv:c};')
r("sample=null,imgs=[]","imgs=[]")
r('AB=a.items||{};abDate=a.date||\'\';renderDex();renderChanges()}).catch(()=>{}).finally(renderArt);','AB=a.items||{};abDate=a.date||\'\';renderDex();renderChanges()}).catch(()=>{}).finally(()=>{renderArt();dataIn()});')
i=s.rindex('})();');s=s[:i]+'  dataIn();\n'+s[i:]
r("k of 'ctpqs')sheetImg(k).catch(()=>{delete sheets[k]})})};","k of 'ctpqs')sheetImg(k).catch(()=>{delete sheets[k]})});getReady()};")
cut('const PRE=[','function setImgs(list)')
r('imgs=list.slice(0,4)','imgs=list.slice(0,1)')
cut('/* a capture is a question by itself',"$('drop').onclick=",'''let busy=false,again=false;
function addImgs(list){if(!list.length)return;$('file').value='';setImgs(list);if(busy){again=true;ctrl.abort()}else run()}
''')
r('$(\'askStatus\').textContent=\'이 화면에서는 버튼으로 붙여 넣을 수 없어요. 질문 칸을 누른 뒤 Ctrl+V(휴대폰은 길게 눌러 붙여넣기)를 해 주세요.\'',"$('askStatus').textContent='이 화면에서는 버튼으로 붙여 넣을 수 없어요. Ctrl+V를 누르거나 캡처 파일을 골라 주세요.'")
cut("function names(type){","const byName=")
r("let found=null,lastQ='',verdict=null,shotsDone=null;","let found=null,verdict=null;")
r('/* sprite sheets as images, for candidate boards sent to Claude */','/* sprite sheets as images, to compare a capture with */')
cut('async function board(cards){','const flat=')
cut('/* the buff box under a card: its colour',"const GR=","/* grades, low to high */\n")
cut('function buffGrade(T,hx){','/* captures: cut away black bars')
cut('/* one card cut out of the capture','/* local picture matching')
r("let PK=40;const LAY={cx:[-0.395,0.044,0.484],cw:0.39,y0:0.26,ch:0.56,hx:[0.29,0.51,0.72],hy:0.715,hs:0.2};\n",'')
cut('/* find the three treasure hexagons',"/* the card's frame colour",J('fast.js').replace('@@WASM@@',base64.b64encode((here/'fast.wasm').read_bytes()).decode())+J('find.js')+J('buff.js'))
cut('/* cookies in the order they look like the card: a rough pass','/* pets and art are scored',J('rank.js'))
cut('async function scanCards(T,boxes){','/* one card never holds',J('scan.js'))
cut('const evOf=r=>','function renderFound(){')
r(''' 틀린 것은 "틀렸어요, 다른 후보 보기"를 누르거나 직접 고친 뒤 "고친 이름으로 다시 답하기"를 눌러 주세요.''',''' 틀린 것을 고치면 추천이 바로 바뀌어요.''')
r("사진에서 찾은 것${found.screen?' · '+esc(found.screen):''}${found.reroll?' · 다시 뽑기 '+esc(found.reroll):''}.","카드 내용이에요.")
r('''${c.grade!=='없음'?`<div class="fr"><span>버프</span><input data-c="${i}" data-f="buff" value="${esc(c.buff||'')}" placeholder="예: 광속질주" aria-label="${esc(c.label)} 버프 효과"></div>`:''}''','''${c.grade!=='없음'?[0,1].map(j=>`<div class="fr"><span>버프 ${j+1}</span><select data-c="${i}" data-f="b${j}" aria-label="${esc(c.label)} 버프 ${j+1}">${['',...BUFFS.map(b=>b.n),ODD].map(n=>`<option value="${esc(n)}"${n===(c.buffs[j]||'')?' selected':''}>${esc(n||'없음')}</option>`).join('')}</select></div>`).join(''):''}''')
r('</h3><div class="row">${e?face(e,48):\'\'}<span>${!c.sure?\'<span class="unsure">확실하지 않음</span>\':\'\'}</span></div>','</h3><div class="row">${e?face(e,48):\'\'}<span>${!c.sure?\'<span class="unsure">확실하지 않음</span>\':\'\'}</span></div><div class="fr"><span>시즌 쿠키</span><select data-c="${i}" data-f="bonus" aria-label="${esc(c.label)} 시즌 쿠키"><option value="">아니요</option><option value="1"${c.bonus?\' selected\':\'\'}>네 (BONUS 표시)</option></select></div>')
r("c.pet=petOf(c,c.pet)}verdict=null;renderFound();renderRes()};","c.pet=petOf(c,c.pet)}renderFound();decide()};")
r("else if(/^(pet|grade|buff)$/.test(t.dataset.f))c[t.dataset.f]=t.value;else c.treasures[+t.dataset.f]=t.value.trim();verdict=null;renderRes()};","else if(t.dataset.f==='bonus')c.bonus=!!t.value;else if(/^b\\d$/.test(t.dataset.f)){c.buffs[+t.dataset.f[1]]=t.value;c.buff=c.buffs.filter(Boolean).join(', ')}else if(/^(pet|grade)$/.test(t.dataset.f)){c[t.dataset.f]=t.value;if(t.value==='없음'){c.buffs=[];c.buff=''}}else c.treasures[+t.dataset.f]=t.value.trim();decide()};")
cut('function kbFor(list){','/* the cards being compared')
r("treasures:[],sure:true})):[];","treasures:[],buffs:[],grade:'없음',sure:true})):[];")
cut('/* the answer opens with machine lines',"$('copy').onclick",J('judge.js'))
i=s.index("$('copy').onclick",s.index(J('judge.js'))+len(J('judge.js'))); j=s.index('\n',i); s=s[:i]+s[j+1:]
r("${GR.includes(c.grade)?`<span class=\"bf bf${GR.indexOf(c.grade)}\">${c.grade} 버프</span>`:''}","${GR.includes(c.grade)?`<span class=\"bf bf${GR.indexOf(c.grade)}\">${c.grade} 버프</span>`:''}${(c.buffs||[]).some(n=>BN[n])?`<span class=\"bi\">${c.buffs.filter(n=>BN[n]).map(n=>`<i role=\"img\" title=\"${esc(n)}\" aria-label=\"${esc(n)}\" style=\"--b:${BN[n].i}\"></i>`).join('')}</span>`:''}")
r('<small>${esc(c.label)}</small>${e?face(e,96)','<small>${esc(c.label)}</small>${c.bonus?\'<img class="bn" src="bonus.webp?v=1" alt="이번 시즌 쿠키" title="이번 시즌 쿠키">\':\'\'}${e?face(e,96)')
r('.rc .db{','.rc .bn{position:absolute;right:4px;top:30px;width:44px;height:auto;z-index:1}@media(max-width:760px){.rc .bn{width:34px;right:2px;top:26px}}.rc .bi{display:flex;gap:4px;margin-bottom:6px}.rc .bi i{width:30px;height:30px;background:url(bufficon.webp?v=1) calc(var(--b)*-30px) 0/auto 30px no-repeat}.rc .db{background:none;padding:0;margin:0 0 6px}\n#rolls{margin-bottom:4px}\n.rc .db{')
cut("  (window.claude?.use?claude.use('sample')","  try{\n    const g=await")
for bad in('sample','Claude','claude.use','waiting','lastQ',"$('q')","$('redo')","$('stop')",'kbFor','maxImg','물어보기'):
    assert bad not in s,(bad,s[max(0,s.index(bad)-60):s.index(bad)+60])
# --- 추천 쿠키: sort가 date인 순위는 쿠키가 마지막으로 나오거나 상향, 조정된 날이 늦은 것부터 보여 준다 ---
r("  return picks.tiers.map(t=>/신쿠키/.test","""  const byDate=t=>({...t,cookies:t.cookies.map(c=>{const a=AB[byName(c.name)?.id]||{},[d,w]=[[a.r,'출시'],[a.x,'조정'],[a.u,'상향']].filter(x=>x[0]).sort((p,q)=>p[0].localeCompare(q[0])).pop()||['',''];return {...c,d,show:[d&&dayName(d)+' '+w,c.note].filter(Boolean)}}).sort((p,q)=>q.d.localeCompare(p.d))});
  return picks.tiers.map(t=>t.sort==='date'?byDate(t):t).map(t=>/신쿠키/.test""")
# 신쿠키 칸에는 가장 최근 업데이트 날에 나오거나 상향된 쿠키만 둔다 (한 달이 지나면 칸이 사라진다)
r("  const list=[...now,...up].sort((a,b)=>b.d.localeCompare(a.d));","  const all=[...now,...up].sort((a,b)=>b.d.localeCompare(a.d)),list=all.filter(c=>c.d===all[0].d);")
r("desc:'최근 한 달 안에 나왔거나 상향된 쿠키와 펫. 나오면 우선 고려'","desc:`${dayName(list[0].d)} 업데이트에서 나왔거나 상향된 쿠키와 펫. 나오면 우선 고려`")
r("cookies:list}:t);","cookies:list}:t).filter(t=>t.cookies.length);")
# --- 시즌 이벤트 검색: 없으면 크게 알리고, 다른 시즌에 있으면 그 시즌으로 가는 버튼을 보여 준다 ---
r("""on?'<p class="hint">이 시즌 정보에 그 제목이 없어요. 제목 일부만 적거나 검색을 지우고 아래에서 골라 보세요.</p>':'';""","on?noEvent(q):'';")
r("$('sView').hidden=l.length>0;","$('sView').hidden=on;")
r("function renderEvents(){","""const evSeen={};
function noEvent(q){const k=evKey(q),at=Object.entries(seasons).filter(([id,v])=>id!==selSeason&&(evSeen[id]||(evSeen[id]=eventList(v.text||'').map(e=>[evKey(e.title),evKey(e.cond.join(' '))]))).some(([t,c])=>t.includes(k)||k.length>1&&c.includes(k)));
  return `<div class="noev" role="status"><b>${esc(seasons[selSeason]?.name||'이 시즌')}에는 없는 이벤트예요</b><p>${at.length?'다른 시즌에서 찾았어요. 눌러서 바로 볼 수 있어요.':'다른 시즌에도 없어요. 제목을 더 짧게 적어 보세요.'}</p><div class="row">${at.map(([id,v])=>`<button type="button" class="btn" data-go="${esc(id)}">${esc(v.name)}</button>`).join('')}<button type="button" class="btn alt" data-clear>검색 지우기</button></div></div>`}
$('evOut').addEventListener('click',e=>{const b=e.target.closest('[data-go],[data-clear]');if(!b)return;if(b.dataset.go){sTab='';selSeason=b.dataset.go;renderSeasons()}else{$('evq').value='';renderEvents();$('evq').focus()}});
function renderEvents(){""")
r('#evOut:not(:empty){margin-top:18px}','#evOut:not(:empty){margin-top:18px}.noev{padding:18px 20px;border-radius:16px;border:3px solid var(--nerf);background:var(--card)}.noev b{display:block;font-size:20px;line-height:1.35;color:var(--nerf);word-break:keep-all}.noev p{margin:6px 0 14px;word-break:keep-all}.noev .row{display:flex;flex-wrap:wrap;gap:8px}')
# --- 새 버전 안내: 사이트 파일이 하나라도 바뀌면 version.json의 표시가 바뀐다 ---
r('</main>','''</main>
<div id="fresh" role="status" hidden><span>새 버전이 나왔어요. 새로고침해 주세요.</span><button class="btn" id="freshGo">새로고침</button><button class="btn alt" id="freshNo" aria-label="안내 닫기">닫기</button></div>''')
# --- 맨 위로 버튼: 추천 카드를 작게 줄인 모양. 새 버전 안내가 떠 있는 동안에는 숨는다 ---
r('id="freshNo" aria-label="안내 닫기">닫기</button></div>','''id="freshNo" aria-label="안내 닫기">닫기</button></div>
<button type="button" id="toTop" aria-label="맨 위로" hidden><svg viewBox="0 0 58 60" width="58" height="60" aria-hidden="true"><rect x="5" y="6" width="52" height="53" rx="12" fill="#20120b"/><g class="k"><rect x="2" y="2" width="52" height="53" rx="12" fill="#fff" stroke="#20120b" stroke-width="4"/><path d="M4 36h48v7a10 10 0 0 1-10 10H14A10 10 0 0 1 4 43Z" fill="#ffd36e"/><path d="M2 36h52" stroke="#20120b" stroke-width="3"/><path d="M28 29V12M19.500 20.500 28 12l8.500 8.500" fill="none" stroke="#a3412c" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"/><text x="28" y="49.500" text-anchor="middle" font-family="CookieRun" font-weight="700" font-size="13" fill="#20120b">위로</text></g></svg></button>''')
r('#rolls{margin-bottom:4px}','#toTop{position:fixed;z-index:19;right:max(14px,env(safe-area-inset-right));bottom:calc(16px + env(safe-area-inset-bottom));padding:0;border:0;background:none;line-height:0;border-radius:14px;cursor:var(--hand);touch-action:manipulation}#toTop[hidden]{display:none}#toTop:active .k{transform:translate(3px,4px)}#fresh:not([hidden])+#toTop{display:none}@media(min-width:941px){#toTop{right:28px;bottom:28px}}\n#rolls{margin-bottom:4px}')
r('#rolls{margin-bottom:4px}','#fresh{position:fixed;z-index:20;left:50%;translate:-50% 0;bottom:calc(12px + env(safe-area-inset-bottom));width:max-content;max-width:calc(100vw - 24px);box-sizing:border-box;display:flex;align-items:center;gap:8px;padding:10px 10px 10px 16px;border-radius:16px;background:var(--card);color:var(--ink);border:3px solid var(--yel);font-weight:700;box-shadow:0 6px 24px #0006}#fresh[hidden]{display:none}#fresh span{flex:1;word-break:keep-all}#fresh .btn{flex:none;padding-inline:14px}@media(max-width:480px){#fresh{flex-wrap:wrap;width:calc(100vw - 24px);padding:14px}#fresh span{flex:1 0 100%}#fresh .btn{flex:1}}\n#rolls{margin-bottom:4px}')
i=s.rindex('})();');s=s[:i]+J('fresh.js')+J('totop.js')+s[i:]
s=tone.formal(s);assert not tone.left(s),tone.left(s)
[shutil.copy(here/f,out/f) for f in('bufficon.webp','bonus.webp','icon.png','og.jpg')]
h=hashlib.sha256(s.encode())
for f in sorted(p for p in out.rglob('*') if p.is_file()):h.update(f.relative_to(out).as_posix().encode()+f.read_bytes())
ver=h.hexdigest()[:12];r('@@VER@@',ver);(out/'version.json').write_text(json.dumps({'v':ver})+'\n','utf-8')
(out/'index.html').write_text(s,'utf-8');print(len(s),ver)
