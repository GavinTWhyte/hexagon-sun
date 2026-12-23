/* ---------- the artist layer: every pack in window.PACKS joins the same flows ---------- */
const ARN=['boards-of-canada','everything',...Object.keys(PB)],pkI=[],byT={};
for(const i of Object.values(IT))if(i.kind==='other')byT[tn(i.t.replace(/^#3 \(Rhubarb\)/,'Rhubarb'))+'|'+i.by]=i;
for(const p of PACKS){const add=(o,x)=>{const old=byT[tn(o.t)+'|'+p.name];let i;if(old&&!old.pk){i=Object.assign(old,x,{len:o.len,yt:o.yt,rel:o.rel,y:o.y})}else{const k='p:'+o.yt+(o.s?'@'+o.s:'');i=IT[k]={k,t:o.t,by:p.name,rel:o.rel,y:o.y,len:o.len,yt:o.yt,s:o.s||0,e:o.e||0,kind:'other',bpm:0,v:null,...x}}i.pk=p.slug;i.tk=tn(o.t)+'|'+p.slug;pkI.push(i)};
 for(const r of p.records)for(const [t,len,yt,v] of r.i)add({t,len,yt,rel:r.t,y:r.y},{v:vec(v),rid:p.slug+r.t,pl:r.l});
 for(const [t,len,yt,n,src,up,s,e,v] of p.rare){const have=pkI.find(i=>i.yt===yt&&i.pk===p.slug&&!s);if(have){Object.assign(have,{rare:1,n,src,up});continue}add({t,len,yt,rel:src,y:0,s,e},{rid:p.slug+'~'+src.split(',')[0],rare:1,n,src,up,v:vec(v)})}
 Object.defineProperty(LANES,p.slug,{value:[p.name,i=>i.pk===p.slug&&can(i)]})}
Object.defineProperty(LANES,'mix',{value:['Everything',i=>(i.kind==='boc'||!!i.pk)&&can(i)]});
for(const p of PACKS){const l=pkI.filter(i=>i.pk===p.slug&&i.rare).sort((a,b)=>a.n-b.n);l.forEach((i,q)=>i.pr=(q+1)/l.length)}
for(const i of tapeL)i.pr=tapeS(i);
const byY=(y,s)=>pkI.find(i=>i.yt===y&&i.pk===s);
const fits=(v,m)=>!v||(m==='sunlit'?v[3]>=5&&v[2]<=5:m==='night'?v[1]>=6:m==='drift'?v[1]<=2:m==='uneasy'?v[2]>=5:1);
function rares(n,mini,has=new Set(),m=''){const pool=(AR==='all'?[...pkI.filter(i=>i.rare),...tapeL]:pkI.filter(i=>i.rare&&i.pk===AR)).filter(i=>can(i)&&fits(i.v,m)&&!has.has(tk(i))&&R.t[i.k]!==1&&i.len<1500&&(!mini||i.len<200)),o=[],rc={};
 for(const [,i] of pool.map(i=>[i.pr*1.2+hsh(i.k+deal)*1.5-(SEEN[tk(i)]?2.5:0)-(R.t[i.k]?1.5:0),i]).sort((a,b)=>b[0]-a[0])){const g=AR==='all'?(i.pk||'boc'):i.rid;if(has.has(tk(i))||(rc[g]||0)>=Math.max(1,Math.ceil(n*.45)))continue;has.add(tk(i));rc[g]=(rc[g]||0)+1;o.push([i]);if(o.length===n)break}return o}
function lace(l,n,mini,m){if(AR==='all'){const g={};l.forEach(x=>(g[x[0].pk||'boc']??=[]).push(x));const q=Object.values(g).sort((a,b)=>hsh(a[0][0].k+deal)-hsh(b[0][0].k+deal));l=[];while(q.some(a=>a.length))for(const a of q)if(a.length)l.push(a.shift())}l=l.slice(0,12-n);const t=rares(n,mini,new Set(l.map(x=>tk(x[0]))),m);t.forEach((x,q)=>l.splice(Math.min(l.length,2+q*4),0,x));return l}
function packBuild(m){deal=(deal*7+13)%9973;const P=PB[AR],pool=(P?pkI.filter(i=>i.pk===AR):[...pkI,...Object.values(IT).filter(i=>i.kind==='boc')]).filter(can);
 if(m==='start'){if(P)return lace(P.intro.map(y=>[byY(y,AR)]).filter(x=>x[0]),2);const L=[PATHS[0][2].map(t=>IT[t.k]),...PACKS.map(p=>p.intro.map(y=>byY(y,p.slug)))],o=[];for(let q=0;q<4;q++)for(const l of L)if(l[q])o.push([l[q]]);return lace(o.filter(x=>can(x[0])),2)}
 if(m==='tapes'){const f=P&&byY(P.feature[0],AR),l=rares(12,0,new Set(f&&f.len<1500?[tk(f)]:[]));return f&&f.len<1500&&!R.t[f.k]?[[f],...l.slice(0,11)]:l}
 if(m==='you'){sk.clear();return lace(recs(40,P?AR:'mix').filter(x=>x[1].len<1500).sort((a,b)=>(SEEN[tk(a[1])]||0)-(SEEN[tk(b[1])]||0)).slice(0,12).map(x=>[x[1],x[2]]),2)}
 const f=MD9[m][4],c=[];for(const i of pool){if(!i.v||i.len>780)continue;let s;if(m==='mini'){if(i.len>=160||i.len<25)continue;s=i.v[0]}else{s=f(i.v);if(i.len<75)s-=5}c.push([s+hsh(i.k+deal)*(m==='mini'?6:4)-(R.t[i.k]===1?4:0)-(SEEN[tk(i)]?8:0),i])}
 c.sort((a,b)=>b[0]-a[0]);const o=[],ts=new Set(),rc={};for(const [,i] of c){const g=P?i.rid:(i.pk||'boc');if(ts.has(tk(i))||(rc[g]||0)>=(P?3:4))continue;ts.add(tk(i));rc[g]=(rc[g]||0)+1;o.push([i]);if(o.length===12)break}return lace(o,2,m==='mini',m)}

/* cards */
const YW='https://music.youtube.com/watch?v=',full=(yt,t,by)=>`href="${YW+yt}" data-out target="_blank" rel="noopener" data-full="${yt}" data-ft="${esc(t)}" data-fb="${esc(by)}"`;
const longC=(x,p)=>`<a class="wide" ${full(x[2],x[0],p.name)}>${scn(nv(null,'long'+x[2]),1.8)}<span class="pp" aria-hidden="true">${I.play}</span><b>${esc(x[0])}</b><small>${esc(x[3])} Uploaded by ${esc(x[4])}.</small></a>`;
const recC=(r,p)=>`<a class="cv alb" data-out href="${YM+r.l}" target="_blank" rel="noopener">${scn(nv(spread(r.i.map(t=>vec(t[3]))),p.slug+r.t))}<b>${esc(r.t)}</b><small>${r.y}${r.as?', '+esc(r.as):''}</small></a>`;
const tapC=i=>`<div class="cv"><div class="bx" style="position:relative"><button class="cv" style="width:100%" data-sh="${esc(i.k)}" aria-label="About ${esc(i.t)}">${scn(nvi(i))}</button>${pb(i).replace(/btn ic (play|yt)/,'pp')}</div><b>${esc(i.t)}</b><small>${esc(i.src||i.rel)}</small></div>`;
const whoN=s=>s.split(' ').map(a=>PB[a]?.name||(a==='boards-of-canada'?'Boards of Canada':null)).filter(Boolean)[0]||s,inAR=x=>AR==='all'||(AR==='boc'?x[1]==='boards-of-canada':x[1]===AR);
const setC=x=>`<div class="stc"><a class="wide" ${full(x[4],x[0],whoN(x[1]))}>${scn(nv(null,'set'+x[4]),1.8)}<span class="pp" aria-hidden="true">${I.play}</span><b>${esc(whoN(x[1]))}</b><small>${esc(x[0])}. ${esc(x[2])}, ${x[3]}</small></a><p>${esc(x[8])}</p><p class="cr">Uploaded by <a href="https://www.youtube.com/watch?v=${x[4]}" data-out target="_blank" rel="noopener">${esc(x[5])}</a>${x[6]&&!/^(His own channel|NTS)/.test(x[6])?`. Found through <a href="${esc(x[7])}" data-out target="_blank" rel="noopener">${esc(x[6])}</a>`:''}</p></div>`;
document.addEventListener('click',e=>{const a=e.target.closest('[data-full]');if(a&&PG()&&!e.metaKey&&!e.ctrlKey){e.preventDefault();load([{t:a.dataset.ft,by:a.dataset.fb,yt:a.dataset.full,s:0,alt:''}],0)}});

/* switching artist */
function setAR(a){if(a!=='all'&&!PB[a])a='boc';if(a===AR)return;AR=a;lane=a==='boc'?'all':a==='all'?'mix':a;fmx=false}
const f0=foryou;foryou=starter=k=>{f0(k);const P=PB[AR],boc=AR==='boc';for(const e of document.querySelectorAll('.boc9'))e.hidden=!boc;$('lanes').hidden=!boc;
 $('ttl9').innerHTML=P?`<h1>${esc(P.name)}</h1><p>${esc(P.line)}</p>`:`<h1>Hexagon Sun</h1><p>${boc?'A Boards of Canada archive':'All artists together'}</p>`;
 for(const b of $('amL').children)b.dataset.ar===AR?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current');
 $('ar9a').hidden=$('ar9b').hidden=boc;const key=AR+PM;if($('ar9a').dataset.k!==key){$('ar9a').dataset.k=key;if(P){const f=byY(P.feature[0],AR),d0=deal;deal=DAY;const l=rares(14,0,new Set([tk(f)])).map(x=>x[0]);deal=d0;
   $('ar9a').innerHTML=`<div class="hd2"><h2>${esc(P.label)}</h2></div><div class="close2">${scn(nvi(f),1.2)}<div><p class="mute">${esc(P.feature[2])}</p><h3>${esc(P.feature[1])}</h3><p style="margin-top:14px">${esc(P.feature[3])}</p><div class="row" style="margin-top:22px">${pb(f,1)}<button data-mood="tapes" style="min-height:50px">Twelve more</button></div></div></div><div class="rail" style="margin-top:28px">${l.map(tapC).join('')}</div>`;
   $('ar9b').innerHTML=`<div class="hd2"><h2>Records</h2></div><div class="rail">${P.records.map(r=>recC(r,P)).join('')}</div><div class="hd2" style="margin-top:clamp(38px,6vw,84px)"><h2>In full</h2></div><div class="rail">${P.long.map(x=>longC(x,P)).join('')}</div>`}else{$('ar9a').innerHTML='';$('ar9b').innerHTML=''}}
 const S9=window.SETS.filter(inAR);$('sets9').parentNode.hidden=!S9.length;if($('sets9').dataset.k!==AR+PM){$('sets9').dataset.k=AR+PM;$('sets9').innerHTML=S9.slice(0,8).map(setC).join('')}};
const p0=playlists;playlists=()=>{const P=PB[AR];$('sg').hidden=!!P;$('v-playlists').querySelector('.h1').textContent=P?P.name:'Playlists';if(!P)return p0();for(const d of document.querySelectorAll('[data-sp]'))d.hidden=+d.dataset.sp!==0;$('mx').className='';$('mx').innerHTML=`<h2 style="margin-top:26px">Records</h2><div class="grid2">${P.records.map(r=>recC(r,P)).join('')}</div><h2 style="margin-top:44px">In full</h2><div class="wides">${P.long.map(x=>longC(x,P)).join('')}</div>`;$('mxi').innerHTML='Records open in YouTube Music.'};
let sf9='';function setsV(){const g=[...new Set(window.SETS.map(x=>whoN(x[1])))];$('sf9').innerHTML=['',...g].map(x=>`<button data-sf9="${esc(x)}" aria-pressed="${x===sf9}">${esc(x||'All')}</button>`).join('');$('sl9').innerHTML=window.SETS.filter(x=>!sf9||whoN(x[1])===sf9).map(setC).join('')}
$('sf9').onclick=e=>{const b=e.target.closest('[data-sf9]');if(b){sf9=b.dataset.sf9;const l=$('sf9').scrollLeft;setsV();$('sf9').scrollLeft=l}};
const r0=uiR;uiR=(h,r)=>{r0(h,r);document.body.classList.toggle('athome',cur==='home');if(cur==='sets')setsV()};
$('menu9').onclick=()=>$('am').showModal();$('am').onclick=e=>{const b=e.target.closest('[data-ar],[data-amx],[data-go]');if(e.target===$('am')||b)$('am').close();if(b?.dataset.go)location.hash=b.dataset.go;if(b?.dataset.ar){const h=b.dataset.ar==='boc'?'boards-of-canada':b.dataset.ar==='all'?'everything':b.dataset.ar;setAR(b.dataset.ar);scrollTo(0,0);if(location.hash==='#'+h)foryou();else location.hash=h}};
$('amL').innerHTML=[['boc','Boards of Canada'],...PACKS.map(p=>[p.slug,p.name]),['all','Everything']].map(x=>`<button data-ar="${x[0]}">${esc(x[1])}</button>`).join('');
window.ARTISTS=window.ARTISTS.filter(a=>!PACKS.some(p=>p.name===a[0]));
scanZ();
