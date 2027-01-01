/* the two heaviest sums run as WebAssembly (fast.wat): several times quicker, most of all where the browser's own script speed-up is switched off. Without it the plain versions below give the same answer.
   memory: 0 result, 64 one small picture, 1 MB the piece looked for, 2 MB all treasure pictures */
let WA=null,waA=null,waR=null;
try{WA=new WebAssembly.Instance(new WebAssembly.Module(Uint8Array.from(atob('@@WASM@@'),c=>c.charCodeAt(0)))).exports}catch(e){}
/* best place of piece s on picture A (W by H) with its corner in x0..x1, y0..y1, st apart: [score, x, y], score -1 when nowhere */
function spot(A,W,H,s,x0,x1,y0,y1,st){const n=s.v.length/3;if(s.v.length<30)return [-1,0,0];
  if(!WA||A.length>1048000||n>20000){let b=[-1,0,0];for(let y=y0;y<=y1;y+=st)for(let x=x0;x<=x1;x+=st){const c=lookAt(A,W,H,s,x,y);if(c>b[0])b=[c,x,y]}return b}
  const B=WA.mem.buffer,at=1<<20,v=at+80000,off=v+240016;if(waA!==A){new Uint8Array(B).set(A,64);waA=A}
  new Int16Array(B,at,n*2).set(s.at);new Float32Array(B,v,n*3).set(s.v);
  WA.scan(64,W,H,at,v,n,off,s.w,s.h,x0,x1,y0,y1,st,s.q,...s.mc);const c=new Float64Array(B,0,1)[0],p=new Int32Array(B,8,2);return c>-1?[c,p[0],p[1]]:[-1,0,0]}
/* how far feature f is from the nearest treasure */
function tBest(R,f){const n=f.length,at=2<<20;if(WA&&R.T.length&&at+R.T.length*n*4<WA.mem.buffer.byteLength){if(waR!==R){R.T.forEach((t,i)=>new Float32Array(WA.mem.buffer,at+i*n*4,n).set(t.f));waR=R}
    new Float32Array(WA.mem.buffer,1<<20,n).set(f);return WA.near(1<<20,at,R.T.length,n*4)/n}
  let b=1e9;for(const t of R.T){let d=0;for(let k=0;k<n;k++)d+=Math.abs(f[k]-t.f[k]);if(d<b)b=d}return b/n}
