/* 시즌 쿠키는 카드의 BONUS 표시로 읽으니 여기 적지 않는다. 이번 시즌의 쿠키·보물 조합 이벤트. 시즌이 바뀌면 여기를 새로 적는다: season이 현재 시즌과 다르면 시즌 가산은 쓰지 않는다 */
const EVENTS={season:'snowbell',list:[
  {t:'산이라도 날리려고?',two:['잘 익은 멜론 다이너마이트','캔디 다이너마이트'],g:'장애물 파괴 점수 +150,000'},
  {t:'제 연주를 들어주세요',c:'민트초코',any:['볼통통 곰젤리 저금통'],g:'모든 코인 +50,000'},
  {t:'어렸을 적 내 기억 속에',c:'파일럿',any:['별나라 비행기','색색 종이비행기'],g:'모든 곰젤리 +40,000 또는 부활 1회'},
  {t:'반짝반짝 빛나는',c:'크림 유니콘',any:['무지개곰젤리 롤케이크'],g:'무지개곰젤리 +330,000'},
  {t:'팝 팝 팝 터지는 게 좋아!',c:'팝콘',any:['냠냠믹스팝콘'],g:'젤리, 곰젤리, 장애물 파괴 점수 증가'},
  {t:'용사가 돌아왔다',has:'영웅의 작은 나무말',any:['명예로운 기사의 검','거룩한 태양의 검'],g:'모든 젤리 +10,000'},
  {t:'뛰어난 아이디어',any:['얼음 꽁꽁 초코케이크'],g:'무작위 에픽·레어 버프'}]};
function eventsOf(c){if(EVENTS.season!==curSeason)return [];const e=byName(c.cookie)?.name,t=c.treasures.map(n=>byName(n)?.name).filter(Boolean);
  return EVENTS.list.filter(v=>(!v.c||v.c===e)&&(!v.has||t.includes(v.has))&&(!v.any||v.any.some(n=>t.includes(n)))&&(!v.two||v.two.every(n=>t.includes(n))))}
/* the buff's effect is named in what the cookie (or the pet on the card) does. sure: pairs the site owner named */
const SYN=['거대화','곰젤리','코인','생명물약','보너스타임','보호막','점프'].map(k=>[k,new RegExp(k),new RegExp(k)]).concat([['광속질주',/광속질주/,/광속질주/],['장애물 파괴',/장애물파괴/,/장애물[^.,]*(부수|부숨|부서|파괴)|파괴 ?점수/]]),SYN_SURE={'보너스타임':['레몬','용사'],'광속질주':['레몬','용사','전기장어']};
/* the skull in a buff box is a penalty, not a buff */
const debuff=c=>/디버프|충돌 ?피해|해골/.test(String(c.buff||''))?'충돌 피해 증가':'';
function synergy(c){const e=byName(c.cookie),a=e&&AB[e.id],b=flat((c.buffs||[]).filter(n=>n!==SKULL).join(','));if(!e||!b||c.grade==='없음')return {};
  const pk=petSide(e,c.pet)||(e.petName2?'':'p'),own=(a?[a.c,a.b,pk&&a[pk]]:[]).filter(Boolean).join(' '),o={};
  for(const [k,x,re] of SYN)if(x.test(b)){if(SYN_SURE[k]?.includes(e.name))o.sure=k;else if(re.test(own))o.may=o.may||k}
  return o}
const jo=(w,a,b)=>{const c=w.charCodeAt(w.length-1)-0xAC00;return w+(c>=0&&c<11172&&c%28?a:b)};
/* everything the rules look at, for one card */
function facts(c){
  const e=byName(c.cookie),B=(c.buffs||[]).filter(Boolean),pos=B.filter(n=>n!==SKULL),db=!!debuff(c),gi=GR.indexOf(c.grade),only=db&&!pos.length;
  const T=c.treasures.map(n=>byName(n)).filter(r=>r&&r.treasure),syn=synergy(c),ev=eventsOf(c);
  const tiers=picks?tiersNow():[],ti=e&&inRC(e)?tiers.findIndex(t=>(t.cookies||[]).some(x=>x.name===e.name)):-1,pick=ti<0?null:tiers[ti].cookies.find(x=>x.name===e.name);
  const LO=legendOrder().split(', ').map(x=>x.replace(/^\d+\. |\(.*$/g,'')),leg=T.map(r=>LO.indexOf(r.name)).filter(i=>i>=0).sort((a,b)=>a-b)[0]??-1;
  const date=r=>{const a=AB[r.id]||{},n=notes[r.id];return {r:a.r||'',u:n?.change==='버프'?n.changeDate||'':a.x?'':a.u||''}},ds=T.map(r=>({n:r.name,...date(r)}));
  const rec=ds.map(x=>({n:x.n,d:[x.r,x.u].filter(isRecent).sort().pop()||'',up:x.u>x.r})).filter(x=>x.d).sort((a,b)=>b.d.localeCompare(a.d))[0],last=ds.filter(x=>x.r).sort((a,b)=>b.r.localeCompare(a.r))[0];
  const good=[];
  if(ev.length||c.bonus)good.push('시즌 가산');
  if(!only&&gi>=1)good.push(c.grade+' 버프');else if(pos.some(n=>BN[n]?.ok))good.push('광속질주 버프');
  if(e?.rarity==='레전더리')good.push('레전더리 쿠키');
  if(pick)good.push('추천 쿠키');
  return {c,e,name:e?e.name:'모르는 쿠키',pos,db,only,gi,syn,ev,ti,tier:ti<0?null:tiers[ti],pick,leg,legN:leg<0?'':LO[leg],rec,last,good,
    k:{keep:good.length?1:0,buff:only?-1:gi+1,db:db?-1:0,syn:syn.sure?1:0,grade:e&&inRC(e)?RANK[e.rarity]:-1,season:ev.length+(c.bonus?1:0),skill:(ti<0?0:tiers.length-ti)+(syn.may?.5:0),leg:leg<0?-99:-leg,rec:rec?.d||'',last:last?.r||''}};
}
/* keep: a card worth stopping the rerolls for comes before one that is not */
const ORDER=['keep','buff','db','syn','grade','season','skill','leg','rec','last'];
/* a BONUS cookie always has that said: as the reason, next to another reason, or beside why it came later */
const aheadB=(a,b)=>{const t=ahead(a,b);return a.c.bonus&&!t.includes('보너스 쿠키')?'이번 시즌 보너스 쿠키이고, '+t:t},behindB=(a,b)=>(a.c.bonus?'보너스 쿠키지만 ':'')+behind(a,b);
const diff=(a,b)=>ORDER.find(k=>a.k[k]!==b.k[k])||'';
const before=(a,b)=>{const k=diff(a,b);return !k?0:a.k[k]>b.k[k]?-1:1};
const tierN=f=>f.tier.title.replace(/^(\d순위):.*$/,'추천 $1');
/* why a is ahead of b */
function ahead(a,b){switch(diff(a,b)){
  case 'keep':return a.c.bonus?'이번 시즌 보너스 쿠키라서 추천합니다.':`이 카드에만 ${jo(a.good[0],'이','가')} 있습니다.`;
  case 'buff':return b.only&&a.gi<0?'해골 디버프가 없어서 더 낫습니다.':`${a.c.grade} 버프가 붙어 버프 등급이 더 높습니다.`;
  case 'db':return '버프 등급은 같지만 해골 디버프가 없습니다.';
  case 'syn':return `${jo(a.name,'과','와')} ${a.syn.sure} 버프가 잘 맞습니다.`;
  case 'grade':return `${a.e.rarity} 쿠키라 등급이 더 높습니다.`;
  case 'season':return a.c.bonus&&!b.c.bonus?'이번 시즌 보너스 쿠키라서 추천합니다.':'이번 시즌 조합 이벤트가 걸려 있습니다.';
  case 'skill':return a.ti>=0&&a.ti!==b.ti?`${tierN(a)} 쿠키입니다.`:`능력이 ${a.syn.may} 버프와 잘 맞을 수 있습니다.`;
  case 'leg':return b.leg<0?`레전더리 보물이 있습니다. ${a.legN}`:`레전더리 보물 순위가 더 높습니다. ${a.legN}`;
  case 'rec':return `최근 ${a.rec.up?'상향된':'나온'} 보물이 있습니다. ${a.rec.n}`;
  case 'last':return `더 최신 보물이 있습니다. ${a.last.n}`;
  default:return '기준으로는 차이가 없습니다.'}}
function behind(a,b){switch(diff(a,b)){
  case 'keep':return '시즌 가산, 좋은 버프, 좋은 쿠키가 없습니다.';
  case 'buff':return a.only?'해골 디버프만 붙어 있습니다.':a.gi<0?'카드 버프가 없습니다.':'버프 등급이 더 낮습니다.';
  case 'db':return '해골 디버프가 붙어 있습니다.';
  case 'syn':return '쿠키와 버프의 궁합이 덜합니다.';
  case 'grade':return a.e?'쿠키 등급이 더 낮습니다.':'쿠키 이름을 몰라 뒤에 뒀습니다.';
  case 'season':return '이번 시즌 가산이 더 적습니다.';
  case 'skill':return '추천 쿠키 순서에서 밀립니다.';
  case 'leg':case 'rec':case 'last':return '보물이 조금 아쉽습니다.';
  default:return '앞 카드와 거의 같습니다.'}}
function cardLines(f){const g=[],w=[],c=f.c;
  if(f.pos.length||f.gi>=0&&!f.only)g.push(`${f.gi>=0?c.grade+' 버프':'등급을 모르는 버프'}${f.pos.length?' ('+f.pos.join(', ')+')':''}`);
  if(f.syn.sure)g.push(`${jo(f.name,'과','와')} ${f.syn.sure} 버프가 잘 맞습니다`);else if(f.syn.may)g.push(`능력에 ${jo(f.syn.may,'이','가')} 나와서 버프와 잘 맞을 수 있습니다`);
  if(f.e)g.push(f.e.rarity+' 쿠키');
  if(c.bonus)g.push('이번 시즌 보너스 쿠키');
  for(const v of f.ev)g.push(`시즌 이벤트 "${v.t}": ${v.g}`);
  if(f.pick)g.push(`${tierN(f)}${f.pick.note?' ('+f.pick.note+')':''}`);
  if(f.leg>=0)g.push(`레전더리 보물 ${f.legN}`);
  if(f.rec&&f.rec.n!==f.legN)g.push(`최근 ${f.rec.up?'상향된':'나온'} 보물 ${f.rec.n} (${f.rec.d})`);
  if(f.db)w.push('해골 디버프라 장애물에 부딪히면 체력이 더 많이 줄어듭니다');
  if(f.pos.includes(ODD))w.push('처음 보는 버프 그림이 있습니다. 게임에서 눌러 확인해 주십시오');
  if(c.grade===''&&found)w.push('버프 등급을 읽지 못했습니다. "고치기"에서 골라 주십시오');
  if(!f.e)w.push('쿠키 이름을 모릅니다. "고치기"에서 적어 주십시오');
  return `**${c.label} ${f.name}**\n${g.length?'- '+g.join('\n- '):''}${w.length?(g.length?'\n':'')+w.map(x=>'- 주의: '+x).join('\n'):''}`}
/* the whole recommendation: ranks for the cards, or a reroll when no card has a season bonus, a good buff or a good cookie */
let rolls=true;
function decide(){
  const cs=resCards(),el=$('ans');if(cs.length<2||!cs.some(c=>c.cookie)){verdict=null;renderRes();el.innerHTML='<p class="hint">카드마다 쿠키 이름을 적으면 순위가 나옵니다.</p>';$('copy').hidden=true;return}
  const F=cs.map(facts),ord=F.map((f,i)=>i).sort((a,b)=>before(F[a],F[b])||a-b),rank={};
  ord.forEach((i,n)=>rank[i]={n:n+1,why:n?behindB(F[i],F[ord[n-1]]):aheadB(F[i],F[ord[1]])});
  const flatAll=!!found&&F.every(f=>!f.good.length),none=flatAll&&F.every(f=>f.e),unsure=cs.some(c=>!c.cookie||!c.sure||c.grade===''),b=ord[0],out=[];
  verdict=none&&rolls?{reroll:'세 카드 모두 시즌 가산, 좋은 버프, 좋은 쿠키가 없습니다.',rank:{}}:{rank};
  if(none&&rolls){if(unsure)out.push('잘못 읽은 카드가 있을 수 있으니, 다시 뽑기 전에 이름과 버프부터 확인해 주십시오.');
    out.push(`다시 뽑지 않는다면 ${cs[b].label} ${jo(F[b].name,'이','가')} 그나마 낫습니다. ${rank[b].why}`);
    const l=F.find(f=>f.leg>=0);if(l)out.push(`다만 ${l.c.label}에 레전더리 보물 ${jo(l.legN,'이','가')} 있습니다. 이 보물이 아까우면 그대로 골라도 됩니다.`)}
  else if(none)out.push('세 카드 모두 아쉽지만, 다시 뽑을 수 없으니 그중 나은 카드를 골랐습니다.');
  else if(flatAll&&rolls)out.push('쿠키 이름을 모르는 카드가 있어서, 다시 뽑는 게 나은지는 아직 알 수 없습니다.');
  if(F.some(f=>f.legN==='광휘의 곰젤리 인장'||f.c.treasures.includes('광휘의 곰젤리 인장')))out.push('곰젤리가 많은 맵이면 광휘의 곰젤리 인장이 1순위입니다.');
  out.push(ord.map(i=>cardLines(F[i])).join('\n\n'));
  renderRes();el.classList.remove('empty');el.innerHTML=md(out.join('\n\n'));$('copy').hidden=false;
}
const blank=()=>({screen:'',cards:[1,2,3].map(i=>({label:`${i}번 카드`,cookie:'',pet:'',treasures:['','',''],buffs:[],buff:'',grade:'없음',bonus:false,sure:true,alts:[],trAlts:[]}))});
async function recognize(sig){
  await dataLoaded;const T=await trim(imgs[0]);await loadSkins();const s=await scanCards(T,sig);if(!s)return null;
  return {screen:'',cards:s.cards.map((c,i)=>{const sl=sureLook(c),cookie=sl||c.cookieC[0]||'';
    return {label:`${i+1}번 카드`,cookie,sure:!!sl,pet:petOf({cookie,petD:c.petD,rk:c.rk},''),petD:c.petD,rk:c.rk,bonus:c.bonus,grade:c.grade,buffs:c.buffs,buff:c.buffs.join(', '),alts:c.cookieC,trAlts:c.tr.map(l=>l.map(x=>x.name)),treasures:uniqTr(c.tr,[])}})};
}
const toAnswer=()=>{const o=document.querySelector('.out'),t=o.getBoundingClientRect().top;if(t>innerHeight*.55||t<0)o.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})};
function byHand(msg){found=blank();verdict=null;renderFound();decide();$('fix').open=true;if(msg)$('askStatus').textContent=msg;toAnswer()}
async function run(){
  if(busy)return;$('askStatus').textContent='';
  if(!imgs.length){if(picked.length>1){found=null;renderFound();decide();toAnswer()}else $('askStatus').textContent='캡처를 올리거나, 도감에서 비교할 쿠키를 둘 이상 골라 주십시오.';return}
  busy=true;const sig=ctrl={abort(){this.off=true},step:n=>$('ans').textContent=`카드를 읽는 중… (${n}/3)`};$('go').disabled=true;$('copy').hidden=true;
  try{verdict=null;found=null;renderFound();renderRes(3);$('ans').classList.remove('empty');$('ans').textContent='카드를 읽는 중…';$('fix').open=false;toAnswer();await rest(sig);
    const f=await recognize(sig);await rest(sig);
    if(f){found=f;renderFound();decide();renderRes(0,true)}
    else byHand('카드 3장을 찾지 못했습니다. 주자 선택 화면 전체가 나온 캡처를 올리거나, 아래에서 직접 적어 주십시오.')}
  catch(e){renderRes();if(sig.off){$('ans').textContent=''}else{$('ans').textContent='';byHand('캡처를 읽지 못했습니다. 다시 올리거나 아래에서 직접 적어 주십시오.')}}
  busy=false;$('go').disabled=false;
  if(again){again=false;run()}
}
$('go').onclick=()=>run();
$('hand3').onclick=()=>{again=false;ctrl?.abort();byHand('')};
$('rolls').onclick=e=>{const b=e.target.closest('button');if(!b)return;rolls=b.dataset.v==='1';for(const x of $('rolls').children)x.setAttribute('aria-pressed',x===b);if(found&&!busy)decide()};
$('toEv').onclick=()=>{addEventListener('hashchange',()=>setTimeout(()=>$('evq').focus(),60),{once:true});document.querySelector('.tab[data-v=season]').click()};
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText([$('res').querySelector('.rw')?.innerText,$('ans').innerText].filter(Boolean).join('\n\n'));$('askStatus').textContent='복사했습니다.'}catch{$('askStatus').textContent='복사하지 못했습니다. 직접 선택해서 복사해 주십시오.'}};
