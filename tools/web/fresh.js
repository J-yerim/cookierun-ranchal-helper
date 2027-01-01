/* tells a visitor who still has an older page open that a new one is out. version.json holds the build's mark; asked for when the page is looked at again and every five minutes while it is in view */
(()=>{const mine='@@VER@@';let last=Date.now(),no='';const bar=$('fresh');
const look=async()=>{if(document.hidden||Date.now()-last<60000)return;last=Date.now();
  try{const r=await fetch('version.json',{cache:'no-store'});if(!r.ok)return;const {v}=await r.json();if(v&&v!==no)bar.hidden=v===mine;bar.dataset.v=v||''}catch(e){}};
$('freshGo').onclick=()=>location.reload();$('freshNo').onclick=()=>{no=bar.dataset.v;bar.hidden=true};
document.addEventListener('visibilitychange',look);addEventListener('pageshow',look);setInterval(look,300000)})();
