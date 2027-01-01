/* the box under a card: its fill is one of four fixed colours, and the pictures in it are cut out by that colour */
const BOXC=[['커먼',[66,33,0]],['레어',[20,51,98]],['에픽',[56,22,108]]];
function buffBox(T,L,ci){const g=L.g,cx=L.x+(ci-1)*PITCH*g,cy=L.y+2.92*g,w=176,h=52,u=g/40,sx=cx-w/2*u,sy=cy-h/2*u;if(sy+h*u>T.cv.height+2)return {grade:'',icons:[]};
  const d=pix(T.cv,sx,sy,w*u,h*u,w,h),px=(x,y)=>{const i=(y*w+x)*4;return [d[i],d[i+1],d[i+2]]},med=l=>l.sort((a,b)=>a-b)[l.length>>1];
  const side=[14,18,22,26,149,153,157,161],row=y=>[0,1,2].map(k=>med(side.map(x=>px(x,y)[k]))),near=(a,b,t)=>Math.max(...a.map((v,k)=>Math.abs(v-b[k])))<t;
  const rows=Array.from({length:h},(_,y)=>row(y)),in_=[10,16,22,28,34,40];
  let grade='없음';const hit=(c,t)=>in_.reduce((n,y)=>n+side.filter(x=>near(px(x,y),c,t)).length,0)/(in_.length*side.length);
  for(const [n,c] of BOXC)if(hit(c,16)>.7)grade=n;
  const a=rows[12],z=rows[40];if(grade==='없음'&&a[0]>115&&a[2]>185&&a[1]<125&&z[0]<75&&z[1]>150&&z[2]>185)grade='레전더리';
  if(grade==='없음')return {grade,icons:[]};
  /* flood the fill colour in from the edge of the box: what stays is a picture, dark parts inside it included */
  const M=new Uint8Array(w*h).fill(1),q=[],go=(x,y)=>{if(x<26||x>=w-26||y<5||y>=h-4||!M[y*w+x]||!near(px(x,y),rows[y],42))return;M[y*w+x]=0;q.push([x,y])};
  for(let y=5;y<h-4;y++){go(26,y);go(w-27,y)}for(let x=26;x<w-26;x++){go(x,5);go(x,h-5)}
  while(q.length){const [x,y]=q.pop();go(x+1,y);go(x-1,y);go(x,y+1);go(x,y-1)}
  /* specks, such as the tip of the card above or a line of the frame, are not pictures */
  {const id=new Int32Array(w*h),parts=[];for(let i=0;i<w*h;i++){const x0=i%w,y0=(i/w)|0;if(!M[i]||id[i]||x0<26||x0>=w-26||y0<5||y0>=h-4)continue;const p=[i];id[i]=1;for(let k=0;k<p.length;k++)for(const j of [p[k]-1,p[k]+1,p[k]-w,p[k]+w]){const x=j%w,y=(j/w)|0;if(M[j]&&!id[j]&&x>=26&&x<w-26&&y>=5&&y<h-4){id[j]=1;p.push(j)}}parts.push(p)}
    const top=Math.max(0,...parts.map(p=>p.length));for(const p of parts)if(p.length<top*.08)for(const i of p)M[i]=0}
  const on=(x,y)=>x>=26&&x<w-26&&y>=5&&y<h-4&&M[y*w+x],sp=[];let s=-1,gap=0;
  for(let x=26;x<=w-26;x++){let n=0;for(let y=5;y<h-4;y++)n+=on(x,y)?1:0;if(n>1){if(s<0)s=x;gap=0}else if(s>=0&&(++gap>4||x===w-26)){sp.push([s,x-gap]);s=-1;gap=0}}
  const full=cvOf(w,h),fg=full.getContext('2d'),im=fg.createImageData(w,h);for(let i=0;i<w*h;i++){for(let k=0;k<3;k++)im.data[i*4+k]=d[i*4+k];im.data[i*4+3]=on(i%w,(i/w)|0)?255:0}fg.putImageData(im,0,0);
  const icons=[];for(const [x0,x1] of sp){if(x1-x0<16)continue;let y0=h,y1=0;for(let y=5;y<h-4;y++){let n=0;for(let x=x0;x<=x1;x++)n+=on(x,y)?1:0;if(n>1){if(y<y0)y0=y;y1=y}}
    if(y1-y0<16)continue;const W=x1-x0+1,H=y1-y0+1,k=64/Math.max(W,H),v=cvOf(64,64),e=v.getContext('2d');e.imageSmoothingQuality='high';e.drawImage(full,x0,y0,W,H,(64-W*k)/2,(64-H*k)/2,W*k,H*k);icons.push(v)}
  return {grade,icons}}
/* bufficon.webp: one 64px picture per buff, in this order. ok: the buff itself is a good one whatever its grade */
const BUFFS=[['광속질주 중 모든 젤리 점수',1],['거대화 중 모든 젤리 점수'],['거대화 중 장애물 파괴 점수'],['장애물 파괴 점수'],['장애물 통과 점수'],['모든 곰젤리 점수'],['노란곰젤리 점수'],['분홍곰젤리 점수'],['얼음곰젤리 점수'],['일반 젤리 점수'],['모든 코인 점수'],['10초마다 점수'],['보호막'],['구멍 구출'],['점프 추가'],['아이템 지속시간 (추정)'],['왕곰젤리 점수'],['디버프: 충돌 피해 증가'],['생명물약'],['코인'],['장애물 파괴 시 보너스타임'],['광속질주',1]].map(([n,ok],i)=>({n,ok:!!ok,i}));
const BN=Object.fromEntries(BUFFS.map(b=>[b.n,b])),SKULL='디버프: 충돌 피해 증가',ODD='모르는 버프';
let buffP=null;
const buffRefs=()=>buffP||(buffP=new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src='bufficon.webp?v=1'}).then(im=>BUFFS.map(b=>pix(im,b.i*64,0,64,64,20,20))).catch(e=>{buffP=null;throw e}));
function buffName(v,refs){const a=pix(v,0,0,64,64,20,20),dist=(b,end)=>{let s=0,n=0;for(let p=0;p<end;p+=4){const A=a[p+3]>127,B=b[p+3]>127;if(!A&&!B)continue;n++;s+=A&&B?(Math.abs(a[p]-b[p])+Math.abs(a[p+1]-b[p+1])+Math.abs(a[p+2]-b[p+2]))/3:110}return n?s/n:0};
  const l=refs.map((b,i)=>({n:BUFFS[i].n,i,d:dist(b,1600)})).sort((x,y)=>x.d-y.d);
  /* the yellow bear and the king bear differ by the crown alone: look at the top of the picture only */
  const G=['노란곰젤리 점수','왕곰젤리 점수'];if(G.includes(l[0].n)&&G.includes(l[1].n)&&dist(refs[l[1].i],480)<dist(refs[l[0].i],480))l.unshift(l.splice(1,1)[0]);
  return {name:l[0].d<58?l[0].n:ODD,l:l.slice(0,3)}}
/* the yellow face with a BONUS ribbon, top right of a card's picture: this season's cookie. Not the green BONUS row under the treasures, which every card has */
let bonusP=null;
const bonusPic=()=>bonusP||(bonusP=new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok({im:i,x:0,y:0,w:i.naturalWidth,h:i.naturalHeight,pet:true,t:{}});i.onerror=no;i.src='bonus.webp?v=1'}).catch(e=>{bonusP=null;throw e}));
function bonusAt(T,L,ci,e){const g=L.g,W=46,H=42,u=1.266*g/30,A=pix(T.cv,L.x+(ci-1)*PITCH*g+1.52*g-W/2*u,L.y-3.27*g-H/2*u,W*u,H*u,W,H);let b=-1;
  for(const w of [27,28.5,30,31.5,33]){const s=lookTpl(e,46,w/46);for(let y=0;y+s.h<=H;y++)for(let x=0;x+s.w<=W;x++){const c=lookAt(A,W,H,s,x,y);if(c>b)b=c}}return b}
