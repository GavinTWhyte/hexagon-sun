/* ---------- a way in: context for tracks that have not clicked ---------- */
const lean=(a,b)=>shared(a,b).filter(w=>w!=='miniature length'||a.len<100);
function way(i){const g=window.GUIDES[i.k]||['','',[]],v=i.v,o=[];
 if(i.len&&i.len<100)o.push('It is a bridge, not a song. On its own it can feel unfinished, so try it between the tracks either side.');
 if(v){if(v[1]<2&&!(i.len<100))o.push('There is no beat to hold on to. Treat it like weather or a room, and let it sit in the background once before you judge it.');
  if(v[2]>=6)o.push('The discomfort is intended. Notes are tuned slightly sour so that something familiar feels off.');
  if(v[4]>=6)o.push('The voices are instruments here. Stop chasing the words and follow their rhythm and pitch.');
  if(v[5]>=7)o.push(i.kind==='other'?'The blur is part of the style. Listen for what sits behind it.':'The blur is deliberate. The band play real instruments and synths, then wear the sound down through tape and old samplers.');
  if(v[0]<=3&&v[1]>=5)o.push('The rhythm is the main event, not the melody. Pick one drum sound and stay with it for a minute.')}
 else if(i.kind==='tape')o.push('This comes from a copy of a copy of a tape, so hiss and dull edges are part of it. Think of it as a sketchbook page.');
 if(i.len>380)o.push('It changes slowly. Give it until halfway.');
 if(!o.length&&!g[1])o.push('Follow one sound at a time: the bass first, then the drums, then the tune. The parts are simple, and the interest is in how they rub together.');
 const L=lov().filter(([l])=>l.k!==i.k&&canPlay(l)).map(([l,w])=>[w*sim(l,i),l]).sort((a,b)=>b[0]-a[0]),br=L[0]?.[1];
 return {m:g[0],h:g[1],s:g[2],o:o.slice(0,g[1]?2:3),br,sh:br?lean(i,br):[]}}
const andl=l=>l.length<2?l.join(''):l.slice(0,-1).join(', ')+' and '+l[l.length-1];
const brt=(w,i)=>w.br?(w.sh.length?`You already like ${w.br.t}. Both have ${andl(w.sh.map(x=>x==='nothing cosy'?'a cold edge':x))}.`:`The nearest thing you already like is ${w.br.t}.`):'';
function wayHTML(i){const w=way(i),no=R.no.includes(i.k),tr=i.tr,l=tr?tr.r.tracks.map(t=>IT[t.k]).filter(x=>x&&canPlay(x)):[];
 return `<section class="wy" id="wy"><div class="row" style="justify-content:space-between;flex-wrap:nowrap"><h3 style="overflow-wrap:anywhere;min-width:0">A way into ${esc(i.t)}</h3><button data-rd="${esc(i.k)}" style="flex:none">Read it to me</button></div>${w.m?`<h4>What is in it</h4><p>${esc(w.m)}</p>`:''}${w.h?`<h4>Listen for</h4><p>${esc(w.h)}</p>`:''}${w.o.length?`<h4>If it is not landing</h4>${w.o.map(x=>`<p>${esc(x)}</p>`).join('')}`:''}${w.br?`<h4>From what you like</h4><p>${esc(brt(w,i))}</p>`:''}<div class="row" style="margin-top:12px">${w.br&&canPlay(i)?`<button data-bb="${esc(w.br.k)}">Play them back to back</button>`:''}${l.length>2&&canPlay(i)?`<button data-pp="${esc(i.k)}">Play it in its place</button>`:''}</div>${R.t[i.k]===1?`<div class="row wyq"><b>How about now?</b><button data-gt="${esc(i.k)}">It clicked</button><button data-hd="${esc(i.k)}">Leave it out</button></div>`:no?`<p class="wyq">Left out of your suggestions. <button data-bk="${esc(i.k)}">Bring it back</button></p>`:''}<p class="mute sm" style="margin-top:12px">${w.s.length?'Facts from '+w.s.map(k=>link(window.GSRC[k][1],window.GSRC[k][0])).join(', ')+'. ':w.h?'':'I found nothing specific written about this one, so this is general guidance. '}The listening notes are Claude’s, written from what is known about the music. Claude cannot hear it, so trust your ears first.</p></section>`}
const wayTxt=(i,short)=>{const w=way(i),a=[i.t+', '+(i.kind==='other'?'by '+i.by:'from '+i.rel)+'.'];if(w.m)a.push(w.m);if(w.h)a.push(w.h);if(!short||!(w.m||w.h))a.push(...w.o.slice(0,short?1:3));if(!short&&w.br)a.push(brt(w,i));return a.join(' ')};
/* speaking */
const SY=window.speechSynthesis;let sayN=0,talking=false;
const hush=()=>{sayN++;talking=false;try{SY?.cancel()}catch{}rdl()};
function rdl(){for(const b of document.querySelectorAll('[data-rd]'))b.textContent=talking?'Stop reading':'Read it to me'}
const mPause=()=>{if(SOLO){try{on==='yt'?yp?.pauseVideo():sc?.pause()}catch{}}else if(playing)sp('pause_playback').catch(()=>{})};
const mPlay=()=>{if(SOLO){try{on==='yt'?yp?.playVideo():sc?.resume?.()??sc?.play?.()}catch{}}else sp('resume_playback').catch(()=>{})};
async function talk(txt){if(!SY)return false;SY.cancel();const n=++sayN;talking=true;rdl();for(const s of txt.match(/[^.!?]+[.!?]+["”]?|[^.!?]+$/g)||[]){if(n!==sayN)return false;await new Promise(y=>{const u=new SpeechSynthesisUtterance(s.trim());u.lang='en-GB';u.rate=.98;u.onend=u.onerror=y;talk.u=u;setTimeout(y,s.length*130+5000);SY.speak(u)})}if(n!==sayN)return false;talking=false;rdl();return true}
async function readWay(k){if(talking)return hush();if(!SY){const b=document.querySelector('[data-rd]');if(b)b.textContent='No voice in this browser';return}const was=SOLO?st:playing,t=token;if(was)mPause();await talk(wayTxt(IT[k]));if(was&&!talking&&t===token)mPlay()}
/* spoken introductions, web player only */
let intro=false,introT=-1;try{intro=localStorage.getItem('hexagon-sun-intro')==='1'}catch{}
async function introduce(){if(!SOLO||!intro||introT===token||!SY)return;const x=Q[qi],i=IT[x?.ik||x?.k||(x?.fid&&'f:'+x.fid)];introT=token;if(!i)return;const t=token;mPause();$('pm').textContent='Introducing it…';const ok=await talk(wayTxt(i,1));if(t===token){$('pm').textContent='';if(ok||!talking)mPlay()}}
if(SOLO){const b=$('pin'),d=()=>{b.setAttribute('aria-pressed',intro);b.textContent=intro?'Spoken intros on':'Spoken intros off'};b.hidden=!SY;d();b.onclick=()=>{intro=!intro;try{localStorage.setItem('hexagon-sun-intro',intro?'1':'0')}catch{}d();if(intro){introT=token;const was=st,t=token;if(was)mPause();talk('Spoken introductions are on, from the next track.').then(()=>{if(was&&t===token)mPlay()})}else{const was=talking;hush();if(was)mPlay()}}}
$('tk').addEventListener('close',()=>{if(talking&&!$('pm').textContent.startsWith('Intro'))hush()});
document.addEventListener('click',e=>{const q=x=>e.target.closest(x);let b;
 if(b=q('[data-rd]'))readWay(b.dataset.rd);
 else if(b=q('[data-bb]')){const k=$('tk').dataset.k;$('tk').close();play(b.dataset.bb,[b.dataset.bb,k])}
 else if(b=q('[data-pp]')){const k=b.dataset.pp,l=IT[k].tr.r.tracks.map(t=>t.k).filter(x=>IT[x]&&canPlay(IT[x])),n=l.indexOf(k),c=l.slice(Math.max(0,n-1),n+2);$('tk').close();play(c[0],c)}
 else if(b=q('[data-gt]')){rate(b.dataset.gt,2);R.no=R.no.filter(x=>x!==b.dataset.gt);rsave();sheet(b.dataset.gt);redraw()}
 else if(b=q('[data-hd]')){const k=b.dataset.hd;if(R.t[k])rate(k,R.t[k]);R.no.push(k);rsave();sheet(k);toWay();redraw()}
 else if(b=q('[data-bk]')){R.no=R.no.filter(x=>x!==b.dataset.bk);rsave();sheet(b.dataset.bk);toWay();redraw()}});
function toWay(){const d=$('tk'),w=$('wy');if(w)d.scrollTop=w.offsetTop-14}

