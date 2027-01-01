/* cookies in the order they look like the card. Three passes, each with fewer pictures: all of them on a small card, the better ones on a middle one, the best on a large one */
function rankLooks(T,px,py,pw,ph,L,rar){
  const pics={};for(const G of [24,32,48,96]){const H=Math.round(G*ph/pw);pics[G]={W:G,H,A:pix(T.cv,px,py,pw,ph,G,H)}}
  const FS={p:[.19,.22,.25,.285,.33],c:[.46,.58,.72]},best=(l,n,pet)=>l.filter(o=>o.e.pet===pet).sort((a,b)=>b.b[0]-a.b[0]).slice(0,n),l=[];
  /* the best place for every size is kept: on the small card the right one is often only second */
  for(const e of L){if(rar&&e.rar!==rar)continue;const G=e.pet?32:24,{W,H,A}=pics[G],xe=(e.pet?.6:1)*W,ye=(e.pet?.8:1)*H,st=e.pet?1:2,at=[];
    for(const f of FS[e.pet?'p':'c']){const s=lookTpl(e,G,f);let b=[-1,0,0,f];for(let y=0;y+s.h<=ye;y+=st)for(let x=0;x+s.w<=xe;x+=st){const c=lookAt(A,W,H,s,x,y);if(c>b[0])b=[c,(x+s.w/2)/G,(y+s.h/2)/G,f]}at.push(b)}
    at.sort((a,b)=>b[0]-a[0]);l.push({e,b:at[0],a:at[0][0],at})}
  const mid=[...best(l,120,true),...best(l,60,false)];
  {const {W,H,A}=pics[48];for(const o of mid){const r=o.e.pet?2:3;let b=[-1,0,0,0];
    for(const [,cx,cy,f] of o.at.slice(0,3)){const s=lookTpl(o.e,48,f),x0=Math.round(cx*48-s.w/2),y0=Math.round(cy*48-s.h/2);
      for(let y=y0-r;y<=y0+r;y++)for(let x=x0-r;x<=x0+r;x++){const c=lookAt(A,W,H,s,x,y);if(c>b[0])b=[c,x,y,f]}}
    o.b=b}}
  const top=[...best(mid,36,true),...best(mid,24,false)];
  {const {W,H,A}=pics[96];for(const o of top){let best=-1;for(const m of [.86,.93,1,1.07,1.15]){const s=lookTpl(o.e,96,+(o.b[3]*m).toFixed(3));let c0=[-1,0,0];
      for(let y=o.b[2]*2-4;y<=o.b[2]*2+5;y+=2)for(let x=o.b[1]*2-4;x<=o.b[1]*2+5;x+=2){const c=lookAt(A,W,H,s,x,y);if(c>c0[0])c0=[c,x,y]}
      if(c0[0]>best-.08)for(let dy=-1;dy<2;dy++)for(let dx=-1;dx<2;dx++){const c=lookAt(A,W,H,s,c0[1]+dx,c0[2]+dy);if(c>best)best=c}}
    o.d=best}}
  const seen=new Set(top);for(const o of l)if(!seen.has(o)){o.d=Math.min(o.a,o.b[0])-1;top.push(o)}
  return top.map(o=>({cookie:o.e.cookie,pet:o.e.pet,skin:o.e.label||'',pn:o.e.pn||'',d:o.d})).sort((a,b)=>b.d-a.d)}
/* dataLoaded: the lists and the season guide are both in */
let dataN=0,dataOk;const dataLoaded=new Promise(r=>dataOk=r),dataIn=()=>{if(++dataN===2)dataOk()};
/* get the pictures ready while the visitor is still choosing a capture, a few at a time so the page stays smooth */
let readyP=null;
const getReady=()=>readyP||(readyP=(async()=>{const nap=()=>new Promise(r=>setTimeout(r,0));await dataLoaded;await refs();await nap();await petTpl();await nap();await buffRefs();await bonusPic();const L=await looks();let t=performance.now();
  for(const e of L){for(const f of e.pet?[.19,.22,.25,.285,.33]:[.46,.58,.72])lookTpl(e,e.pet?32:24,f);if(performance.now()-t>12){await nap();t=performance.now()}}})().catch(()=>{readyP=null}));
dataLoaded.then(()=>setTimeout(()=>{if(!navigator.connection?.saveData&&document.querySelector('.tab[aria-selected=true]')?.dataset.v==='ask')warm()},1200));
