/* cookies in the order they look like the card. Three passes, each with fewer pictures: all of them on a small card, the better ones on a middle one, the best on a large one */
async function rankLooks(T,px,py,pw,ph,L,rar,sig){
  await Promise.all([...'cpqs'].map(k=>sheetImg(k).catch(()=>0)));const pics={};for(const G of [24,32,48,96]){const H=Math.round(G*ph/pw);pics[G]={W:G,H,A:pix(T.cv,px,py,pw,ph,G,H)}}
  const FS={p:[.19,.22,.25,.285,.33],c:[.46,.58,.72]},best=(l,n,pet)=>l.filter(o=>o.e.pet===pet).sort((a,b)=>b.b[0]-a.b[0]).slice(0,n),l=[];
  /* the best place for every size is kept: on the small card the right one is often only second */
  for(const e of L){if(rar&&e.rar!==rar)continue;if(due())await nap(sig);const G=e.pet?32:24,{W,H,A}=pics[G],xe=(e.pet?.6:1)*W,ye=(e.pet?.8:1)*H,st=e.pet?1:2,at=[];
    for(const f of FS[e.pet?'p':'c']){const s=lookTpl(e,G,f);const [c,x,y]=spot(A,W,H,s,0,Math.floor(xe-s.w),0,Math.floor(ye-s.h),st);at.push(c>-1?[c,(x+s.w/2)/G,(y+s.h/2)/G,f]:[-1,0,0,f])}
    at.sort((a,b)=>b[0]-a[0]);l.push({e,b:at[0],a:at[0][0],at})}
  const mid=[...best(l,120,true),...best(l,60,false)];
  {const {W,H,A}=pics[48];for(const o of mid){if(due())await nap(sig);const r=o.e.pet?2:3;let b=[-1,0,0,0];
    for(const [,cx,cy,f] of o.at.slice(0,3)){const s=lookTpl(o.e,48,f),x0=Math.round(cx*48-s.w/2),y0=Math.round(cy*48-s.h/2);const [c,x,y]=spot(A,W,H,s,x0-r,x0+r,y0-r,y0+r,1);if(c>b[0])b=[c,x,y,f]}
    o.b=b}}
  const top=[...best(mid,36,true),...best(mid,24,false)];
  {const {W,H,A}=pics[96];for(const o of top){if(due())await nap(sig);let best=-1;for(const m of [.86,.93,1,1.07,1.15]){const s=lookTpl(o.e,96,+(o.b[3]*m).toFixed(3));const X=o.b[1]*2,Y=o.b[2]*2,c0=spot(A,W,H,s,X-4,X+5,Y-4,Y+5,2);
      if(c0[0]>best-.08)best=Math.max(best,spot(A,W,H,s,c0[1]-1,c0[1]+1,c0[2]-1,c0[2]+1,1)[0])}
    o.d=best}}
  const seen=new Set(top);for(const o of l)if(!seen.has(o)){o.d=Math.min(o.a,o.b[0])-1;top.push(o)}
  return top.map(o=>({cookie:o.e.cookie,pet:o.e.pet,skin:o.e.label||'',pn:o.e.pn||'',d:o.d})).sort((a,b)=>b.d-a.d)}
/* dataLoaded: the lists and the season guide are both in */
let dataN=0,dataOk;const dataLoaded=new Promise(r=>dataOk=r),dataIn=()=>{if(++dataN===2)dataOk()};
/* get the pictures ready once the visitor goes to choose a capture (warm), not on every visit: that made the page heavy for people who only look around */
let readyP=null;
const getReady=()=>readyP||(readyP=(async()=>{await dataLoaded;await refs();await nap();await petTpl();await nap();await buffRefs();await bonusPic();const L=await looks();
  for(const e of L)for(const f of e.pet?[.19,.22,.25,.285,.33]:[.46,.58,.72]){if(due())await nap();lookTpl(e,e.pet?32:24,f)}})().catch(()=>{readyP=null}));
