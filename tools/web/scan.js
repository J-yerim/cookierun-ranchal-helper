/* which of a cookie's two pets is on the card: compared only for the cookie asked about, and remembered */
function petLater(T,px,py,pw,ph,tp){const o={};return n=>o[n]||(o[n]=petScore(T,px,py,pw,ph,tp.filter(t=>t.key.split('|')[0]===n)))}
async function scanCards(T,sig){
  const W=T.cv.width,H=T.cv.height;if(W<300||H<120)return null;
  const R=await refs(),L=await locate(T,R,sig);if(L.d>34)return null;
  const BR=await buffRefs().catch(()=>null),bp=await bonusPic().catch(()=>null),all=await looks(),tp=await petTpl(),HX=slots(L),out=[];
  for(let bi=0;bi<3;bi++){sig?.step?.(bi+1);await rest(sig);
    const hx=HX[bi],tr=hx.map(h=>tTop(R,tFeat(T.cv,h.x-h.s/2,h.y-h.s/2,h.s))),cw=hx[1].s/0.2,cx=hx[1].x,hy=hx[1].y;
    const px=cx-cw/2,py=Math.max(0,hy-1.05*cw),phh=Math.max(10,hy-0.2*cw-py);
    /* pets and art are ranked apart: a pet without a skin is the surest sign, and either may wear one */
    const frame=frameOf(T,hx),rk=await rankLooks(T,px,py,cw,phh,all,frame,sig),ps=rk.filter(o=>o.pet),cs=rk.filter(o=>!o.pet),mix=[];
    for(let k=0;k<60;k++)mix.push(ps[k],...(k%2?[cs[k>>1]]:[]));
    const cookieC=[...new Set([...[lead(ps),lead(cs)].sort((a,b)=>b.m-a.m).map(o=>o.name),...mix.filter(Boolean).map(b=>b.cookie)].filter(Boolean))].slice(0,24);
    const box=buffBox(T,L,bi),ic=BR?box.icons.map(v=>buffName(v,BR)):[];
    out.push({tr,cookieC,frame,rk,petD:petLater(T,px,py,cw,phh,tp),bonus:bp?bonusAt(T,L,bi,bp)>.6:false,grade:box.grade,buffs:ic.map(x=>x.name),bl:ic.map(x=>x.l)})}
  return {d:L.d,cards:out};
}
