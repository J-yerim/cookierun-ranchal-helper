/* 맨 위로: shows after about a screen of scrolling */
(()=>{const b=$('toTop'),see=()=>{b.hidden=scrollY<innerHeight*.8};addEventListener('scroll',see,{passive:true});addEventListener('resize',see);see();
b.onclick=()=>scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})})();
