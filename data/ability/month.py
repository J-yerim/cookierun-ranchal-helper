p='/home/user/w/live/index.html';h=open(p).read()
def R(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a);h=h.replace(a,b)
i=h.index('function dateText(');j=h.index('\n',i)
h=h[:i]+'''/* "recent" means within one month before today */
const monthAgo=()=>{const d=new Date(),m=d.getMonth();d.setMonth(m-1);if(d.getMonth()===m)d.setDate(0);return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const isRecent=d=>!!d&&d>=monthAgo();
function dateText(a,p=''){const u=a[p+'u'],x=a[p+'x'],n=a[p+'n'];return [!p&&a.r&&'출시 '+a.r+(isRecent(a.r)?' (신규)':''),u&&`${isRecent(u)?'최근 상향':'지난 상향'} ${u}${n&&!x?' ('+n+')':''}`,x&&`${isRecent(x)?'최근 조정':'지난 조정'}(좋아진 점과 나빠진 점이 함께 있음) ${x}${n?' ('+n+')':''}`].filter(Boolean).join(', ')}'''+h[j:]
R("rows=chgAll?all:all.slice(0,60);","rows=chgAll?all:all.filter(c=>isRecent(c.d));")
R("'<p class=\"hint\">아직 기록된 버프·너프가 없어요.</p>')","'<p class=\"hint\">최근 한 달 안에 바뀐 것이 없어요.</p>')")
R("<p>날짜가 최근인 순서예요.","<p>오늘부터 한 달 전까지 바뀐 것을 최근 순서로 보여줘요.")
R('최근 상향. 출시일과 상향일은 도감의 "날짜"로 판단)','최근 상향. 신규와 최근 상향은 오늘(${today()})부터 한 달 전(${monthAgo()})까지만 쳐. 도감의 "날짜"로 판단하고 "지난 상향"은 이유로 쓰지 마)')
R('도감의 "날짜"에 적힌 출시일과 최근 상향일 중 더 늦은 날짜로 비교하고, 날짜를 이유에 적어.','''최근 상향은 오늘부터 한 달 안(${monthAgo()} 이후)만 인정해. 한 달 안에 출시되거나 상향된 보물이 먼저고(더 늦은 날짜 우선), 둘 다 없으면 출시일이 더 늦은 보물이 먼저야. "지난 상향"은 비교에 쓰지 마. 날짜를 이유에 적어.''')
import re
print(re.findall(r'ability\.json\?v=\d+',h));h=h.replace('ability.json?v=8','ability.json?v=9')
open(p,'w').write(h)
h=open(p).read()
R('[도감 - 메모·팁·최근 버프/너프는 사용자가','''[최근 한 달(${monthAgo()} 이후) 버프·너프 목록]
${changeRows().filter(c=>isRecent(c.d)).map(c=>`- ${c.d} ${c.tag} ${c.k==='treasure'?'보물 ':c.k==='pet'?'펫 ':'쿠키 '}${c.nm||c.r.name}${c.k==='pet'?'('+c.r.name+' 펫)':''}${c.s?': '+c.s:''}`).join('\\n')||'(없음)'}

[도감 - 메모·팁·최근 버프/너프는 사용자가''')
R('버프·너프 목록을 물으면 도감 메모의 "최근 버프/너프" 기록만으로 답하고','버프·너프 목록을 물으면 위의 "최근 한 달 버프·너프 목록"만으로 답하고')
open(p,'w').write(h)
