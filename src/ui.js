let uiH=h=>h,uiR=()=>{},keep9=()=>{};{let hzH=()=>innerWidth>innerHeight?.4:innerHeight<700?.6:innerHeight<760?.58:innerHeight<840?.545:.52,tlGo=()=>{},openRec=()=>{},sun9X=0,sun9C=0;
/* ---------- scenes: one shader paints the moving backdrop and every cover ---------- */
const GL=window.SCENE,hsh=k=>{let q=2166136261;for(const c of String(k))q=Math.imul(q^c.charCodeAt(),16777619);q=Math.imul(q^q>>>15,2246822507);q=Math.imul(q^q>>>13,3266489909);return ((q^q>>>16)>>>0)/4294967296},clampv=x=>Math.max(0,Math.min(1,x));
const sunAt=s=>[(s*7.31%1-.5)*.42,.30+.16*(s*3.7%1)];
function rigGL(cv){const g=cv.getContext('webgl',{antialias:false,alpha:false,preserveDrawingBuffer:true,powerPreference:'low-power'});if(!g)return null;const sh=(t,x)=>{const o=g.createShader(t);g.shaderSource(o,x);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(o));return o};
 const p=g.createProgram();g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'));g.attachShader(p,sh(g.FRAGMENT_SHADER,GL));g.linkProgram(p);g.useProgram(p);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'a');g.vertexAttribPointer(g.getAttribLocation(p,'a'),2,g.FLOAT,false,0,0);
 const u={};for(const n of ['r','so','t','s','hz','v'])u[n]=g.getUniformLocation(p,n);
 return (w,h,o,t,hz)=>{if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}g.viewport(0,0,w,h);g.uniform2f(u.r,w,h);g.uniform2f(u.so,o[7],o[8]);g.uniform1f(u.t,t);g.uniform1f(u.s,o[6]);g.uniform1f(u.hz,hz);g.uniform1fv(u.v,o.slice(0,6));g.drawArrays(g.TRIANGLES,0,3)}}
const VX=[5,3,4,5,2,8],nv=(v,k)=>{const s=hsh(k);return [...(v||[0,1,2,3,4].map(d=>Math.floor(hsh(k+d)*(d===4?6:10))).concat(6+Math.floor(s*4))).slice(0,6).map(x=>clampv(x/9)),s,...sunAt(s)]};
let still=null,stcv=null;try{stcv=document.createElement('canvas');still=rigGL(stcv)}catch{}
const nvi=i=>nv(i.v,i.k);let AR='boc';const PB=Object.fromEntries((window.PACKS||[]).map(p=>[p.slug,p]));
const lab=i=>i.pk?(AR===i.pk?i.rel:i.by+', '+i.rel):sub(i);
const mn=m=>m==='tapes'?(AR==='boc'?'Tapes':PB[AR]?PB[AR].label:'Unreleased'):MD9[m][0];
const shots=new Map(),flat=o=>{const d=o[2],w=o[3];return `linear-gradient(${mix('#2f7d86','#1b1830',d)},${mix('#ffc27a','#c8502f',d*(1-w*.4))} 62%,#173b40 62%)`};
const jobs=[];let jobT=0;
function work(){jobT=0;const t0=performance.now();while(jobs.length&&performance.now()-t0<14){const e=jobs.shift();if(!e.isConnected)continue;const [a,r]=e.dataset.z.split('|'),o=a.split(',').map(Number);if(!still){e.style.backgroundImage=flat(o);continue}
  let u=shots.get(e.dataset.z);if(!u){const w=+r>1.3?640:420,h=Math.round(w/+r);still(w,h,o,hsh(a)*40,.16+.3*hsh(a+'h'));u=stcv.toDataURL('image/jpeg',.86);shots.set(e.dataset.z,u)}e.style.backgroundImage=`url(${u})`}if(jobs.length)jobT=requestAnimationFrame(work)}
const seenZ=new IntersectionObserver(l=>{for(const x of l)if(x.isIntersecting){seenZ.unobserve(x.target);jobs.push(x.target)}if(jobs.length&&!jobT)jobT=requestAnimationFrame(work)},{rootMargin:'300px 500px'});
const scanZ=()=>{for(const e of document.querySelectorAll('[data-z]:not([data-zs])')){e.dataset.zs='';seenZ.observe(e)}};
new MutationObserver(scanZ).observe(document.body,{childList:true,subtree:true});
const scn=(o,r=1,c='')=>`<span class="scn ${c}" aria-hidden="true" data-z="${o.map(x=>+x.toFixed(3)).join(',')}|${r}"></span>`;
const spread=l=>{l=l.filter(Boolean);if(!l.length)return null;return AV.map((m,d)=>Math.max(0,Math.min(9,m+(l.reduce((s,v)=>s+v[d],0)/l.length-m)*2.1)))};
const RV=r=>nv(r.cat==='lost'?[3,1,6,1,0,9]:spread(r.tracks.map(t=>IT[t.k]?.v))||({mixtape:[6,3,3,6,3,9],broadcast:[5,6,5,4,8,6],remix:[6,8,4,5,3,4]})[r.cat],r.id);
art=r=>scn(RV(r));
por=(i,w=600,h=600)=>scn(nvi(i),+(w/h).toFixed(2),'por');

/* the live backdrop */
const sky=document.createElement('canvas');sky.id='sky';sky.setAttribute('aria-hidden','true');document.body.prepend(sky);
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let draw=null;try{draw=rigGL(sky)}catch{}
let now9=null,to9=null,hz9=.5,run9=0,last9=0,clk=3,sc9=1,slow9=0;
function sceneTo(o,snap){to9=o;if(!now9||snap||calm)now9=o.slice();if(!draw){sky.style.background=cur==='home'?flat(o).replaceAll('62%',(1-hzH())*100+'%'):flat(o);if(cur==='home')sunBtn([o[0],o[1],o[2],o[3],o[4],o[5],o[6],0,.3],innerWidth,innerHeight,.42);return}if(!run9)run9=requestAnimationFrame(tick9)}
const on9=()=>document.body.classList.contains('live')&&!document.hidden&&!(cur==='home'&&scrollY>innerHeight*1.05);
function tick9(t){run9=0;if(!on9()||!to9)return;const dt=t-last9;if(dt>31){last9=t;const f=Math.min(dt,120)/1000;clk+=f;const k=1-Math.exp(-f*3.2);now9=now9.map((x,i)=>x+(to9[i]-x)*k);
  const W=innerWidth,H=innerHeight,q=Math.min(1,Math.sqrt(8e5/(W*H)))*sc9,wd=W>H,o9=now9.slice();hz8=cur==='home'?hzH():wd?.36:.5;if(cur==='home'){sun9C+=(sun9X-sun9C)*(calm?1:k*1.6>1?1:k*1.6);o9[0]=Math.min(o9[0],.45);o9[2]=Math.min(o9[2],.4);o9[7]=sun9C;o9[4]=0;o9[8]=wd?.24:.36;sunBtn(o9,W,H,hz8)}else if(wd)o9[7]=.42+o9[7]*.5;else o9[8]=.3+o9[8]*.12;draw(Math.round(W*q),Math.round(H*q),o9,clk,hz8);
  if(dt<400){slow9=slow9*.9+(dt>70?1:0)*.1;if(slow9>.6&&sc9>.45){sc9*=.8;slow9=0}}}
 if(!calm)run9=requestAnimationFrame(tick9)}
const wake=()=>{if(draw&&to9&&!run9&&on9())run9=requestAnimationFrame(tick9)};document.addEventListener('visibilitychange',wake);addEventListener('scroll',wake,{passive:true});addEventListener('resize',wake);

/* ---------- moods and sets ---------- */
const g0=k=>window.GUIDES[k],can=i=>SOLO?!!qo(i).yt:!!(i.sp||i.yt);
/* name, line, look, matching long playlist, score */
const MD9={
 start:['Introduction','',[8,4,2,8,3,5],0],
 you:['Yours','',[8,5,3,7,4,6],0],
 sunlit:['Sunlit','Warm and tuneful',[8,3,0,9,2,4],4,(v)=>v[3]*1.2+v[0]*.7-v[2]*1.3],
 night:['Night','Heavy drums, dark roads',[5,9,7,2,2,4],3,(v)=>v[1]*1.3+v[2]*.75-v[3]*.3],
 drift:['Drift','No drums at all',[4,0,2,6,1,9],5,(v)=>v[5]+(9-v[1])*1.5-v[2]*.5-(v[1]>2?9:0)],
 uneasy:['Uneasy','Something is wrong here',[3,3,9,1,6,7],3,(v)=>v[2]*1.7+v[4]*.35-v[3]*.6],
 mini:['Miniatures','Under two minutes each',[9,1,3,5,2,8],6],
 tapes:['Tapes','A12 and what surrounds it',[6,2,5,4,2,9],1]};
/* each artist keeps to its own part of the palette */
const BAND={'aphex-twin':.55,'susumu-yokota':.8};const lookA=(o,m)=>{if(AR==='boc')return o;const s=(BAND[AR]??hsh(AR+m)*.8)+hsh(m+AR)*.17;return [...o.slice(0,6),s,...sunAt(s)]};
const look=m=>lookA(nv(MD9[m][2],({start:'s1',you:'y8',sunlit:'l3',night:'n5',drift:'d2',uneasy:'u9',mini:'m6',tapes:'t4'})[m]),m);
let deal=Date.now()%9973;
const A12='r35tt-1996::12';IT[A12].t='Audiotrack 12 (A12)';IT['r35tt-1996::6'].t='Untitled, A6 (5D)';
const TAPES=['r35tt-1996','afot-1996','otv2-1996','boc-maxima-1996'],TNOTE={'r35tt-1996':'From an unlabelled tape that leaked in 2004. Nobody knows what most of it is called.','afot-1996':'From A Few Old Tunes, a 1996 cassette made for friends and never sold.','otv2-1996':'From Old Tunes Vol. 2, a 1996 cassette that was never sold.','boc-maxima-1996':'From Boc Maxima, a private 1996 release that was never sold.'};
const tapeL=Object.values(IT).filter(i=>TAPES.includes(i.rid)&&i.yt),tmax={};for(const i of tapeL)tmax[i.rid]=Math.max(tmax[i.rid]||1,window.TAPE[i.k]?.[1]||0);
const tapeS=i=>(window.TAPE[i.k]?.[1]||0)/tmax[i.rid];
let SEEN={};try{SEEN=JSON.parse(localStorage.getItem('hexagon-sun-seen')||'{}')}catch{}
const saw=k=>{if(SEEN[k])return;SEEN[k]=1;const l=Object.keys(SEEN);if(l.length>220)for(const x of l.slice(0,80))delete SEEN[x];try{localStorage.setItem('hexagon-sun-seen',JSON.stringify(SEEN))}catch{}};
/* tape tracks have no mood data, so they are chosen by plays, length and what you have not met yet */
function tapesFor(n,mini,has=new Set()){const o=[],rc={},c=tapeL.filter(i=>can(i)&&!has.has(tk(i))&&R.t[i.k]!==1&&i.len>=(mini?25:125)&&(!mini||i.len<120)).map(i=>[tapeS(i)*1.3+hsh(i.k+deal)*1.5-(SEEN[tk(i)]?2:0)-(R.t[i.k]?1.5:0)+(i.k===A12&&!SEEN[tk(IT[A12])]?9:0),i]).sort((a,b)=>b[0]-a[0]);
 for(const [,i] of c){if(has.has(tk(i))||(rc[i.rid]||0)>=Math.ceil(n/2))continue;has.add(tk(i));rc[i.rid]=(rc[i.rid]||0)+1;o.push([i]);if(o.length===n)break}return o}
function weave(l,n,mini){l=l.slice(0,12-n);const t=tapesFor(n,mini,new Set(l.map(x=>tk(x[0]))));t.forEach((x,q)=>l.splice(Math.min(l.length,2+q*4),0,x));return l}
function build(m){if(AR!=='boc')return packBuild(m);const n=12;deal=(deal*7+13)%9973;if(m==='start')return weave(PATHS[0][2].map(t=>[IT[t.k]]).filter(x=>x[0]&&can(x[0])),3);
 if(m==='tapes'){const a=IT[A12],l=tapesFor(n,0,new Set([tk(a)]));return R.t[A12]===1||!can(a)?l:[[a],...l.slice(0,11)]}
 if(m==='you'){sk.clear();return weave(recs(40,'boc').filter(x=>can(x[1])).sort((a,b)=>(SEEN[tk(a[1])]||0)-(SEEN[tk(b[1])]||0)).slice(0,n).map(x=>[x[1],x[2]]),4)}
 const f=MD9[m][4],c=[];for(const i of Object.values(IT)){if(i.kind!=='boc'||!can(i)||i.k==='geogaddi-2002::23')continue;let s;if(m==='mini'){if(!i.len||i.len>=120||i.len<25)continue;s=(i.v?i.v[0]:3)}else{if(!i.v)continue;s=f(i.v);if(i.len&&i.len<75)s-=5}
  s+=(g0(i.k)?1.2:0)+hsh(i.k+deal)*(m==='mini'?7:4)-(R.t[i.k]===1?4:0)-(SEEN[tk(i)]?8:0);c.push([s,i])}
 c.sort((a,b)=>b[0]-a[0]);const o=[],ts=new Set(),rc={};for(const [,i] of c){if(ts.has(tk(i))||(rc[i.rid]||0)>=3)continue;ts.add(tk(i));rc[i.rid]=(rc[i.rid]||0)+1;o.push([i]);if(o.length===n)break}return weave(o,3,m==='mini')}
let ST9=null;const inSet=()=>cur==='set'&&ST9;
const PG=()=>SOLO&&PM==='page';
const X9='<svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg>';
function openSet(m){ST9={m,ar:AR,l:build(m),i:0};}
const setQ=()=>ST9.l.map(x=>qo(x[0]));
const mine=()=>PG()&&!$('pl').hidden&&ST9.q&&Q===ST9.q;
function nonstop(m){if(AR!=='boc'){const i=ST9.l[ST9.i]?.[0];return i?.pl?`<a data-out href="${YM+i.pl}" target="_blank" rel="noopener">Play all of ${esc(i.rel)}</a>`:''}const x=window.MIXES[MD9[m][3]];return PG()?`<button data-mq="${MD9[m][3]}">Play ${esc(x.n)} instead</button>`:`<a data-out href="${mxl(x)}" target="_blank" rel="noopener">Nonstop: ${esc(x.n)}, ${x.t.length} tracks</a>`}
function drawSet(){const S9=ST9,box=$('v-set');if(!S9)return;const N=S9.l.length;if(S9.i>=N)return drawEnd();const [i,l]=S9.l[S9.i],g=g0(i.k),p=mine()&&qi===S9.i;saw(tk(i));sceneTo(nvi(i));
 box.innerHTML=`<div class="set"><div><div class="tick" role="img" aria-label="Track ${S9.i+1} of ${N}">${S9.l.map((_,n)=>`<i${n<=S9.i?' class="d"':''}></i>`).join('')}</div><div class="sthd"><b>${mn(S9.m)}</b><button data-sx aria-label="Close">${X9}</button></div></div>
 <div class="stb2" aria-live="polite"><p class="re">${esc(lab(i))}${i.y?', '+i.y:''}</p><h1 class="${i.t.length>22?'lg':''}">${esc(i.t)}</h1><p>${esc(l?whyH(i,l):i.v?tell(i):(TNOTE[i.rid]||(i.src?`${esc(i.src)}. Uploaded by ${esc(i.up)}.`:'')||'A stray that never made an album.'))}</p>${g?`<p class="ls">${esc(g[1]||g[0])}</p>`:''}
 <div class="ctl2"><a class="btn pl2" data-it="${esc(i.k)}" data-sp9 href="${href(i)}" target="_blank" rel="noopener">${p&&st?I.pause:I.play}<span>${p&&st?'Pause':'Play'}</span></a><button class="nx2" data-nx9>${S9.i===N-1?'Finish':'Next'}</button></div>
 <div class="rc" role="group" aria-label="What did you think?">${[[1,'Not yet'],[2,'Like it'],[3,'Love it']].map(([n,t])=>`<button data-r9="${n}" aria-pressed="${R.t[i.k]===n||n===3&&R.t[i.k]===4}">${t}</button>`).join('')}</div>
 <div class="stm">${nonstop(S9.m)}<button data-sh="${esc(i.k)}">About</button></div></div></div>`}
function drawEnd(){const S9=ST9,lk=S9.l.map(x=>x[0]).filter(i=>R.t[i.k]>1),r=Object.keys(R.t).length;sceneTo(look(S9.m));
 $('v-set').innerHTML=`<div class="set fin"><div class="sthd"><b>${mn(S9.m)}</b><button data-sx aria-label="Close">${X9}</button></div><div class="stb2"><h1>${lk.length?`You kept ${lk.length} of ${S9.l.length}`:'That was the set'}</h1><p>${lk.length?`${lk.length>1?'They are':'It is'} in your ranking now, and your next set starts from there.`:'Mark a track you love in the next one, and I can start choosing for you.'}</p>${lk.length?`<ul>${lk.slice(0,6).map(i=>`<li><b>${esc(i.t)}</b><span>${esc(sub(i))}</span></li>`).join('')}</ul>`:''}
 <div class="ctl2"><button class="pl2" data-md="${r?'you':S9.m}">${r?'Play my next twelve':'Twelve more'}</button><button class="nx2" data-sx>Back</button></div><div class="stm">${nonstop(S9.m)}${r?'<a href="#ranking">Your ranking</a>':''}</div></div></div>`}
function stepSet(d){const S9=ST9,m=mine();S9.i=Math.max(0,Math.min(S9.l.length,S9.i+d));if(m){if(S9.i<S9.l.length)return go(S9.i);$('pc').click()}drawSet()}
{const g1=go,p1=setP;go=i=>{if(ST9&&ST9.q===Q&&Q.length&&i>=Q.length){ST9.i=ST9.l.length;$('pc').click();if(inSet())drawSet();return Promise.resolve()}const r=g1(i);if(ST9&&ST9.q===Q){ST9.i=qi;if(inSet())drawSet()}return r};
 setP=v=>{p1(v);const b=document.querySelector('[data-sp9]');if(b&&ST9){const p=mine()&&qi===ST9.i&&v;b.innerHTML=(p?I.pause:I.play)+`<span>${p?'Pause':'Play'}</span>`}}}
function goMood(m){openSet(m);const h='set-'+m+(AR==='boc'?'':'~'+AR);if(location.hash==='#'+h)drawSet();else location.hash=h}
$('v-set').addEventListener('click',e=>{const q=x=>e.target.closest(x);let b;if(q('[data-sx]')){if(mine())$('pc').click();location.hash=AR==='boc'?'home':AR==='all'?'everything':AR}else if(q('[data-nx9]'))stepSet(1);
 else if(b=q('[data-r9]')){const i=ST9.l[ST9.i][0],n=+b.dataset.r9;rate(i.k,n);for(const x of $('v-set').querySelectorAll('[data-r9]'))x.setAttribute('aria-pressed',R.t[i.k]===+x.dataset.r9);const g=$('v-set').querySelector('.ls');if(n===1&&R.t[i.k]===1&&g)g.style.display='block'}
 else if(b=q('[data-sp9]')){if(!PG())return;e.preventDefault();e.stopPropagation();if(mine()&&qi===ST9.i)$('pp').click();else{load(setQ(),ST9.i);ST9.q=Q;drawSet()}}
 else if(b=q('[data-md]'))goMood(b.dataset.md)});
{let x0=null,y0;const s=$('v-set');s.addEventListener('touchstart',e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});s.addEventListener('touchend',e=>{if(x0===null||!ST9)return;const dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.5&&(dx<0?ST9.i<ST9.l.length:ST9.i>0))stepSet(dx<0?1:-1)},{passive:true})}
addEventListener('keydown',e=>{if(!inSet()||document.querySelector('dialog[open]')||e.metaKey||e.ctrlKey||e.altKey)return;if(e.key==='ArrowRight'&&ST9.i<ST9.l.length)stepSet(1);else if(e.key==='ArrowLeft'&&ST9.i>0)stepSet(-1);else if(e.key==='Escape')$('v-set').querySelector('[data-sx]').click()});

/* ---------- playlists ---------- */
const MXV=[[8,5,2,8,3,5],[7,5,7,3,2,9],[6,2,4,5,2,9],[5,9,8,1,3,4],[9,3,0,9,2,3],[4,2,2,6,0,9],[9,0,4,5,2,7],[3,1,5,2,5,9],[5,7,5,4,5,8],[7,3,2,6,1,6],[2,4,8,1,6,7]],MXS=['a4','a12x','w5','p5','q2','d8','b1','sc7','k3','c9','aa3'],mxAll=()=>window.MIXES.map((x,i)=>i).sort((a,b)=>(a===10?1.5:a)-(b===10?1.5:b)).map(i=>mxc(window.MIXES[i],i)).join('');
const mxo=i=>nv(MXV[i],MXS[i]);
function mixQ(n,at=0){load(window.MIXES[n].t.map(t=>{const i=IT[t[4]]||(t[4]==='f:Kgf0ktARe-w'?IT['r35tt-1996::12']:null)||Object.values(IT).find(x=>x.kind==='other'&&tn(x.t)===tn(t[0])&&x.by.includes(t[1]));return {t:t[0],by:t[1],yt:t[2],s:0,alt:t[3],ik:i?.k,k:i?.tr?.k,sp:i?.sp?'spotify:track:'+i.sp:null}}),at);if(PG())Q.l=window.MIXES[n].l;keep9()}
const mxp=(i,c='pp',w='')=>{const x=window.MIXES[i],l=w?'':` aria-label="Play ${esc(x.n)}"`;return PG()?`<button class="${c}" data-mq="${i}"${l}>${I.play}${w}</button>`:`<a class="${c}" data-out href="${mxl(x)}" target="_blank" rel="noopener"${l}>${I.play}${w}</a>`};
const ymB=(u,w,c='btn')=>SOLO&&PM==='app'?'':`<a class="${c}" data-ym data-out href="${u}" target="_blank" rel="noopener">${w}</a>`;
const mxc=(x,i)=>`<div class="cvw"><div class="cv"><div class="bx"><button class="cv" style="width:100%" data-mo="${i}" aria-label="Tracks in ${esc(x.n)}">${scn(mxo(i))}</button>${mxp(i)}</div><b>${esc(x.n)}</b><small>${x.t.length} tracks. ${esc(x.d)}</small></div>${ymB(mxl(x),x.l?'Open in YouTube Music':'Open in YouTube','ymc')}</div>`;
const rrc=(x,i)=>`<a class="wide" ${rva(i)}>${scn(nv([5+i%4,(i*3)%7,3+(i*5)%6,(i*7+4)%9,i%5,8],'rare'+x[4]),1.8)}<span class="pp" aria-hidden="true">${I.play}</span><b>${esc(x[0])}</b><small>${esc(x[2])}. ${esc(x[3])} Uploaded by ${esc(x[1])}.</small></a>`;
playlists=()=>{for(const b of $('sg').children)b.setAttribute('aria-pressed',+b.dataset.seg===sgn);for(const d of document.querySelectorAll('[data-sp]'))d.hidden=+d.dataset.sp!==sgn;
 $('mxi').innerHTML=SOLO?(PG()?'Play here stops when a phone locks. With YouTube Premium, open a playlist in YouTube Music and it keeps going. <button class="tx" data-pm="app">Always use the app</button>':'Opens in the YouTube Music app, which keeps going with the screen off. You need to be signed in to it. <button class="tx" data-pm="page">Play in this page instead</button>'):'Opens in YouTube Music.';
 $('mx').className='grid2';$('mx').innerHTML=mxAll();$('rr').className='wides';$('rr').innerHTML=window.RARE.map(rrc).join('');
 $('rrp').className='wides';$('rrp').innerHTML=[...window.RAREP.map(x=>[x[0],x[2]+' By '+x[1]+'.',x[3]]),...window.READY].map((x,i)=>`<a class="wide" data-out href="${YM+x[2]}" target="_blank" rel="noopener">${scn(nv([4+i%5,(i*5)%9,(i*4)%8,(i*3+2)%9,i%4,5+i%4],'fan'+x[2]),1.8)}<b>${esc(x[0])}</b><small>${esc(x[1])}</small></a>`).join('')};
function openMix(n){const x=window.MIXES[n],d=$('pd');d.innerHTML=`${scn(mxo(n),2.6)}<div class="in"><div class="row" style="justify-content:space-between;flex-wrap:nowrap;align-items:start"><h2 id="pdt">${esc(x.n)}</h2><button class="ic" data-pdx aria-label="Close">${I.x}</button></div><p class="mute">${x.t.length} tracks. ${esc(x.d)}${x.l||PG()?'':' Opens in YouTube.'}</p>${x.inf?`<p class="mute" style="margin-top:8px">${esc(x.inf[0])} <a href="#${x.inf[1]}" data-pdx>${esc(x.inf[2])}</a></p>`:''}<div class="row" style="margin-top:16px">${mxp(n,'btn go fd','Play here')}${ymB(mxl(x),x.l?'YouTube Music':'YouTube')}</div>${PG()?'<p class="mute sm" style="margin-top:10px">Playing here stops when a phone locks. The app keeps going, with Premium.</p>':''}<ol>${x.t.map((t,k)=>`<li>${PG()?`<button data-mq="${n}" data-n="${k}">${esc(t[0])}</button>`:`<a data-out href="https://music.youtube.com/watch?v=${t[2]}" target="_blank" rel="noopener">${esc(t[0])}</a>`}${t[1]==='Boards of Canada'?'':` <span class="mute">${esc(t[1])}</span>`}${t[5]?`<small class="mute" style="display:block">${t[6]?esc(t[6])+" ":""}Uploaded by ${esc(t[5])}</small>`:''}</li>`).join('')}</ol></div>`;d.showModal();d.scrollTop=0}
$('pd').onclick=e=>{if(e.target===$('pd')||e.target.closest('[data-pdx]'))$('pd').close()};
document.addEventListener('click',e=>{let b;if(b=e.target.closest('[data-mq]')){if($('pd').open)$('pd').close();if(inSet())location.hash='playlists';mixQ(+b.dataset.mq,+(b.dataset.n||0))}else if(b=e.target.closest('[data-mo]'))openMix(+b.dataset.mo);else if((b=e.target.closest('[data-mood]')))goMood(b.dataset.mood)});

/* ---------- landing ---------- */
const DAY=Math.floor(Date.now()/864e5);
const daily=()=>{const l=Object.keys(window.GUIDES).filter(k=>IT[k]&&can(IT[k])&&g0(k)[0].length>50&&g0(k)[1].length>50);return IT[l[DAY*7%l.length]]};
let fmx=false;$('fymore').onclick=()=>{fmx=true;foryou(1)};
foryou=starter=()=>{const n=Object.keys(R.t).length,ms=[n?'you':'start','tapes','sunlit','night','drift','uneasy','mini'];
 if($('moods9').dataset.m!==ms[0]+AR){$('moods9').dataset.m=ms[0]+AR;$('moods9').innerHTML=ms.map(m=>`<button data-pick="${m}">${scn(look(m),1)}<b>${mn(m)}</b><small>${m==='start'?'Where to begin':m==='you'?'From your ranking':m==='tapes'&&AR!=='boc'?'':MD9[m][1]}</small></button>`).join('')}
 tlGo();
 {const i=daily(),g=g0(i.k);if($('day9').dataset.k!==i.k+PM){$('day9').dataset.k=i.k+PM;$('day9').innerHTML=`${scn(nvi(i),1.2)}<div><p class="mute">${esc(i.rel)}, ${i.y}</p><h3>${esc(i.t)}</h3><h4>What’s in it</h4><p>${esc(g[0])}</p><h4>Listen for</h4><p>${esc(g[1])}</p><div class="row" style="margin-top:22px">${pb(i,1)}<button data-sh="${esc(i.k)}" style="min-height:50px">More about it</button></div></div>`}}
 if($('tap9').dataset.k!==PM){$('tap9').dataset.k=PM;const i=IT[A12];$('a129').innerHTML=`${scn(nv([7,5,7,3,2,9],'a12x'),1.2)}<div><p class="mute">Random 35 Tracks Tape, leaked in 2004</p><h3>Audiotrack 12</h3><p style="margin-top:14px">Three minutes from an unlabelled cassette. Never released. Uploaded by Hazel The Hare.</p><div class="row" style="margin-top:22px">${pb(i,1)}<button data-mood="tapes" style="min-height:50px">More tapes</button></div></div>`;
  const d0=deal;deal=DAY;const l=tapesFor(14,0,new Set([tk(i)])).map(x=>x[0]);deal=d0;$('tap9').innerHTML=l.map(i=>`<div class="cv"><div class="bx" style="position:relative"><button class="cv" style="width:100%" data-sh="${esc(i.k)}" aria-label="About ${esc(i.t)}">${scn(nv(null,i.k))}</button>${pb(i).replace('btn ic play','pp').replace('btn ic yt','pp')}</div><b>${esc(i.t)}</b><small>${esc(i.rel)}, ${mm(i.len)}</small></div>`).join('')}
 $('pls9').innerHTML=mxAll();
 $('upn').hidden=!n;if(n){$('lanes').innerHTML=Object.entries(LANES).map(([k,v])=>`<button data-ln="${k}" aria-pressed="${k===lane}">${v[0]}</button>`).join('');$('dfar').value=R.far;$('dobs').value=R.obs;FL=recs(12);F1=null;$('fyl').innerHTML=FL.slice(0,fmx?12:5).map(x=>rowI(x[1],(x[1].pk&&AR==='all'?x[1].by+'. ':'')+whyH(x[1],x[2]).replace(/^Picked because you/,'You'))).join('')||'<li style="display:block">You have ranked everything in this group. Pick another below.</li>';$('fymore').hidden=fmx||FL.length<6;$('fysp').hidden=SOLO;$('fyall').hidden=lane==='tape'&&!SOLO}};
$('moods9').onclick=e=>{const b=e.target.closest('[data-pick]');if(!b)return;begin9(b.dataset.pick)};
const begin9=m=>{goMood(m);if(PG())setTimeout(()=>{if(inSet()){load(setQ(),ST9.i);ST9.q=Q;drawSet()}},60)};
/* the sun is the button: keep it over the painted one */
function sunBtn(o,W,H,hz){const m=Math.min(W,H*.86),R=Math.max(62,(.115+.075*o[0])*(.95+.33*Math.sin(o[6]*23))*m),b=$('sun9').style;b.width=R*2.31+'px';b.height=R*2+'px';b.left=W/2+o[7]*Math.min(1,W/H+.35)*m+'px';b.top=H-hz*H-o[8]*m+'px';$('sun9').classList.toggle('dk',o[2]>.735)}
const one=s=>{const m=String(s).match(/^.{40,}?[.!?](?=\s|$)/);return m?m[0]:s};
$('alb9').innerHTML=REL.filter(r=>r.cat==='album').sort((a,b)=>b.year-a.year).map(r=>`<a class="cv alb" href="#${r.id}">${scn(RV(r))}<b>${esc(r.title)}</b><small>${r.year}. ${esc(one(r.sum))}</small></a>`).join('');
{const p=['Aquarius','In a Beautiful Place Out in the Country','The Process','Happy Cycling','Dandelion','Prophecy at 1420 MHz'].map(t=>SM.find(s=>s[1]===t)).filter(Boolean);$('vc9').innerHTML=p.map(s=>`<div><h3>${esc(s[1])}</h3><p>${esc(s[2])} <a href="${s[3][1]}" target="_blank" rel="noopener">${esc(s[3][0])}</a></p></div>`).join('')}
$('rare9').innerHTML=window.RARE.slice(0,6).map(rrc).join('');
$('his9').innerHTML=[...$('line').children].map(d=>`<div class="yr"><b>${d.querySelector('time').textContent}</b><p>${d.querySelector('p').innerHTML}</p></div>`).join('');
$('rooms9').innerHTML=[['sets','Sets','Live shows and long mixes, with credits',[5,8,5,5,1,4]],...PACKS.map(p=>[p.slug,p.name,p.line,[6,4,3,6,1,5]]),['old-tapes','The old tapes','A12, Sequoia, Buckie High and about 100 more',[7,5,7,3,2,9]],['records','All records',`${REL.length} releases, tapes and rumours`,[7,4,2,8,2,5]],['dig-deep','Rare finds','Tapes, live recordings and oddities, by depth',[5,2,6,3,3,9]],['decoder','Voices and codes','Who is talking, and the six-number hunt',[3,4,7,2,9,5]],['history','History','Forty years, slowly',[6,2,2,7,1,8]],['ways','Guided sequences','Six routes through the catalogue',[8,5,3,6,2,4]],['versions','Versions','One tune across releases',[7,7,4,5,2,6]],['artists','Autechre','A first dozen, with more to come',[6,6,1,5,0,3]],['tape-room','Tape room','A synthesiser to play with',[9,3,1,8,4,7]],['ranking','Your ranking','What you love, in order',[9,1,0,9,0,2]],['shelf','Saved','Finds and records you kept',[5,1,3,7,1,7]],['tracks','Every track','The full list',[4,8,5,3,3,3]]].map(x=>`<a class="wide" href="#${x[0]}">${scn(nv(x[3],'rm'+x[0]),1.6)}<b>${x[1]}</b><small>${x[2]}</small></a>`).join('');

/* everything plays in the page unless somebody asks for the YouTube Music app */
try{if(localStorage.getItem('hexagon-sun-play')!=='app')PM='page'}catch{PM='page'}
/* the YouTube Music app needs an account, so without that choice its links go to YouTube, which does not */
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="https://music.youtube.com/"]');if(a&&!a.hasAttribute('data-ym')&&!(SOLO&&PM==='app'))a.href=a.href.replace('music.youtube.com/search?q=','www.youtube.com/results?search_query=').replace('music.youtube.com','www.youtube.com')},true);
for(const v of ['dig-deep','decoder','history','tape-room','versions'])$('v-'+v).classList.add('nite');
$('v-library').appendChild($('watch'));$('watch').classList.add('nite');
uiH=h=>{if(h==='home')setAR('boc');if(h==='old-tapes'){cat='mixtape';history.replaceState(null,'','#records');return 'records'}if(h.startsWith('set-')||h==='set'){const [m,a]=h.slice(4).split('~');setAR(a||'boc');if(!MD9[m]||m==='you'&&!lov().length)return 'home';if(ST9?.m!==m||ST9.ar!==AR)openSet(m);return 'set'}if(ARN.includes(h)){setAR(h==='boards-of-canada'?'boc':h==='everything'?'all':h);return 'home'}return h}
uiR=(h,r)=>{const c=document.body.classList;c.toggle('live',cur==='home'||cur==='set');c.toggle('inset',cur==='set');c.toggle('nav-n',!r&&$('v-'+cur).classList.contains('nite'));if(cur==='set'){$('back').hidden=true;drawSet()}if($('pd').open)$('pd').close();wake()}
{const d=document.querySelector('#v-dig-deep .hero');d.insertAdjacentHTML('afterbegin',scn(nv([5,3,7,3,2,9],'dig3'),1.5));d.querySelector('h1').textContent='Rare finds'}
scanZ();
}
