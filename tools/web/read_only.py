"""원본(original/)에서 적고 고치는 기능을 빼고 읽기 전용으로 바꾸는 부분. build_web.py가 불러 쓴다.
guide(폴더): 원본 사이트 저장소를 내보낸 notes.jsonl, meta.jsonl, seasons.jsonl로 guide.json 내용을 만든다.
html: 원본 index.html을 읽기 전용으로 바꾼 결과."""
import json,re,pathlib
def guide(d):
    rd=lambda f:{(o:=json.loads(l))['id']:o['data'] for l in open(pathlib.Path(d)/f,encoding='utf-8') if l.strip().startswith('{')}
    N,M,S=rd('notes.jsonl'),rd('meta.jsonl'),rd('seasons.jsonl')
    notes={}
    # 운영자에게 묻는 메모 칸은 방문자용에서 뺀다
    clean=lambda t:re.sub(r'\n*\[아직 모르는 것[^\]]*\][\s\S]*?(?=\n\[|$)','',t or '').strip()
    seasons={i:{'name':v.get('name',''),'start':v.get('start',''),'text':clean(v.get('text'))} for i,v in S.items()}
    # 아직 채우지 않은 시즌 틀(※ 줄이나 [제목] 줄뿐)은 뺀다
    filled=lambda t:any(l.strip() and not re.match(r'※|\[[^\]]*\]$',l.strip()) for l in t.split('\n'))
    seasons={i:v for i,v in seasons.items() if filled(v['text'])}
    cur=M['season']['current']; assert cur in seasons
    for i,n in N.items():
        v={k:n[k] for k in('ability','tip','change','changeDate','changeNote') if n.get(k) and (k!='tip' or i.startswith('t_'))}  # 팁은 보물만
        if v: notes[i]=v
    picks={k:M['picks'][k] for k in('source','tiers')}
    return {'notes':notes,'picks':picks,'currentSeason':cur,'seasons':seasons,'common':M['season'].get('common',''),'treasureGuide':M['treasureGuide']['text']}

s=(pathlib.Path(__file__).resolve().parents[2]/'original'/'index.html').read_text('utf-8')
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,z,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
r('<title>쿠키런 랜챌 도우미</title>','<title>랜챌 도우미</title>')
r('도감, 버프/너프 메모를 모아 둔다.','도감, 버프/너프, 시즌 정보를 모아 둔 읽기 전용 배포판이다.')
r('<p class="status" id="askStatus"></p>','<p class="hint" style="margin:12px 0 0">캡처를 올리면 각자의 Claude 계정으로 바로 물어봐요. 로그인한 뒤 AI 사용을 허용해 주세요. 도감과 추천 쿠키는 그냥 볼 수 있어요.</p>\n        <p class="status" id="askStatus"></p>')
r('능력을 볼 수 있어요. 보물에 팁을 적어 두면 답이 더 정확해져요.','능력을 볼 수 있어요. 자주 쓰는 보물에는 팁도 적어 뒀어요.')
r('새것부터 보여 드려요. 도감의 "버프·너프 기록 적기"에 적으면 그 내용이 먼저 보여요.','새것부터 보여 드려요.')
cut('    <details class="sraw" id="sEdit">','</details>','    <details class="sraw"><summary>줄이지 않은 원문 보기</summary><div class="season"><div class="answer" id="sText"></div><div class="answer" id="common"></div></div>')
r('.season textarea{min-height:360px}\n.season #common{min-height:220px}','.season .answer{font-size:16px;overflow-wrap:anywhere}')
r('.skill .src{','#dNote{border-top:2px dotted var(--soft2)}\n.skill .src{')  # 웹 버전에는 hue.json도 함께 올린다
cut('    <label class="l" for="fAbility"','    <div class="row acts">','    <div class="skill" id="dNote" hidden></div>\n')
r('      <button class="btn" id="dSave">저장</button>\n      <button class="btn alt" id="dDraft">AI로 초안 채우기</button>\n      <button class="btn alt" id="dPick">','      <button class="btn" id="dPick">')
r("curSeason='',selSeason='',db=null,","curSeason='',selSeason='',")
r('A note the user wrote wins','A note in guide.json wins')
cut("  $('fAbility').placeholder","$('dlg').showModal();",'''  const sec=(t,x)=>x?`<div><h3>${esc(t)}</h3><p style="white-space:pre-wrap">${esc(x)}</p></div>`:'';
  const ab=AB[cur.id]||{},nt=sec('팁',tipOf(cur))+(n.change&&![ab.u,ab.x].includes(n.changeDate)?sec('최근 '+n.change,n.changeDate||'날짜 모름'):'');
  $('dNote').innerHTML=nt;$('dNote').hidden=!nt;
  ''')
cut("$('fChg').onchange","$('dPick').onclick",'')
cut("const NEW='__new__';","function renderSeasons","")
cut("  $('sList').innerHTML=seasonOrder()","\n}",'''  const l=Object.entries(seasons).sort((a,b)=>(b[0]===curSeason)-(a[0]===curSeason)||String(b[1].start||'').localeCompare(String(a[1].start||'')));
  $('sList').innerHTML=l.map(([id,v])=>`<button type="button" data-id="${esc(id)}" aria-pressed="${id===selSeason}">${esc(v.name||'이름 없음')}${id===curSeason?'<span class="cur">현재</span>':''}</button>`).join('');
  const t=seasons[selSeason]?.text;$('sText').innerHTML=t?md(t):'';renderSeasonView();''')
cut("function pickSeason(id)","$('sList').onclick",'')
cut("$('sList').onclick","async function writeMeta","$('sList').onclick=e=>{const b=e.target.closest('button');if(b){sTab='';selSeason=b.dataset.id;renderSeasons()}};\n")
cut("async function writeMeta","\n/* ",'')
# 인식 학습 자료 저장(labels)은 원본 전용. 방문자 캡처는 저장하지 않는다
i,j=s.index('/* labels: a card picture'),s.index('/* /labels */\n'); s=s[:i]+s[j+len('/* /labels */\n'):]
for a in(',...keepCrop(c.crop)',',...keepCrop(crops[i])'): r(a,'')
r('stampFound(await recognize())','await recognize()')
assert s.count(';labelSoon()')==2; s=s.replace(';labelSoon()','')
r('[모든 시즌 공통 메모 - 사용자가 적음,','[모든 시즌 공통 메모 - 운영자가 정리함,')
r('(이름 없음)\'} - 사용자가 적음, 우선 반영.','(이름 없음)\'} - 운영자가 정리함, 우선 반영.')
r('최근 버프/너프는 사용자가 적은 것으로 가장 우선','최근 버프/너프는 운영자가 적은 것으로 가장 우선')
r("e.name==='AbortError'||e.code==='aborted'","e.name==='AbortError'||e.code==='cancelled'")
r("'AI 사용이 허용되지 않았어요.'","'AI 사용이 허용되지 않았어요. 페이지를 새로 열고 허용해 주세요.':e.code==='session_expired'?'Claude에 다시 로그인해 주세요.'")
s=s.replace('이 화면에서는 AI 질문을 쓸 수 없어요.','AI 질문을 쓰려면 Claude에 로그인해 주세요.')
r('AI 연결을 불러오는 중이거나 이 화면에서는 쓸 수 없어요.','AI를 연결하는 중이에요. 계속 안 되면 Claude에 로그인한 뒤 다시 열어 주세요.')
cut("  const t=setTimeout(()=>{if(!db)","})();\n}\n</script>",'''  try{
    const g=await (await fetch('guide.json')).json();
    notes=g.notes||{};picks=g.picks||null;seasons=g.seasons||{};curSeason=selSeason=g.currentSeason||'';season=seasons[curSeason]?.text||'';common=g.common||'';tGuide=g.treasureGuide||'';
    $('common').innerHTML=md(common);renderSeasons();
    renderDex();renderChanges();renderPicks();
  }catch{
    $('sBody').innerHTML='<p class="hint">시즌 정보를 불러오지 못했어요.</p>';$('picks').innerHTML='<p class="hint">추천 목록을 불러오지 못했어요.</p>';
  }
''')
r("claude.use('sample').then","(window.claude?.use?claude.use('sample'):Promise.resolve(null)).then")
assert not re.search(r"\bdb\.(doc|coll)|[(!]db\b|dSave|dDraft|fAbility|fChg|fTip|saveSeason|saveCommon|setCur|labels/|keepCrop|stampFound|labelSoon|\bsName|seasonStatus",s),re.findall(r".{30}\bdb\b.{30}",s)
html=s
