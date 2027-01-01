/* the nine treasure slots of a screen keep fixed distances, so all nine are fitted together: x and y of the middle one, g the step between two slots */
/* lets the page breathe between the heavy steps, and stops when the picture was taken away */
const rest=sig=>new Promise((ok,no)=>setTimeout(()=>sig?.off?no(new Error('off')):ok(),20));
/* the heavy loops ask due() and then wait on nap(), so scrolling and taps get a turn about every 12 ms. Most waits are nearly free; now and then a slower one lets the screen be drawn */
let napT=0,napS=0;const due=()=>performance.now()-napT>12,
nap=sig=>new Promise((ok,no)=>{const go=()=>{napT=performance.now();sig?.off?no(new Error('off')):ok()};if(performance.now()-napS>45)setTimeout(()=>{napS=performance.now();go()},0);else{const c=new MessageChannel();c.port1.onmessage=()=>{c.port1.close();go()};c.port2.postMessage(0)}});
const PITCH=5.2,SL=.85;
function slots(o){return [-1,0,1].map(c=>[-1,0,1].map(k=>({x:o.x+(c*PITCH+k)*o.g,y:o.y,s:SL*o.g})))}
const flatF=f=>{let a=0,b=0;for(let i=1;i<f.length;i+=3){a+=f[i];b+=f[i]*f[i]}const n=f.length/3;return b/n-(a/n)**2<250};
async function fitAll(T,R,o,rounds,sig){const W=T.cv.width,H=T.cv.height,memo=new Map();
  const at=async o=>{const k=[o.x,o.y,o.g].map(v=>v.toFixed(2)).join();if(memo.has(k))return memo.get(k);if(due())await nap(sig);let l=[];for(const c of slots(o))for(const h of c){if(h.x-h.s/2<0||h.x+h.s/2>W||h.y-h.s/2<0||h.y+h.s/2>H){l.push(120);continue}const f=tFeat(T.cv,h.x-h.s/2,h.y-h.s/2,h.s);l.push(flatF(f)?90:tBest(R,f))}
    l.sort((a,b)=>a-b);const d=l.slice(0,7).reduce((a,b)=>a+b,0)/7;memo.set(k,d);return d};
  let b={...o,d:await at(o)};for(const st of rounds){let imp=true,n=0;while(imp&&n++<12){imp=false;for(const [dx,dy,dg] of [[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]){const c={x:b.x+dx*st*b.g,y:b.y+dy*st*b.g,g:b.g*(1+dg*st*.25)};c.d=await at(c);if(c.d<b.d-.02){b=c;imp=true}}}}
  return b}
/* a capture that keeps the full width but lost or gained height (cropped, browser bars): every usual screen ratio is tried at every height */
async function bandSpots(T,R,sig){const W=T.cv.width,H=T.cv.height,l=[];
  for(const ar of [1.72,1.78,1.9,2,2.08,2.16,2.22,2.33]){const h=W/ar,g=.085*h,x=W/2+.046*h;await rest(sig);for(let y=.6*g;y<H-.5*g;y+=.3*g){if(due())await nap(sig);const o={x,y,g};let n=0,a=0,w=0;
      for(const c of slots(o))for(const k of c){const f=y-k.s/2<0||y+k.s/2>H?null:tFeat(T.cv,k.x-k.s/2,y-k.s/2,k.s),d=!f||flatF(f)?90:tBest(R,f);a+=d;if(d>w)w=d;if(++n===3&&a>210)break}
      if(n===9)l.push({...o,v:(a-w)/8})}}
  const out=[];for(const o of l.sort((a,b)=>a.v-b.v)){if(out.length>11)break;if(out.every(p=>Math.abs(p.y-o.y)>.35*o.g||Math.abs(p.g/o.g-1)>.05))out.push(o)}return out}
async function locate(T,R,sig){const W=T.cv.width,H=T.cv.height;let best=null;
  const st={x:W/2+.046*H,y:.65*H,g:.085*H};
  const go=async o=>{const f=await fitAll(T,R,o,[.25,.1,.04],sig);if(!best||f.d<best.d)best=f};
  await go(st);if(best.d>34)for(const o of await bandSpots(T,R,sig)){await go(o);if(best.d<30)break}
  return fitAll(T,R,best,[.05,.02],sig)}

