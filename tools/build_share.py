"""원본 index.html + DB 내보내기(notes.jsonl, meta.jsonl) -> 읽기 전용 배포용 site/index.html, site/guide.json"""
import json,re
rd=lambda f:{(o:=json.loads(l))['id']:o['data'] for l in open(f,encoding='utf-8') if l.strip().startswith('{')}
N,M,S=rd('notes.jsonl'),rd('meta.jsonl'),rd('seasons.jsonl')
notes={}
# 운영자에게 묻는 메모 칸은 방문자용에서 뺀다
clean=lambda t:re.sub(r'\n*\[아직 모르는 것[^\]]*\][\s\S]*?(?=\n\[|$)','',t or '').strip()
seasons={i:{'name':v.get('name',''),'start':v.get('start',''),'text':clean(v.get('text'))} for i,v in S.items()}
cur=M['season']['current']; assert cur in seasons
for i,n in N.items():
    v={k:n[k] for k in('ability','tip','change','changeDate','changeNote') if n.get(k) and (k!='tip' or i.startswith('t_'))}  # 팁은 보물만
    if v: notes[i]=v
picks={k:M['picks'][k] for k in('source','tiers')}
json.dump({'notes':notes,'picks':picks,'currentSeason':cur,'seasons':seasons,'common':M['season'].get('common',''),'treasureGuide':M['treasureGuide']['text']},open('site/guide.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
s=open('src.html',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,z,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
r('<title>쿠키런 랜챌 도우미</title>','<title>랜챌 도우미</title>')
r('도감, 버프/너프 메모를 모아 둔다.','도감, 버프/너프, 시즌 정보를 모아 둔 읽기 전용 배포판이다.')
r('<span>도감 메모와 시즌 메모를 함께 보고 1순위에 왕관을 씌워요. 이유도 알려줘요.</span>','<span>도감과 시즌 정보를 함께 보고 1순위에 왕관을 씌워요. 이유도 알려줘요.</span>')
r('<p class="status" id="askStatus"></p>','<p class="hint" style="margin:12px 0 0">캡처를 올리면 각자의 Claude 계정으로 바로 물어봐요. 로그인한 뒤 AI 사용을 허용해 주세요. 도감과 추천 쿠키는 그냥 볼 수 있어요.</p>\n        <p class="status" id="askStatus"></p>')
r('능력을 볼 수 있어요. 보물에 팁을 적어 두면 답이 더 정확해져요.','능력을 볼 수 있어요. 자주 쓰는 보물에는 팁도 적어 뒀어요.')
r('최근 순서로 보여줘요. 도감의 "버프·너프 기록 적기"에 적으면 그 내용이 먼저 보여요.','최근 순서로 보여줘요.')
cut('<div class="band" style="--h:201;--sa:53%"><div><h2>시즌 정보','</p></div>','<div class="band" style="--h:201;--sa:53%"><div><h2>시즌 정보</h2><p>시즌마다 이벤트와 가산을 모아 뒀어요. 추천할 때는 현재 시즌과 공통 정보만 쓰고, 지난 시즌은 기록이에요.')
cut('      <div class="seg sfold" id="sList"','    </div></div>\n  </section>\n</main>','''      <div class="seg sfold" id="sList" role="group" aria-label="시즌"></div>
      <div class="answer" id="season"><span class="hint">불러오는 중…</span></div>
      </div><div>
      <h3>모든 시즌 공통 정보</h3>
      <div class="answer" id="common"></div>
''')
r('.season textarea{min-height:360px}\n.season #common{min-height:220px}','.season .answer{font-size:16px;overflow-wrap:anywhere}')
r('.skill .src{','#dNote{border-top:2px dotted var(--soft2)}\n.skill .src{')  # 배포용에는 hue.json도 함께 올린다
cut('    <label class="l" for="fAbility"','    <div class="row acts">','    <div class="skill" id="dNote" hidden></div>\n')
r('      <button class="btn" id="dSave">저장</button>\n      <button class="btn alt" id="dDraft">AI로 초안 채우기</button>\n      <button class="btn alt" id="dPick">','      <button class="btn" id="dPick">')
r("curSeason='',selSeason='',db=null,","curSeason='',selSeason='',")
r('A note the user wrote wins','A note in guide.json wins')
cut("  $('fAbility').placeholder","$('dlg').showModal();",'''  const sec=(t,x)=>x?`<div><h3>${esc(t)}</h3><p style="white-space:pre-wrap">${esc(x)}</p></div>`:'';
  const ab=AB[cur.id]||{},nt=sec('팁',tipOf(cur))+(n.change&&![ab.u,ab.x].includes(n.changeDate)?sec('최근 '+n.change,n.changeDate||'날짜 모름'):'');
  $('dNote').innerHTML=nt;$('dNote').hidden=!nt;
  ''')
cut("$('fChg').onchange","$('dPick').onclick",'')
cut("/* season */","/* load */",'''/* season */
function renderSeasons(){
  renderEvents();
  const l=Object.entries(seasons).sort((a,b)=>(b[0]===curSeason)-(a[0]===curSeason)||String(b[1].start||'').localeCompare(String(a[1].start||'')));
  $('sList').innerHTML=l.map(([id,v])=>`<button type="button" data-id="${esc(id)}" aria-pressed="${id===selSeason}">${esc(v.name||'이름 없음')}${id===curSeason?'<span class="cur">현재</span>':''}</button>`).join('');
  const t=seasons[selSeason]?.text;$('season').innerHTML=t?md(t):'<span class="hint">아직 적힌 시즌 정보가 없어요.</span>';
}
$('sList').onclick=e=>{const b=e.target.closest('button');if(b){selSeason=b.dataset.id;renderSeasons()}};

''')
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
    $('season').textContent='시즌 정보를 불러오지 못했어요.';$('picks').innerHTML='<p class="hint">추천 목록을 불러오지 못했어요.</p>';
  }
''')
r("claude.use('sample').then","(window.claude?.use?claude.use('sample'):Promise.resolve(null)).then")
assert not re.search(r"\bdb\.(doc|coll)|[(!]db\b|dSave|dDraft|fAbility|fChg|fTip|saveSeason|saveCommon|setCur|\bsName|seasonStatus",s),re.findall(r".{30}\bdb\b.{30}",s)
open('site/index.html','w',encoding='utf-8').write(s)
print(len(notes),len(s))
