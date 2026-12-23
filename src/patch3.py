import re
s=open('v3src.html').read()
def r(a,b,n=1):
  global s
  assert s.count(a)>=1,a[:90];s=s.replace(a,b,n)
# ---- structure
i=s.index('<nav aria-label="Sections">');j=s.index('</nav>',i)+6
s=s[:i]+'''<style>
nav{position:fixed!important;inset:auto 0 0;top:auto!important;z-index:15;border-top:1px solid #f8efd62e;padding-bottom:env(safe-area-inset-bottom,0px)}
#nav{display:grid;grid-template-columns:repeat(4,1fr);gap:0;padding:4px 8px;max-width:640px}
#nav a{display:grid;justify-items:center;gap:1px;padding:5px 0;font-size:13.5px;line-height:1.2;border-radius:12px;color:var(--mute)}#nav a svg{width:25px;height:25px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linejoin:round;stroke-linecap:round}
#nav a[aria-current]{background:none;color:var(--sun)}#nav a[aria-current] svg{fill:#f6bd4b33}
body{padding-bottom:calc(72px + env(safe-area-inset-bottom,0px))}#pl,#bar{bottom:calc(62px + env(safe-area-inset-bottom,0px))!important;padding-bottom:8px!important}body.pls{padding-bottom:410px!important}body.brs{padding-bottom:160px}
#back{display:block;background:var(--deep);text-decoration:none;color:var(--ink);font-weight:500}#back .w{padding-block:11px}
.por{display:block;width:100%;height:auto}
.fy{position:relative;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);align-items:stretch;background:var(--deep)}.fy>svg{width:100%;height:100%;min-height:360px;display:block}
.fyb{padding:clamp(18px,4vw,44px) max(16px,4vw)}.fyb h2{font-size:clamp(31px,6.2vw,54px);overflow-wrap:anywhere}.fyb .why{margin:12px 0 16px;max-width:46ch}
@media(max-width:760px){.fy{grid-template-columns:1fr}.fy>svg{height:clamp(190px,30vh,280px);min-height:0}}
.r4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin-top:14px}.r4 button{flex-direction:column;gap:3px;padding:8px 2px;border-radius:10px;font-size:14px;line-height:1.15;justify-content:flex-start;text-align:center}.r4 svg,.rt svg{width:24px;height:24px;stroke-width:1.8;stroke:currentColor;fill:none;stroke-linejoin:round}
.r4 button[aria-pressed=true]{background:var(--sun)!important;border-color:var(--sun)!important;color:#22190a!important}
.rt.t4 svg{fill:var(--sun);stroke:var(--sun)}.rt.t3 svg{fill:var(--hot);stroke:var(--hot)}.rt.t2 svg{stroke:var(--sun)}.rt.t1 svg{opacity:.5}
.tl .t button,.tn{border:0;padding:0;min-height:0;background:none;text-align:left;font-weight:500;line-height:1.25;display:inline;border-radius:3px;overflow-wrap:anywhere}
.duel{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px;max-width:760px}.duel button{display:flex;flex-direction:column;align-items:stretch;justify-content:flex-start;gap:0;padding:0 0 12px;border-radius:12px;overflow:hidden;text-align:left;background:var(--deep)}.duel b,.duel small{display:block;padding:0 12px;line-height:1.25;overflow-wrap:anywhere}.duel b{margin-top:10px;font-weight:600;font-size:18px}.duel small{color:var(--mute);font-size:14.5px}
.rk{counter-reset:n}.rk li{grid-template-columns:34px 48px minmax(0,1fr) auto auto!important}.rk .no{font-weight:700;font-size:19px;color:var(--sun);text-align:right;font-variant-numeric:tabular-nums}.rk .por{border-radius:5px}
.tr6{display:grid;gap:9px;margin-top:18px;max-width:640px}.tr6 div{display:grid;grid-template-columns:76px minmax(0,1fr);align-items:center;gap:12px}.tr6 i{display:block;height:22px;background:#f8efd61f;position:relative;border-radius:0 11px 11px 0}.tr6 i b{display:block;height:100%;background:var(--sun);border-radius:0 11px 11px 0}.tr6 i u{position:absolute;top:-3px;bottom:-3px;width:3px;background:var(--hot)}
.dial{display:grid;gap:4px;max-width:560px;margin-top:10px}.dial label{display:grid;grid-template-columns:1fr 1fr;column-gap:10px}.dial label span:nth-child(2){text-align:right}.dial input{grid-column:1/-1}
.lib{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:0 36px;margin-top:14px}.lib a{display:block;padding:14px 0;border-top:1px solid var(--line);color:inherit;text-decoration:none}.lib b{font-size:20px;font-weight:600;display:block}.lib span{color:var(--mute)}
#tk{width:min(620px,100%);max-width:none;margin:auto auto 0;border:0;border-radius:18px 18px 0 0;background:var(--deep);color:var(--ink);padding:0 0 max(24px,env(safe-area-inset-bottom,0px));max-height:90dvh;overflow:auto}#tk::backdrop{background:#04171ad9}@media(min-width:700px){#tk{margin:auto;border-radius:18px}}#tk .in{padding:16px clamp(16px,4vw,30px)}#tk>svg{height:150px;width:100%;display:block}
#card{flex:1 0 100%}#card:empty{display:none}
</style>
<nav aria-label="Sections"><div class="w" id="nav"><a href="#home"><svg viewBox="0 0 24 24"><path d="M12 2.500l8.300 4.800v9.400L12 21.500l-8.300-4.800V7.300z"/><circle cx="12" cy="12" r="3.200"/></svg>For you</a><a href="#ranking"><svg viewBox="0 0 24 24"><path d="M4 20v-7h4v7zM10 20V4h4v16zM16 20v-11h4v11z"/></svg>Ranking</a><a href="#dig-deep"><svg viewBox="0 0 24 24"><path d="M3 6h18M5 11h14M8 16h8M11 21h2"/></svg>Dig</a><a href="#library"><svg viewBox="0 0 24 24"><path d="M4 4h4v16H4zM10 4h4v16h-4zM16.500 5l3.500-.7 2 15-3.600.7z"/></svg>Library</a></div></nav>'''+s[j:]
# split the old home
a=s.index('<section id="v-home" data-v>');b=s.index('</section>',a)
home=s[a:b+10]
x=home.index('<div class="w sec"><form class="find" id="hfind">');tail=home[x:-10]
dig=home[:x].replace('id="v-home"','id="v-dig-deep"').replace('data-v>','data-v hidden>',1)+'</section>'
tail=tail.replace('<div class="w sec"><form','<div class="w sec"><h1 style="font-size:clamp(34px,7vw,52px)">Library</h1><form style="margin-top:18px"',1)
links='''<div class="lib"><a href="#records"><b>All records</b><span>Official, private tapes, remixes and lost ones</span></a><a href="#tracks"><b>Every track</b><span>Search, sort and rank in bulk</span></a><a href="#versions"><b>Versions</b><span>The same tune across releases</span></a><a href="#decoder"><b>Voices and codes</b><span>Samples, sources and the number hunt</span></a><a href="#history"><b>History</b><span>Timeline, concerts and further reading</span></a><a href="#tape-room"><b>Tape room</b><span>A playable synthesiser and a backwards bench</span></a><a href="#shelf"><b>Shelf</b><span>Finds you kept, records you starred, backup</span></a></div>'''
tail=tail.replace('</form></div>','</form>'+links+'</div>',1)
new='''<a id="back" href="#library" hidden><div class="w">← <span></span></div></a>
<section id="v-home" data-v><div class="fy" id="fy"></div>
<div style="background:#08262a"><div class="w" style="padding-block:14px"><div class="scroll" id="lanes" role="group" aria-label="Where to look"></div><details><summary style="cursor:pointer;padding:12px 0 4px;font-weight:500">Tune the search</summary><div class="dial"><label><span>Close to home</span><span>Further out</span><input type="range" id="dfar" min="0" max="1" step=".05" aria-label="How far to look"></label><label><span>Accessible</span><span>Obscure</span><input type="range" id="dobs" min="0" max="1" step=".05" aria-label="Accessible to obscure"></label></div></details></div></div>
<div class="w sec"><h2>Then these</h2><p class="lede" id="fyn"></p><div class="row" style="margin-top:14px"><button class="go" id="fyall">Play them in order</button><button id="fysp">Find more artists on Spotify</button></div><p class="mute sm" id="fym" aria-live="polite" style="margin-top:8px"></p><ul class="tl" id="fyl" data-ls style="margin-top:12px"></ul></div></section>
<section id="v-ranking" data-v hidden><div class="w sec"><h1 style="font-size:clamp(34px,7vw,52px)">Your ranking</h1><p class="lede" id="rkn"></p><div id="duel"></div></div>
<div style="background:var(--deep)"><div class="w sec"><h2>The order</h2><div class="row" style="margin-top:14px"><button class="go" id="rkplay">Play from the top</button><button id="rksp">Save to Spotify</button><a class="btn" href="#tracks">Rank more</a></div><p class="mute sm" id="rkm" aria-live="polite" style="margin-top:8px"></p><ul class="tl rk" id="rkl" data-ls style="margin-top:12px"></ul></div></div>
<div class="w sec"><h2>What you go for</h2><p class="lede" id="tasten"></p><div class="tr6" id="taste"></div></div></section>
'''
s=s[:a]+new+dig+'\n<section id="v-library" data-v hidden>'+tail+'</section>'+s[b+10:]
r('<dialog id="find"','<dialog id="tk" aria-labelledby="tkt"></dialog><dialog id="find"')
r('<div id="bar" hidden><div class="w"><div id="btx" aria-live="polite"></div>','<div id="bar" hidden><div class="w"><div id="card"></div><div id="btx" aria-live="polite"></div><button id="bcard" hidden style="min-height:44px;padding-inline:12px">In page</button><button class="ic rt" id="brt" hidden aria-label="Rank this track"></button>')
r('<script src="finds.js"></script>','<script src="finds.js"></script><script src="taste.js"></script>')
r('<h3 style="margin-top:34px">Starred tracks</h3><div class="row" style="margin-top:10px"><button id="spl">Save starred tracks to Spotify</button></div><ul class="tl" id="strk" style="margin-top:12px"></ul>','<div hidden><button id="spl"></button><ul id="strk"></ul></div>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s);s=s.replace(m[0],'<meta name="claude:search" content="A Boards of Canada listening companion. It recommends one track at a time from the band’s catalogue, private tapes and other artists, explains why, and learns from a personal ranking built by rating tracks and choosing between pairs. Also a dig through rare recordings and a full library of records, tracks, versions, samples and history. Deep teal and sun-yellow, with a hexagon portrait drawn for each track.">')
# ---- routing
r("const VIEWS=['home',","const VIEWS=['home','ranking','dig-deep','library',")
r("for(const a of $('nav').children){const on=a.hash==='#'+(r?'records':h);on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current');if(on)$('nav').scrollLeft=a.offsetLeft-60}","{const top=['home','ranking','dig-deep','library'].includes(h)&&!r;for(const a of $('nav').children){const on=a.hash==='#'+(top?h:'library');on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')}$('back').hidden=top;$('back').hash=r?'#records':'#library';$('back').querySelector('span').textContent=r?'All records':'Library'}if(h==='home')foryou();if(h==='ranking')ranking();")
# ---- rows
i=s.index(" const p=t.sp?`<a class=\"btn ic play\" data-play=");j=s.index("</li>`}",i)+7
s=s[:i]+''' const h=t.sp?'https://open.spotify.com/track/'+t.sp:t.yt?yturl(...t.yt):'',p=h?`<a class="btn ic ${t.sp?'play':'yt'}" data-it="${t.k}" href="${h}" target="_blank" rel="noopener" aria-label="Play ${esc(t.t)}">${t.sp||SOLO?I.play:I.yt}</a>`:`<span class="mute sm num" style="text-align:center">${t.n}</span>`;
 return `<li style="grid-template-columns:44px minmax(0,1fr) auto auto">${p}<span class="t">${IT[t.k]?`<button data-sh="${t.k}">${esc(t.t)}</button>`:`<b>${esc(t.t)}</b>`}${sub?`<small>${sub}</small>`:''}</span><span class="num mute sm">${t.len||''}</span>${IT[t.k]?rb(t.k):'<span></span>'}</li>`}'''+s[j:]
r('${r.tracks.length?`<ul class="tl">','${r.tracks.length?`<ul class="tl" data-ls>');r('<ul class="tl" id="tlist"','<ul class="tl" id="tlist" data-ls')
r("s:'Starred',u:'Not yet heard'","s:'Ranked',u:'Not ranked'")
r("tf==='s'&&has(t.k,'s')||tf==='u'&&!has(t.k,'h')","tf==='s'&&R.t[t.k]||tf==='u'&&!R.t[t.k]")
r("const hd=OWN.filter(t=>has(t.k,'h'))","const hd=OWN.filter(t=>has(t.k,'h')||R.t[t.k])")
r("Press the tick beside any track.","Rank a track and it counts as heard.")
r("const SOLO=!!window.STANDALONE;","");r("const REL=window.RELEASES","const SOLO=!!window.STANDALONE;const REL=window.RELEASES")
# ---- find sheet gains ranking
r('<div class="nx"><h3 style="margin-bottom:8px">Where it leads','${rkey(f)?r4(rkey(f)):\'\'}<div class="nx"><h3 style="margin-bottom:8px">Where it leads')
# ---- saving
r("if(v.rid==='finds'){","if(v.rid==='ranks'){if(!R.dirty&&!R.busy)adopt(v);continue}if(v.rid==='finds'){")
r("{col=c;flush();gflush()}","{col=c;flush();gflush();rflush()}")
# ---- Spotify start reports back
r("playing=true;say(name,'Sent to Spotify',{ctl:1});setTimeout(now,1800)}","playing=true;say(name,'Sent to Spotify',{ctl:1});setTimeout(now,1800);return true}")
r("else say('Spotify is not open anywhere','Open the app, then press play here again. Or '+link(url,'open this in Spotify'))","else{say('Spotify is asleep on your devices','Use Spotify’s card here, or open the app once and press play again.');spCard(CUR)}")
r("if(it?.name)say(it.name,","if(it?.name)say2(it),say(it.name,")
r("$('bx').onclick=()=>$('bar').hidden=true;","$('bx').onclick=()=>{$('bar').hidden=true;$('card').innerHTML='';CARD?.remove?.();CARD=null;document.body.classList.remove('brs')};let CARD=null,CUR=null;")
r("function say(t,sub='',o={}){","function say(t,sub='',o={}){document.body.classList.add('brs');")
r("$('rnd').onclick=()=>{const l=OWN","$('rnd').onclick=()=>{if(!SOLO&&mcp){const l=Object.values(IT).filter(i=>i.kind==='boc'&&i.sp);const p=l[Math.floor(Math.random()*l.length)];return play(p.k,[p.k])}const l=OWN")
# standalone interception must leave our own play buttons alone
r("const h=a.href;let m,t;","if(a.dataset.it)return;const h=a.href;let m,t;")
r("$('pt').onclick=()=>{const x=Q[qi];","$('pt').onclick=()=>{const x=Q[qi];if(x?.ik&&IT[x.ik])return sheet(x.ik);")
eng=r'''
/* ---------- taste: every playable thing in one table ---------- */
const DIM=['tune','drums','dread','warmth','voices','haze'],WT=[1,1.25,1.35,1,.7,.85];
const tn=s=>s.toLowerCase().replace(/\s*[\(\[][^)\]]*[\)\]]/g,'').replace(/ - .*(remix|remaster|version).*$/,'').replace(/[’']/g,"'").trim();
const IT={},vec=x=>x&&x!=='-'&&x!=='0000000'?[...x].map(Number):null,TV={};
for(const [id,l] of Object.entries(window.TRAITS))l.split(' ').forEach((x,i)=>{const t=BY[id].tracks[i],v=vec(x);if(v)TV[tn(t.t)]??=v;IT[t.k]={k:t.k,t:t.t,by:'Boards of Canada',rel:t.r.title,rid:id,y:t.r.year,len:secs(t.len),sp:t.sp,yt:t.yt?.[0],s:t.yt?.[1]||0,kind:t.sp?'boc':'tape',v,bpm:window.BPM[t.sp]||0,est:id==='inferno-2026',tr:t}});
for(const t of OWN)if(!IT[t.k]&&(t.sp||t.yt)&&['mixtape','deepcut','broadcast'].includes(t.r.cat))IT[t.k]={k:t.k,t:t.t.startsWith('[')?'Untitled, '+t.side:t.t,by:'Boards of Canada',rel:t.r.title,rid:t.r.id,y:t.r.year,len:secs(t.len),sp:t.sp,yt:t.yt?.[0],s:t.yt?.[1]||0,kind:t.sp?'boc':'tape',v:TV[tn(t.t)]||null,bpm:0,tr:t};
{const a=IT['r35tt-1996::12'];if(a){a.yt='Kgf0ktARe-w';a.t='Audiotrack 12';a.s=0;a.fix=1}}
for(const f of window.FINDS)if(f.yt&&['strays','live','shop','fault'].includes(f.L)&&f.id!=='Kgf0ktARe-w')IT['f:'+f.id]={k:'f:'+f.id,t:f.t,by:f.by||'YouTube',rel:LAY[LN[f.L]][1],rid:'L'+f.L,y:0,len:secs2(f.len),yt:f.yt,s:0,kind:'tape',v:TV[f.k]||null,bpm:0,fd:f};
const addX=o=>IT['x:'+o.id]??={k:'x:'+o.id,t:o.t,by:o.by,rel:o.rel||'',rid:'x'+o.by,y:0,len:o.len||0,sp:o.id,kind:'other',v:vec(o.v),bpm:o.bpm||0,ext:!o.v};
window.OTHERS.forEach(addX);
for(const i of Object.values(IT))i.tk=i.fd&&!/^(unknown|closes|catalog 3|acid memories|societas|live \\d+|r35tt.*|twoism|web loops)$/.test(i.fd.k)?tn(i.fd.k):tn(i.t);
const tk=i=>i.tk||tn(i.t);
const rkey=f=>f.L==='tape'?(A.includes(f)&&f.rec?Object.keys(window.TAPE).find(k=>window.TAPE[k][0]===f.id):''):IT['f:'+f.id]?'f:'+f.id:f.sp?.startsWith('spotify:track:')&&IT['x:'+f.id]?'x:'+f.id:f.id==='Kgf0ktARe-w'?'r35tt-1996::12':'';

/* ---------- ranking ---------- */
const BASE={4:1600,3:1450,2:1300,1:900},TIER={4:'Rises above',3:'Love it',2:'Like it',1:'Not for me'};
const SEED={'geogaddi-2002::2':4,'geogaddi-2002::12':4,'geogaddi-2002::14':4,'hi-scores-1996::6':4,'r35tt-1996::12':4,'geogaddi-2002::10':3,'geogaddi-2002::18':3,'geogaddi-2002::11':3,'geogaddi-2002::13':3};
const R={t:{},s:{},d:[],x:[],no:[],far:.35,obs:.6,seed:true,dirty:false,busy:false};
function adopt(v){R.t={};R.s={};for(const e of v.l||[]){R.t[e.k]=e.t;R.s[e.k]=e.s}R.d=[...(v.d||[])];R.x=(v.x||[]).map(o=>({...o}));R.no=[...(v.no||[])];R.far=v.far??.35;R.obs=v.obs??.6;R.seed=false;R.x.forEach(addX);redraw()}
const pack=()=>({rid:'ranks',l:Object.keys(R.t).map(k=>({k,t:R.t[k],s:+R.s[k].toFixed(4)})),d:R.d.slice(-400),x:R.x.slice(-80),no:R.no.slice(-300),far:R.far,obs:R.obs});
const RLS='hexagon-sun-ranks';let had=null;try{had=JSON.parse(localStorage.getItem(RLS)||'null')}catch{}
if(had)adopt0(had);else for(const [k,t] of Object.entries(SEED)){R.t[k]=t;R.s[k]=BASE[t]-Object.keys(R.t).length}
function adopt0(v){const rd=redraw.off;redraw.off=1;adopt(v);redraw.off=rd;R.dirty=true}
for(const r of Object.values(S))for(const n of r.s||[]){const k=r.rid+'::'+n;if(IT[k]&&!R.t[k]){R.t[k]=3;R.s[k]=BASE[3]}}
function redraw(){if(redraw.off)return;if(cur==='home')foryou(1);if(cur==='ranking')ranking();mk()}
function rsave(){R.seed=false;R.dirty=true;try{localStorage.setItem(RLS,JSON.stringify(pack()))}catch{}clearTimeout(rsave.t);rsave.t=setTimeout(rflush,500)}
async function rflush(){if(!col||!R.dirty||R.busy)return;R.dirty=false;R.busy=true;try{await col.doc('ranks').set(JSON.parse(JSON.stringify(pack())))}catch{$('shs').dataset.err='1'}R.busy=false;if(R.dirty)rflush()}
const HX={4:'<svg viewBox="0 0 24 24"><path d="M12 2l8.700 5v10L12 22l-8.700-5V7z"/><path d="M12 7l4.300 2.500v5L12 17l-4.300-2.500v-5z"/></svg>',3:'<svg viewBox="0 0 24 24"><path d="M12 2.500l8.300 4.800v9.400L12 21.500l-8.300-4.800V7.300z"/></svg>',2:'<svg viewBox="0 0 24 24"><path d="M12 2.500l8.300 4.800v9.400L12 21.500l-8.300-4.800V7.300z"/><path d="M12 9.500v5M9.500 12h5"/></svg>',1:'<svg viewBox="0 0 24 24"><path d="M12 2.500l8.300 4.800v9.400L12 21.500l-8.300-4.800V7.300z"/><path d="M8 12h8"/></svg>',0:'<svg viewBox="0 0 24 24"><path d="M12 2.500l8.300 4.800v9.400L12 21.500l-8.300-4.800V7.300z"/></svg>'};
const rb=k=>`<button class="ic rt t${R.t[k]||0}" data-sh="${esc(k)}" data-rb="${esc(k)}" aria-label="${R.t[k]?TIER[R.t[k]]+'. Change rank':'Rank'}: ${esc(IT[k].t)}">${HX[R.t[k]||0]}</button>`;
const r4=k=>`<div class="r4" role="group" aria-label="Rank it">${[1,2,3,4].map(n=>`<button data-rk="${esc(k)}" data-n4="${n}" aria-pressed="${R.t[k]===n}">${HX[n]}${TIER[n]}</button>`).join('')}</div>`;
function mk(){for(const b of document.querySelectorAll('[data-rb]')){const n=R.t[b.dataset.rb]||0;b.className='ic rt t'+n;b.innerHTML=HX[n]}for(const b of document.querySelectorAll('[data-rk]'))b.setAttribute('aria-pressed',R.t[b.dataset.rk]===+b.dataset.n4);const n=nowK&&R.t[nowK]||0;$('brt').hidden=!nowK;$('bcard').hidden=!nowK||SOLO||!C?.use;$('brt').className='ic rt t'+n;$('brt').innerHTML=HX[n]}
function rate(k,n){if(R.t[k]===n){delete R.t[k];delete R.s[k]}else{const l=Object.keys(R.t).filter(x=>x!==k&&R.t[x]===n).map(x=>R.s[x]);R.t[k]=n;R.s[k]=Math.max(BASE[n]-90,Math.min(BASE[n],...l)-1)}R.d=R.d.filter(p=>!p.split('|').includes(k));rsave();mk()}

/* ---------- likeness ---------- */
const lr=(a,b)=>a&&b?Math.min(1,Math.abs(Math.log(a/b))/1.7):.35;
const tp=(a,b)=>{if(!a||!b)return .4;const d=Math.abs(Math.log2(a/b));return Math.min(d,Math.abs(d-1))*2};
function sim(a,b){if(a.v&&b.v){let d=0;for(let i=0;i<6;i++)d+=WT[i]*((a.v[i]-b.v[i])/10)**2;return Math.exp(-d*4.2)*(1-.3*lr(a.len,b.len))*(1-.08*tp(a.bpm,b.bpm))}
 return (.34+(a.rid===b.rid?.14:0)+(a.kind==='tape'&&b.kind==='tape'?.1:0)+(a.y&&b.y&&Math.abs(a.y-b.y)<2?.05:0))*(1-.45*lr(a.len,b.len))*(1-.08*tp(a.bpm,b.bpm))}
const AV=[0,1,2,3,4,5].map(d=>{const l=Object.values(IT).filter(i=>i.kind==='boc'&&i.v);return l.reduce((s,i)=>s+i.v[d],0)/l.length});
const HI=['a strong tune','heavy drums','unease','warmth','voices','haze'];
function shared(a,b){if(!a.v||!b.v)return [];const o=[];for(let i=0;i<6;i++){const m=Math.min(a.v[i],b.v[i]);if(m>=6)o.push([m-AV[i],HI[i]])}if(a.v[1]<2&&b.v[1]<2)o.push([3,'no drums']);if(a.len&&a.len<100&&b.len&&b.len<100)o.push([3.5,'miniature length']);if(a.v[3]<=3&&b.v[3]<=3)o.push([1.6,'nothing cosy']);return o.sort((x,y)=>y[0]-x[0]).slice(0,3).map(x=>x[1])}
const lov=()=>Object.keys(R.t).filter(k=>IT[k]&&R.t[k]>1).map(k=>[IT[k],{4:1,3:.8,2:.45}[R.t[k]]]);
const canPlay=i=>i.sp||(SOLO&&i.yt);
const LANES={all:['Everything',i=>canPlay(i)],boc:['Boards of Canada',i=>i.kind==='boc'],other:['Other artists',i=>i.kind==='other'],mini:['Miniatures',i=>i.len&&i.len<105&&canPlay(i)],tape:['Tapes and rarities',i=>i.kind==='tape'&&i.yt]};
let lane='all',seedN=1;const sk=new Set();
function recs(n=14,ln=lane,no=new Set()){const L=lov(),H=Object.keys(R.t).filter(k=>IT[k]&&R.t[k]===1).map(k=>IT[k]),tune=new Set(Object.keys(R.t).filter(k=>IT[k]&&IT[k].kind!=='other').map(k=>tk(IT[k])));
 const c=[];for(const i of Object.values(IT)){if(R.t[i.k]||R.no.includes(i.k)||sk.has(i.k)||no.has(i.k)||!LANES[ln][1](i)||(i.kind!=='other'&&tune.has(tk(i))))continue;
  const m=L.map(([l,w])=>[w*sim(l,i),l]).sort((a,b)=>b[0]-a[0]);if(!m.length)continue;const top=m.slice(0,3),a=top.reduce((s,x)=>s+x[0],0)/top.length,bad=Math.max(0,...H.map(h=>sim(h,i))),fam=i.v?i.v[6]/10:i.kind==='tape'?.1:.3;
  let j=0;for(const ch of i.k)j=(j*31+ch.charCodeAt()+seedN*7)%997;
  const near=m[0][0];c.push([a*.6+near*.4-bad*.45-(R.far-.35)*near*.75+(R.obs-.5)*(.55-fam)*.45+j/997*.05-(i.est?.03:0),i,m[0][1]])}
 c.sort((a,b)=>b[0]-a[0]);const out=[],cnt={},ts=new Set();while(out.length<n&&c.length){let bi=0,bs=-9;for(let q=0;q<Math.min(c.length,60);q++){const i=c[q][1];if(i.kind!=='other'&&ts.has(tk(i)))continue;const v=c[q][0]-(cnt[i.rid]||0)*.07-(ln==='all'?(cnt['~'+i.kind]||0)*.022:0)-(cnt['@'+c[q][2].k]||0)*.035;if(v>bs){bs=v;bi=q}}if(bs===-9)break;const [p]=c.splice(bi,1);out.push(p);cnt[p[1].rid]=(cnt[p[1].rid]||0)+1;cnt['~'+p[1].kind]=(cnt['~'+p[1].kind]||0)+1;cnt['@'+p[2].k]=(cnt['@'+p[2].k]||0)+1;if(p[1].kind!=='other')ts.add(tk(p[1]))}return out}
function why(i,l,full){const w=shared(i,l);if(w.length)return `Close to ${l.t}: ${w.join(', ')}.`;if(i.ext)return 'Spotify suggested it from your top tracks.';if(i.v&&l.v)return `The nearest match is ${l.t}.`;if(i.rid===l.rid)return `Same tape as ${l.t}. Nobody has mapped its sound yet, so this is a guess.`;return `A wild card, nearest to ${l.t} by age and length.`}
const kin=(k,n=6)=>{const a=IT[k],t=new Set([tk(a)]),o=[];for(const [s,i] of Object.values(IT).filter(i=>i.k!==k&&(i.sp||i.yt)).map(i=>[sim(a,i),i]).sort((x,y)=>y[0]-x[0])){const q=tk(i);if(t.has(q))continue;t.add(q);o.push(i);if(o.length>=n)break}return o};

/* ---------- a portrait drawn from the traits ---------- */
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.substr(i,2),16)*(1-t)+parseInt(b.substr(i,2),16)*t).toString(16).padStart(2,'0')).join('');
function por(i,w=600,h=600){const v=i.v;let q=0;for(const c of i.k)q=(q*33+c.charCodeAt())%9973;const cx=w/2+((q%7)-3)*w*.03,cy=h/2+((q%5)-2)*h*.02,S0=Math.min(w,h);if(!v)return `<svg class="por" viewBox="0 0 ${w} ${h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path fill="#1a4148" d="M0 0H${w}V${h}H0z"/>${[.42,.31,.2].map((s,n)=>`<polygon points="${hex(cx,cy,S0*s,q%60+n*9)}" fill="none" stroke="#afcdc6" stroke-width="${S0*.012}" stroke-dasharray="${S0*.04} ${S0*.03}" opacity="${.45+n*.2}"/>`).join('')}</svg>`;
 const x=Math.max(0,Math.min(1,(v[2]-v[3]+8)/16)),bg=x<.5?mix('#e8a043','#1f6f70',x*2):mix('#1f6f70','#2b1a34',(x-.5)*2),fg=x<.5?mix('#fff1c4','#f6bd4b',x*2):mix('#f6bd4b','#e2603a',(x-.5)*2),dk=mix(bg,'#04171a',.55);let o=`<path fill="${bg}" d="M0 0H${w}V${h}H0z"/>`;
 const rg=Math.round(v[1]*.75);for(let n=rg;n>0;n--)o+=`<polygon points="${hex(cx,cy,S0*(.2+n*.075),30+n*(q%9))}" fill="none" stroke="${dk}" stroke-width="${S0*(.008+v[1]*.0022)}" opacity="${(.9-n*.08).toFixed(2)}"/>`;
 const hz=Math.round(v[5]/1.4);for(let n=hz;n>0;n--)o+=`<polygon points="${hex(cx+n*S0*.012,cy-n*S0*.008,S0*(.09+v[0]*.013+n*.022),30)}" fill="${fg}" opacity=".15"/>`;
 o+=`<polygon points="${hex(cx,cy,S0*(.07+v[0]*.013),30)}" fill="${fg}"/>`;for(let n=0;n<v[4];n++)o+=`<rect x="${(cx-S0*.17+n*S0*.042).toFixed(0)}" y="${(cy-S0*.02-((n*7+q)%5)*S0*.014).toFixed(0)}" width="${(S0*.016).toFixed(0)}" height="${(S0*(.04+((n*7+q)%5)*.028)).toFixed(0)}" fill="${dk}"/>`;
 return `<svg class="por" viewBox="0 0 ${w} ${h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${o}</svg>`}

/* ---------- playing ---------- */
const href=i=>i.sp?'https://open.spotify.com/track/'+i.sp:yturl(i.yt,i.s);
const pb=(i,big)=>big?`<a class="btn go" data-it="${esc(i.k)}" href="${href(i)}" target="_blank" rel="noopener" style="min-height:50px;padding-inline:26px;font-size:18px">${I.play.replace('<svg','<svg width="20" height="20" fill="currentColor"')}${canPlay(i)?'Play':'Open on YouTube'}</a>`:`<a class="btn ic ${canPlay(i)?'play':'yt'}" data-it="${esc(i.k)}" href="${href(i)}" target="_blank" rel="noopener" aria-label="Play ${esc(i.t)}">${canPlay(i)?I.play:I.yt}</a>`;
const sub=i=>i.kind==='other'?i.by:i.kind==='tape'&&i.fd?i.by:i.rel;
const qo=i=>{const o=i.tr&&!i.fix?ti(i.tr):{yt:i.yt,s:i.s,sp:i.yt?null:'spotify:track:'+i.sp};return {...o,t:i.t,by:i.kind==='other'?i.by:i.rel,ik:i.k}};
let nowK=null,PQ=[];
async function play(k,list=[k]){const l=list.map(x=>IT[x]).filter(x=>x&&canPlay(x)),at=Math.max(0,l.findIndex(x=>x.k===k));if(!l.length)return;if(SOLO)return load(l.map(qo),at);
 const q=l.slice(at).filter(x=>x.sp).slice(0,12),i=q[0];nowK=i.k;CUR=i;PQ=q;$('card').innerHTML='';say(i.t,'Finding it on Spotify');mk();
 try{const e=(await sp('get_entity',{uris:q.map(x=>'spotify:track:'+x.sp),language:'en-IE'})).entities||[],u=x=>e.find(y=>y.uri==='spotify:track:'+x.sp)?.playback?.play_uri;if(!u(i))throw 0;const tok=play.n=(play.n||0)+1;
  if(await start(u(i),i.t,href(i))){await new Promise(r=>setTimeout(r,1500));for(const x of q.slice(1)){if(play.n!==tok)return;if(u(x))await sp('add_to_queue',{play_uri:u(x)})}}}catch{if(!playing)say('Spotify did not answer',link(href(i),'Open it in Spotify'))}}
/* Spotify's own card, shown inside the page */
async function spCard(i){if(!i)return;const el=$('card'),no=w=>{CARD?.remove?.();CARD=null;el.innerHTML=`<p class="sm" style="padding:6px 0">${w} ${link(href(i),'Open in Spotify')}</p>`};el.innerHTML='<p class="sm mute" style="padding:6px 0">Loading Spotify’s card…</p>';
 try{const em=await Promise.race([C?.use?.('embed'),new Promise(r=>setTimeout(r,9000))]);if(!em?.render)return no('Spotify’s card is not available in this app.');CARD?.remove?.();el.innerHTML='<div></div>';let ok=0;const h=await Promise.race([em.render(el.firstChild,{server:'Spotify',tool:'query_catalog',input:{queries:[{query:i.t.replace(/\s*\([^)]*\)/g,''),creator:i.by,entity_types:['MUSIC']}],language:'en-IE',limit:1},theme:'dark'}),new Promise(r=>setTimeout(r,9000))]);
  if(!h)return no('Spotify’s card did not load.');CARD=h;const st=x=>{const v=x?.status||x;if(v==='live')ok=1;if((v==='blocked'||v==='fallback')&&CARD===h)no('Spotify’s card did not load.')};st(h.status);h.onStatus?.(st);setTimeout(()=>{if(!ok&&CARD===h&&h.onStatus)no('Spotify’s card did not load.')},12000)}catch{no('Spotify’s card did not load.')}}
function say2(it){const m=Object.values(IT).find(x=>x.sp&&it.uri==='spotify:track:'+x.sp)||PQ.find(x=>tn(x.t)===tn(it.name||''));nowK=m?.k||null;if(m){CUR=m;if(m.tr&&!has(m.k,'h'))tog(m.k,'h')}mk()}
setInterval(()=>{if(!SOLO&&mcp&&playing&&!document.hidden&&!$('bar').hidden)now()},12000);
$('bcard').onclick=()=>{if($('card').firstChild){CARD?.remove?.();CARD=null;$('card').innerHTML=''}else spCard(CUR)};$('brt').onclick=()=>nowK&&sheet(nowK);$('btx').onclick=e=>{if(nowK&&!e.target.closest('a'))sheet(nowK)};

/* ---------- track sheet ---------- */
const rowI=(i,w)=>`<li style="grid-template-columns:44px minmax(0,1fr) auto">${pb(i)}<span class="t"><button data-sh="${esc(i.k)}">${esc(i.t)}</button><small>${esc(w)}</small></span>${rb(i.k)}</li>`;
function sheet(k){const i=IT[k];if(!i)return;const d=$('tk'),al=Object.values(IT).filter(x=>x.k!==k&&x.kind!=='other'&&i.kind!=='other'&&tk(x)===tk(i)).slice(0,5);d.dataset.k=k;for(const x of ['find','run'])if($(x).open)$(x).close();
 d.innerHTML=`${por(i,900,260)}<div class="in"><div class="row" style="justify-content:space-between;flex-wrap:nowrap;align-items:start"><div><h2 id="tkt" style="font-size:clamp(27px,6vw,38px);overflow-wrap:anywhere">${esc(i.t)}</h2><p class="mute">${i.tr?`<a href="#${i.rid}" data-cl>${esc(i.rel)}</a>, ${i.y}`:esc([i.by,i.rel].filter(Boolean).join(', '))}${i.len?`, <span class="num">${mm(i.len)}</span>`:''}</p></div><button class="ic" data-cl aria-label="Close">${I.x}</button></div><div class="row" style="margin-top:14px">${i.sp||i.yt?pb(i,1):''}</div>${r4(k)}${i.v?`<p class="mute" style="margin-top:14px">${esc(tell(i))}</p>`:''}<h3 style="margin-top:22px">Goes with</h3><ul class="tl" data-ls style="margin-top:8px">${kin(k).map(x=>rowI(x,[sub(x),shared(i,x).join(', ')].filter(Boolean).join('. ')||x.by)).join('')}</ul>${al.length?`<h3 style="margin-top:22px">Other versions</h3><ul class="tl" data-ls style="margin-top:8px">${al.map(x=>rowI(x,x.rel+(x.y?', '+x.y:''))).join('')}</ul>`:''}</div>`;
 if(!d.open)d.showModal();d.scrollTop=0}
function tell(i){const v=i.v,o=[];if(v[1]>=7)o.push('heavy drums');else if(v[1]<2)o.push('no drums');if(v[2]>=7)o.push('uneasy');if(v[3]>=7)o.push('warm');if(v[0]>=8)o.push('a strong tune');if(v[4]>=6)o.push('voices');if(v[5]>=8)o.push('deep haze');const s=(o.length?o:['balanced, nothing dominates']).join(', ')+(i.bpm?`. About ${i.bpm>165?Math.round(i.bpm/2):i.bpm} BPM`:'')+'.';return s[0].toUpperCase()+s.slice(1)+(i.est?' New record, so this reading is rougher.':'')}

/* ---------- For you ---------- */
let F1=null,FL=[];
function foryou(keep){$('lanes').innerHTML=Object.entries(LANES).map(([k,v])=>`<button data-ln="${k}" aria-pressed="${k===lane}">${v[0]}</button>`).join('');$('dfar').value=R.far;$('dobs').value=R.obs;
 const l=recs(13);if(!(keep&&F1&&!R.t[F1[1].k]&&LANES[lane][1](F1[1])))F1=l[0];FL=l.filter(x=>x[1]!==F1?.[1]).slice(0,12);
 $('fy').innerHTML=F1?`${por(F1[1],800,700)}<div class="fyb"><p class="mute">${esc(F1[1].kind==='other'?F1[1].by:F1[1].rel)}</p><h2>${esc(F1[1].t)}</h2><p class="why">${esc(why(F1[1],F1[2]))}</p><div class="row">${pb(F1[1],1)}<button data-sk>Another</button><button data-sh="${esc(F1[1].k)}">More</button></div>${r4(F1[1].k)}</div>`:`${por({k:'none'},800,700)}<div class="fyb"><h2>Nothing left here</h2><p class="why">You have ranked everything in this group. Pick another, or find more artists on Spotify.</p></div>`;
 $('fyl').innerHTML=FL.map(x=>rowI(x[1],sub(x[1])+'. '+why(x[1],x[2]))).join('');
 $('fyn').textContent=R.seed?'Based on the tracks you told me about. Rank a few more and this sharpens.':`Based on ${Object.keys(R.t).length} ranked tracks.`;$('fysp').hidden=SOLO;$('fyall').hidden=lane==='tape'&&!SOLO}
$('lanes').onclick=e=>{const b=e.target.closest('[data-ln]');if(b){lane=b.dataset.ln;const x=$('lanes').scrollLeft;foryou();$('lanes').scrollLeft=x}};
for(const [i,p] of [['dfar','far'],['dobs','obs']])$(i).onchange=e=>{R[p]=+e.target.value;rsave();foryou()};
$('fyall').onclick=()=>{const l=[F1,...FL].filter(Boolean).map(x=>x[1].k);if(!SOLO&&!mcp)return $('fym').textContent='Spotify is not connected in this view.';play(l.find(k=>canPlay(IT[k])),l)};
$('fysp').onclick=async()=>{const m=$('fym');if(!mcp)return m.textContent='Spotify is not connected in this view.';const top=order().filter(i=>i.kind==='boc').slice(0,5);m.textContent='Asking Spotify for artists near '+top.slice(0,3).map(i=>i.t).join(', ')+'…';$('fysp').disabled=true;
 try{let l=(await sp('search',{prompt:`Lesser-known tracks by other artists similar to Boards of Canada ${top.map(i=>'"'+i.t+'"').join(', ')}`,language:'en-IE',limit:20})).entities||[];const c=l.find(e=>e.entity_type==='COLLECTION'&&/playlist/.test(e.uri));if(c)l=(await sp('get_collection_items',{uri:c.uri,page_size:60})).entities||[];let n=0;
  for(const e of l){const id=/^spotify:track:(\w{22})$/.exec(e.uri||'')?.[1],by=(e.creators||[]).map(x=>x.name).join(', ');if(!id||IT['x:'+id]||/boards of canada/i.test(by+e.name))continue;const o={id,t:String(e.name).slice(0,120),by:by.slice(0,120),rel:String(e.parent?.name||'').slice(0,120),len:Math.round((e.playback?.duration_ms||0)/1000),bpm:Math.round(e.bpm||0)};R.x.push(o);addX(o);n++}
  rsave();lane='other';foryou();m.textContent=n?`${n} new tracks added to Other artists.`:'Nothing new this time.'}catch{m.textContent='Spotify did not answer. Try again in a minute.'}$('fysp').disabled=false};

/* ---------- Ranking ---------- */
const order=()=>Object.keys(R.t).filter(k=>IT[k]&&R.t[k]>1).sort((a,b)=>R.s[b]-R.s[a]||IT[a].t.localeCompare(IT[b].t)).map(k=>IT[k]);
let DU=null;
function pair(){const o=order();let b=null,bs=1e9;for(let i=0;i<o.length;i++)for(let j=i+1;j<Math.min(o.length,i+6);j++){const id=[o[i].k,o[j].k].sort().join('|');if(R.d.includes(id))continue;const n=k=>R.d.filter(p=>p.split('|').includes(k)).length,s=Math.abs(R.s[o[i].k]-R.s[o[j].k])+n(o[i].k)*45+n(o[j].k)*45+i*2+Math.random()*25;if(s<bs){bs=s;b=[o[i],o[j]]}}return b}
function ranking(){const o=order();$('rkn').textContent=R.seed?'I started it from the tracks you told me about. Change anything.':`${o.length} tracks in order. Choosing between pairs moves them.`;if(!DU||DU.some(i=>!R.t[i.k]))DU=pair();
 $('duel').innerHTML=DU?`<h2 style="margin-top:22px">Which one rises above?</h2><div class="duel">${DU.map((i,n)=>`<button data-du="${n}">${por(i,400,260)}<b>${esc(i.t)}</b><small>${esc(sub(i))}</small></button>`).join('')}</div><div class="duel" style="margin-top:8px">${DU.map(i=>i.sp||i.yt?`<a class="btn" style="justify-content:center" data-it="${esc(i.k)}" href="${href(i)}" target="_blank" rel="noopener">${canPlay(i)?'Play':'YouTube'}</a>`:'<span></span>').join('')}</div><div class="row" style="margin-top:10px"><button data-du="x">Can’t split them</button></div>`:`<p style="margin-top:18px">${o.length<2?'Rank two tracks and I will start asking you to choose.':'You have settled every close call. Rank more tracks to go on.'}</p>`;
 $('rkl').innerHTML=o.map((i,n)=>`<li><span class="no">${n+1}</span>${por(i,200,200)}<span class="t"><button data-sh="${esc(i.k)}">${esc(i.t)}</button><small>${esc(sub(i))}</small></span>${i.sp||i.yt?pb(i):'<span></span>'}${rb(i.k)}</li>`).join('');
 const L=lov().filter(([i])=>i.v),al=Object.values(IT).filter(i=>i.kind==='boc'&&i.v&&i.tr);$('taste').innerHTML='';if(L.length<3){$('tasten').textContent='Rank three tracks to see this.';return}
 const W=L.reduce((s,x)=>s+x[1],0),me=DIM.map((_,d)=>L.reduce((s,[i,w])=>s+i.v[d]*w,0)/W),av=DIM.map((_,d)=>al.reduce((s,i)=>s+i.v[d],0)/al.length),df=me.map((x,d)=>[x-av[d],d]).sort((a,b)=>b[0]-a[0]);
 $('tasten').textContent=`Compared with their catalogue as a whole, you lean towards ${DIM[df[0][1]]} and away from ${DIM[df[5][1]]}. Yellow is you, the orange mark is their average.`;
 $('taste').innerHTML=DIM.map((n,d)=>`<div><span>${n[0].toUpperCase()+n.slice(1)}</span><i><b style="width:${me[d]*10}%"></b><u style="left:${av[d]*10}%"></u></i></div>`).join('')}
$('duel').onclick=e=>{const b=e.target.closest('[data-du]');if(!b||!DU)return;const [a,c]=DU,x=b.dataset.du,[w,l]=x==='1'?[c,a]:[a,c];if(x!=='x'&&R.s[w.k]<=R.s[l.k]){const up=order().map(i=>R.s[i.k]).filter(v=>v>R.s[l.k]);R.s[w.k]=up.length?(R.s[l.k]+Math.min(...up))/2:R.s[l.k]+8}R.d.push([a.k,c.k].sort().join('|'));DU=null;rsave();ranking()};
$('rkplay').onclick=()=>{const l=order().map(i=>i.k);if(!SOLO&&!mcp)return $('rkm').textContent='Spotify is not connected in this view.';play(l.find(k=>canPlay(IT[k])),l)};
$('rksp').hidden=SOLO;$('rksp').onclick=()=>mkpl('My ranking',order());

/* ---------- one handler for ranks, sheets and play buttons ---------- */
document.addEventListener('click',e=>{const q=x=>e.target.closest(x);let b;
 if(b=q('[data-it]')){const i=IT[b.dataset.it];if(!i)return;if(SOLO||(i.sp&&mcp)){e.preventDefault();const ls=[...(b.closest('[data-ls]')?.querySelectorAll('[data-it]')||[b])].map(x=>x.dataset.it);if($('tk').open)$('tk').close();play(i.k,b.closest('#fy')?[F1,...FL].map(x=>x[1].k):ls)}}
 else if(b=q('[data-rk]')){const k=b.dataset.rk,home=!!b.closest('#fy');rate(k,+b.dataset.n4);if(home&&R.t[k]){$('fym').textContent='';setTimeout(()=>{foryou();scrollTo({top:0,behavior:'smooth'})},420)}else if(cur==='ranking')ranking();else if(cur==='home')foryou(1)}
 else if(b=q('[data-sh]'))sheet(b.dataset.sh);
 else if(q('[data-sk]')){sk.add(F1[1].k);F1=null;foryou()}
 else if(q('[data-cl]')||e.target===$('tk'))$('tk').close()});
'''
r('\n/* ---------- shelf view ---------- */',eng+'\n/* ---------- shelf view ---------- */')
r("location.hash='tracks'}","tf='all';location.hash='tracks'}")
s=s.replace('An unofficial fan archive. It holds no audio.','An unofficial fan archive. It holds no audio. Recommendations compare six traits per track that Claude judged from what is known about the music, plus tempo and length where Spotify gives them; they are opinions, not audio analysis.')

r('<div id="stage"><div id="ysl"></div><div id="ssl"></div></div>','<div id="stage"><div id="yw"><div id="ysl"></div></div><div id="sw"><div id="ssl"></div></div></div>')
r("$('ssl').parentElement.children[0].hidden=k!=='yt';$('stage').children[1].hidden=k!=='sp';","$('yw').hidden=k!=='yt';$('sw').hidden=k!=='sp';")
r("height:200px;flex:none;background:#000}","height:200px;flex:none;background:#04171a;overflow:hidden}")
r("const ti=t=>{const o={t:","const ti=t=>{const f=SOLO&&window.FULL?.[t.k];if(f)return {t:t.t,by:t.r.title,k:t.k,yt:f[0],s:f[1],e:f[2],alt:f[3],sp:t.sp?'spotify:track:'+t.sp:null};const o={t:")
r("function fail(m){const t=token;","function fail(m){const t=token,x=Q[qi];if(on==='yt'&&x){if(x.alt){x.yt=x.alt;x.alt='';x.s=0;x.e=0;return go(qi)}if(x.sp){x.yt=null;return go(qi)}}")
r("p.loadVideoById({videoId:x.yt,","setTimeout(()=>{if(t===token&&!st&&on==='yt')$('pm').textContent='If it has not started, tap play on the video.'},4000);p.loadVideoById({videoId:x.yt,")
r("bad=0;setP(true);seen()}else if(e.data===2)","bad=0;$('pm').textContent='';setP(true);seen()}else if(e.data===2)")
r("if(SOLO){$('pb').innerHTML=","if(SOLO&&location.protocol!=='file:')setTimeout(()=>ytR().catch(()=>{}),600);\nif(SOLO){$('pb').innerHTML=")
r("const js=u=>new Promise((y,n)=>{","const slow=p=>Promise.race([p,new Promise((_,n)=>setTimeout(()=>n(Error('slow')),9000))]);\nconst js=u=>new Promise((y,n)=>{")
r("const p=await ytR();","const p=await slow(ytR());");r("const c=await spR();","const c=await slow(spR());")
r("catch{if(t===token)fail(k==='yt'?'YouTube did not load':'Spotify did not load')}","catch{if(t===token){setP(false);$('stage').hidden=true;$('pm').textContent=(k==='yt'?'YouTube':'Spotify')+' is blocked where this file is open. It needs its own web address. Use the Hexagon Sun Archive in Claude until then.'}}")
r("$('pm').textContent='';drawQ();","$('pm').textContent='';$('stage').hidden=false;drawQ();")
r("#stage>div,#stage iframe{width:100%;height:200px;border:0;display:block}","#stage>div,#stage iframe{width:100%;height:200px;border:0;display:block}#stage>#sw{height:152px}#sw iframe{width:100%!important;height:152px!important;border-radius:12px}#stage>[hidden]{display:none}")
# --- a way in, spoken guides
r("1:'Not for me'}","1:'Don’t get it yet'}")
r("H=Object.keys(R.t).filter(k=>IT[k]&&R.t[k]===1).map(k=>IT[k])","H=R.no.filter(k=>IT[k]).map(k=>IT[k])")
r("bad*.45","bad*.3")
r("esc(tell(i))}</p>`:''}<h3 style=\"margin-top:22px\">Goes with","esc(tell(i))}</p>`:''}${wayHTML(i)}<h3 style=\"margin-top:22px\">Goes with")
r("const k=b.dataset.rk,home=!!b.closest('#fy');rate(k,+b.dataset.n4);","const k=b.dataset.rk,home=!!b.closest('#fy'),n4=+b.dataset.n4,in_=!!b.closest('#tk');rate(k,n4);if(R.t[k]&&R.no.includes(k)){R.no=R.no.filter(x=>x!==k);rsave()}if(in_){sheet(k);if(R.t[k]===1)toWay()}if(n4===1&&R.t[k]===1&&!in_){if($('find').open)$('find').close();sheet(k);toWay();if(home)foryou();return}")
r("/* ---------- For you ---------- */",open('way.js').read()+"/* ---------- For you ---------- */")
r("$('pm').textContent='';setP(true);seen()}else if(e.data===2)","$('pm').textContent='';setP(true);seen();introduce()}else if(e.data===2)")
r("if(!d.isPaused&&d.position>0){bad=0;seen()}","if(!d.isPaused&&d.position>0){bad=0;seen();introduce()}")
r("qi=i;const x=Q[i],t=++token;","qi=i;const x=Q[i],t=++token;if(talking)hush();")
r("$('pc').onclick=()=>{token++;","$('pc').onclick=()=>{token++;hush();")
r('<p id="pm" class="mute sm" aria-live="polite"></p>','<p id="pm" class="mute sm" aria-live="polite"></p><div class="row" style="margin:2px 0 8px"><button id="pin" aria-pressed="false"></button></div>')
r("#tk{width:min(620px",".wy{margin-top:20px;padding:16px;border-radius:14px;background:#0b343a}.wy h3{margin:0}.wy h4{margin:14px 0 2px;font-size:16px;color:var(--sun)}.wy p{margin:0 0 6px}.wyq{margin-top:14px!important;padding-top:12px;border-top:1px solid #2c5a60}#pin[aria-pressed=true]{background:var(--sun);border-color:var(--sun);color:#22190a}#tk{width:min(620px")
r('<script src="taste.js"></script>','<script src="taste.js"></script><script src="artists.js"></script><script src="guides.js"></script>')
# --- playlists
r("grid-template-columns:repeat(4,1fr);gap:0;padding:4px 8px","grid-template-columns:repeat(5,1fr);gap:0;padding:4px 8px")
r("const VIEWS=['home',","const VIEWS=['playlists','home',")
r("const top=['home',","const top=['playlists','home',")
r("if(h==='ranking')ranking();\n","if(h==='ranking')ranking();if(h==='playlists')playlists();\n")
r('Ranking</a><a href="#dig-deep">','Ranking</a><a href="#playlists"><svg viewBox="0 0 24 24"><path d="M4 6h16M4 11h16M4 16h8M15 14.500v6l5-3z"/></svg>Playlists</a><a href="#dig-deep">')
r('<section id="v-dig-deep" data-v hidden>','<section id="v-playlists" data-v hidden><div class="w sec"><h1 style="font-size:clamp(34px,7vw,52px)">Playlists</h1><p class="lede" id="mxi"></p><div id="mx"></div></div><div class="w sec"><h2>Ready-made on YouTube Music</h2><p class="lede">Collections other people keep. Open one and save it to your library.</p><div class="lib" id="mxr"></div></div></section><section id="v-dig-deep" data-v hidden>')
r("addEventListener('hashchange',route);","""const YM='https://music.youtube.com/playlist?list=',mxl=x=>x.l?YM+x.l:'https://www.youtube.com/watch_videos?video_ids='+x.t.map(t=>t[2]).join(',');
function playlists(){if(playlists.d)return;playlists.d=1;const any=window.MIXES.some(x=>x.l);$('mxi').textContent=(SOLO?'Play them here. ':'')+(any?'For the car or a locked phone, open them in YouTube Music.':'');
 $('mx').innerHTML=window.MIXES.map((x,i)=>`<div class="mx"><h2>${esc(x.n)}</h2><p>${esc(x.d)} <span class="mute">${x.t.length} tracks.</span></p><div class="row">${SOLO?`<button class="go" data-mx="${i}">Play</button>`:''}<a class="btn${SOLO?'':' go'}" data-out href="${mxl(x)}" target="_blank" rel="noopener">${x.l?'YouTube Music':'Open on YouTube'}</a><button data-mt="${i}" aria-expanded="false">Tracks</button></div><ol hidden>${x.t.map((t,n)=>`<li>${SOLO?`<button data-mx="${i}" data-n="${n}">${esc(t[0])}</button>`:esc(t[0])}${t[1]==='Boards of Canada'?'':` <span class="mute">${esc(t[1])}</span>`}</li>`).join('')}</ol></div>`).join('');
 $('mxr').innerHTML=window.READY.map(x=>`<a data-out href="${YM+x[2]}" target="_blank" rel="noopener"><b>${esc(x[0])}</b><span>${esc(x[1])}</span></a>`).join('')}
$('v-playlists').onclick=e=>{let b;if(b=e.target.closest('[data-mt]')){const o=b.closest('.mx').querySelector('ol');o.hidden=!o.hidden;b.setAttribute('aria-expanded',!o.hidden)}else if(b=e.target.closest('[data-mx]')){const l=window.MIXES[b.dataset.mx].t.map(t=>{const i=IT[t[4]]||(t[4]==='f:Kgf0ktARe-w'?IT['r35tt-1996::12']:null)||Object.values(IT).find(x=>x.kind==='other'&&tn(x.t)===tn(t[0])&&x.by.includes(t[1]));return {t:t[0],by:t[1],yt:t[2],s:0,alt:t[3],ik:i?.k,k:i?.tr?.k,sp:i?.sp?'spotify:track:'+i.sp:null}});load(l,+(b.dataset.n||0))}};
addEventListener('hashchange',route);""")
r("if(a.dataset.it)return;const h=a.href;","if(a.dataset.it||a.dataset.out!==undefined)return;const h=a.href;")
r(".lib{display:grid",".mx{padding:20px 0;border-top:1px solid var(--line)}.mx h2{margin:0;font-size:26px}.mx p{margin:2px 0 12px}.mx ol{margin:12px 0 0;padding-left:28px}.mx li{padding:3px 0}.mx li button{border:0;padding:4px 0;min-height:0;background:none;text-align:left}#mx{margin-top:18px}.lib{display:grid")
r('<script src="guides.js"></script>','<script src="guides.js"></script><script src="mixes.js"></script>')
# --- play in the YouTube Music app
r("const href=i=>i.sp?","const href=i=>SOLO&&PM==='app'?ymu(qo(i))||('https://open.spotify.com/track/'+i.sp):i.sp?")
r("let Q=[],qi=-1,","let PM='app';try{PM=localStorage.getItem('hexagon-sun-play')||'app'}catch{}\nconst ymu=x=>x.yt?(x.s?`https://www.youtube.com/watch?v=${x.yt}&t=${x.s}s`:'https://music.youtube.com/watch?v='+x.yt):'';\nfunction toApp(l,i){l=l.slice(i).filter(x=>x.yt);if(!l.length)return false;const u=l.length<2?ymu(l[0]):'https://www.youtube.com/watch_videos?video_ids='+[...new Set(l.map(x=>x.yt))].slice(0,50).join(',');const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.dataset.out='';document.body.append(a);a.click();a.remove();return true}\nlet Q=[],qi=-1,")
r("l=l.filter(x=>x.yt||x.sp);if(!l.length)return;Q=l;","l=l.filter(x=>x.yt||x.sp);if(!l.length)return;if(PM==='app'&&toApp(l,i))return;Q=l;")
r("load(l.map(ti),l.indexOf(t))};","PM==='app'?load([ti(t)],0):load(l.map(ti),l.indexOf(t))};")
r("const i=IT[b.dataset.it];if(!i)return;if(SOLO","const i=IT[b.dataset.it];if(!i)return;if(SOLO&&PM==='app'){const u=ymu(qo(i));if(u)b.href=u;if(i.tr&&!has(i.k,'h'))tog(i.k,'h');return}if(SOLO")
r("mxl=x=>x.l?YM+x.l:","mxl=x=>x.l?YM+x.l:")
r("function playlists(){if(playlists.d)return;playlists.d=1;const any=window.MIXES.some(x=>x.l);$('mxi').textContent=(SOLO?'Play them here. ':'')+(any?'For the car or a locked phone, open them in YouTube Music.':'');","function playlists(){const app=!SOLO||PM==='app';$('mxi').innerHTML='Eight full playlists on YouTube Music. With Premium they keep playing when your phone is locked.'+(SOLO?`<span class=\"row\" style=\"margin-top:12px\" role=\"group\" aria-label=\"Where to play\"><button data-pm=\"app\" aria-pressed=\"${app}\">Play in YouTube Music</button><button data-pm=\"page\" aria-pressed=\"${!app}\">Play in this page</button></span>`:'');")
r("${SOLO?`<button class=\"go\" data-mx=\"${i}\">Play</button>`:''}<a class=\"btn${SOLO?'':' go'}\"","${app?'':`<button class=\"go\" data-mx=\"${i}\">Play</button>`}<a class=\"btn${app?' go':''}\"")
r("<li>${SOLO?`<button data-mx=\"${i}\" data-n=\"${n}\">${esc(t[0])}</button>`:esc(t[0])}","<li>${app?`<a data-out href=\"https://music.youtube.com/watch?v=${t[2]}\" target=\"_blank\" rel=\"noopener\">${esc(t[0])}</a>`:`<button data-mx=\"${i}\" data-n=\"${n}\">${esc(t[0])}</button>`}")
r("$('v-playlists').onclick=e=>{let b;","$('v-playlists').onclick=e=>{let b;if(b=e.target.closest('[data-pm]')){PM=b.dataset.pm;try{localStorage.setItem('hexagon-sun-play',PM)}catch{}if(PM==='app'&&!$('pl').hidden)$('pc').click();return playlists()}")
r(".mx li button{",".mx li a{color:inherit}.mx li button{")
# --- obscure mixes
r('<p class="lede" id="mxi"></p><div id="mx"></div></div>','<p class="lede">Start with the obscure ones. Each is a single long recording, so it keeps going by itself.</p><div id="rrf"></div><div class="lib" id="rr"></div></div><div class="w sec"><h2>Rare playlists</h2><p class="lede">Tapes, bootlegs and rumours, collected by fans. Not everything in the last two is real.</p><div class="lib" id="rrp"></div></div><div class="w sec"><h2>Made for this archive</h2><p class="lede" id="mxi"></p><div id="mx"></div></div>')
r('<div class="fy" id="fy"></div>','<div class="fy" id="fy"></div><div class="w sec"><h2>Go obscure</h2><p class="lede">Long mixes of tapes, leaks and lost tracks.</p><div id="rrh"></div><p style="margin-top:14px"><a href="#playlists">All obscure mixes and playlists</a></p></div>')
r(".mx{padding:20px 0;",".rf{display:block;padding:22px;margin-top:18px;background:var(--sun);color:var(--deep);text-decoration:none}.rf b{display:block;font-size:30px;line-height:1.1;font-weight:600}.rf span{display:block;margin-top:8px}.rf i{display:inline-block;margin-top:16px;padding:11px 20px;background:var(--deep);color:var(--ink);font-style:normal;font-weight:600;border-radius:99px}.mx{padding:20px 0;")
r("function playlists(){","""const rva=i=>`href="https://music.youtube.com/watch?v=${window.RARE[i][4]}" data-out data-rv="${i}" target="_blank" rel="noopener"`,
rfc=()=>{const x=window.RARE[0];return `<a class="rf" ${rva(0)}><b>${esc(x[0])}</b><span>${esc(x[3])}</span><span>${esc(x[2])}, by ${esc(x[1])}</span><i>Play</i></a>`},
rvl=(a,b)=>window.RARE.slice(a,b).map((x,i)=>`<a ${rva(i+a)}><b>${esc(x[0])}</b><span>${esc(x[3])} ${esc(x[2])}, by ${esc(x[1])}.</span></a>`).join('');
$('rrf').innerHTML=rfc();$('rr').innerHTML=rvl(1);$('rrh').innerHTML=rfc()+`<div class="lib">${rvl(1,3)}</div>`;
$('rrp').innerHTML=window.RAREP.map(x=>`<a data-out href="${YM+x[3]}" target="_blank" rel="noopener"><b>${esc(x[0])}</b><span>${esc(x[2])} By ${esc(x[1])}.</span></a>`).join('');
document.addEventListener('click',e=>{const b=e.target.closest('[data-rv]');if(!b||!SOLO||PM==='app')return;e.preventDefault();const x=window.RARE[b.dataset.rv];load([{t:x[0],by:x[1],yt:x[4],s:0,alt:''}],0)});
function playlists(){""")
# --- artists beyond, and a first visit
r("const VIEWS=['playlists',","const VIEWS=['artists','playlists',")
r("const top=['playlists',","const top=['artists','playlists',")
r("on=a.hash==='#'+(top?h:'library')","on=a.hash==='#'+(top?h:'library')")
r("if(h==='playlists')playlists();","if(h==='playlists')playlists();if(h==='artists')artists();")
r("if(cur==='ranking')ranking();mk()}\nfunction rsave","if(cur==='ranking')ranking();if(cur==='artists')artists();mk()}\nfunction rsave")
r("sp:o.id,kind:'other'","sp:o.id,yt:o.yt,kind:'other'")
r("{yt:i.yt,s:i.s,sp:i.yt?null:'spotify:track:'+i.sp}","{yt:i.yt,s:i.s,sp:i.sp?'spotify:track:'+i.sp:null}")
r("ymu(qo(i))||('https://open.spotify.com/track/'+i.sp)","ymu(qo(i))||'https://music.youtube.com/search?q='+encodeURIComponent(i.by+' '+i.t)")
r('<div class="w sec"><h2>Go obscure</h2>','<div class="w sec"><h2>Go obscure</h2>')
r('<section id="v-playlists" data-v hidden>','<section id="v-artists" data-v hidden><div class="w sec"><h1 style="font-size:clamp(34px,7vw,52px)">What’s next</h1><p class="lede" id="arn"></p></div><div id="arl"></div><div class="w sec"><h2>After that</h2><p class="lede">Seefeel, Bola, Plaid and Global Communication are next in line.</p></div></section><section id="v-playlists" data-v hidden>')
r("const rva=i=>","""const arI=n=>Object.values(IT).filter(i=>i.kind==='other'&&i.by===n);
const arS=n=>{const L=lov(),T=arI(n).map((i,x)=>{const b=L.filter(([l])=>l.kind!=='other').map(([l,w])=>[w*sim(l,i),l]).sort((a,b)=>b[0]-a[0])[0];return [b?b[0]:-x/99,i,b?.[1]]});return T.sort((a,b)=>b[0]-a[0])};
const arw=(i,l,s)=>l&&s>=.2?why(i,l):(l?'Further out. ':'')+tell(i);
function artists(){$('arn').textContent='An early look at how other artists could join the archive. '+(lov().length?'Each list starts with the track closest to what you rank highly.':'Rank a few Boards of Canada tracks first, and each list will start with your closest match.');
 $('arl').innerHTML=window.ARTISTS.map((a,n)=>`<div class="w sec ar" id="ar${n}"><h2 tabindex="-1">${esc(a[0])}</h2><p class="lede">${esc(a[1])}</p><div class="row" style="margin-top:12px"><button class="go" data-ap="${n}">Play these</button>${a[3]?`<a class="btn" data-out href="${a[3]}" target="_blank" rel="noopener">${/^His/.test(a[2])?esc(a[2]):'Album: '+esc(a[2])}</a>`:''}</div><ul class="tl" data-ls style="margin-top:12px">${arS(a[0]).map(x=>rowI(x[1],x[1].rel+'. '+arw(x[1],x[2],x[0]))).join('')}</ul></div>`).join('')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-ap]');if(b){const l=arS(window.ARTISTS[b.dataset.ap][0]).map(x=>x[1].k).filter(k=>IT[k].yt||!SOLO);if(!SOLO&&!mcp){b.textContent='Spotify is not connected here';return}play(l[0],l)}});
/* first visit */
const ST=['mhtrtc-1998::10','campfire-headphase-2005::5','mhtrtc-1998::13','geogaddi-2002::2','hi-scores-1996::6','tomorrows-harvest-2013::2','iabpoitc-2000::3','geogaddi-2002::10'];
let sd=0;
function starter(){$('fy').innerHTML=`<div class="fyb" style="grid-column:1/-1"><h2>What do you already love?</h2><p class="why">Pick any you know. One is enough. Everything else here is chosen from that.</p><ul class="tl stl">${ST.filter(k=>IT[k]).map(k=>{const i=IT[k];return `<li style="grid-template-columns:44px minmax(0,1fr) auto">${pb(i)}<span class="t"><b style="font-weight:600">${esc(i.t)}</b><small>${esc(i.rel)}</small></span><button data-st="${k}" aria-pressed="${!!R.t[k]}">${R.t[k]?'Loved':'Love it'}</button></li>`}).join('')}</ul><div class="row" style="margin-top:16px"><button class="go" data-sg ${Object.keys(R.t).length?'':'disabled'}>Show my picks</button><button data-sn>New to them? Play twelve</button><button data-sm>Borrow the maker’s ranking</button></div></div>`;$('fyl').innerHTML='';$('fyn').textContent='Your picks will appear here.';$('fyall').hidden=$('fysp').hidden=true}
document.addEventListener('click',e=>{const q=x=>e.target.closest(x);let b;if(b=q('[data-st]')){sd=1;rate(b.dataset.st,3);starter()}else if(q('[data-sg]')){sd=0;foryou();scrollTo({top:0,behavior:'smooth'})}else if(q('[data-sn]'))load(PATHS[0][2].map(ti),0);else if(q('[data-sm]')){for(const [k,t] of Object.entries(SEED)){R.t[k]=t;R.s[k]=BASE[t]-Object.keys(R.t).length}sd=0;rsave();foryou();scrollTo({top:0,behavior:'smooth'})}});
const rva=i=>""")
r("all:['Everything',i=>canPlay(i)]","all:['Everything',i=>i.kind!=='other'&&canPlay(i)]")
r('</svg>Library</a></div></nav>','</svg>Library</a><a href="#artists"><svg viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6"/></svg>Next</a></div></nav>')
s=s.replace('repeat(5,','repeat(6,',1) if s.count('repeat(5,')==1 else (_ for _ in ()).throw(AssertionError(s.count('repeat(5,')))
r("`${o.length} tracks in order. Choosing between pairs moves them.`","(o.length?`${o.length} tracks in order. Choosing between pairs moves them.`:'Nothing here yet. Pick a track you love on For you and it starts from there.')")
r("#mx{margin-top:18px}","#mx{margin-top:18px}.stl [aria-pressed=true]{background:var(--sun);border-color:var(--sun);color:#22190a}button:disabled{opacity:.45}")
r("if(had)adopt0(had);else for(","let back=!SOLO;try{back=back||Object.keys(localStorage).some(k=>k.startsWith('hexagon-sun'))}catch{}\nif(had)adopt0(had);else if(!back)R.seed=false;else for(")
r("function foryou(keep){","function foryou(keep){if(!Object.keys(R.t).length||sd)return starter();")
# --- simplify: three tabs
def cut(a,b,new):
  global s
  assert s.count(a)==1,(s.count(a),a[:60]);i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
H1='<h1 class="h1">'
NAV=lambda h,p,t:f'<a href="#{h}"><svg viewBox="0 0 24 24">{p}</svg>{t}</a>'
cut('<div class="w" id="nav">','</nav>','<div class="w" id="nav">'+NAV('home','<path d="M12 2.500l8.300 4.800v9.400L12 21.500l-8.300-4.800V7.300z"/><circle cx="12" cy="12" r="3.200"/>','Listen')+NAV('playlists','<path d="M4 6h16M4 11h16M4 16h8M15 14.500v6l5-3z"/>','Playlists')+NAV('library','<circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21"/>','Explore')+'</div>')
s=s.replace('repeat(6,','repeat(3,',1)
# Listen
cut('<section id="v-home" data-v>','<section id="v-ranking"',"""<section id="v-home" data-v><div class="fy" id="fy"></div>
<div class="w sec tight" id="upn"><div class="hd"><h2>Up next</h2><button id="fyall">Play all</button></div><p class="mute sm" id="fym" aria-live="polite"></p><ul class="tl" id="fyl" data-ls></ul><button class="tx" id="fymore">Show more</button>
<details class="opt"><summary>Change the mix</summary><div class="scroll" id="lanes" role="group" aria-label="Where to look"></div><div class="dial"><label><span>Close to home</span><span>Further out</span><input type="range" id="dfar" min="0" max="1" step=".05" aria-label="How far to look"></label><label><span>Accessible</span><span>Obscure</span><input type="range" id="dobs" min="0" max="1" step=".05" aria-label="Accessible to obscure"></label></div><button id="fysp">Find more artists on Spotify</button></details></div>
<div class="w sec tight"><div class="go2"><a href="#ranking"><b>Your ranking</b><span id="fyn"></span></a><a id="rrh"></a></div></div></section>
""")
r('<h1 style="font-size:clamp(34px,7vw,52px)">Your ranking</h1>',H1+'Your ranking</h1>')
r('<h1 style="font-size:clamp(34px,7vw,52px)">What’s next</h1>',H1+'Other artists</h1>')
# Playlists
cut('<section id="v-playlists" data-v hidden>','<section id="v-dig-deep"','<section id="v-playlists" data-v hidden><div class="w sec tight">'+H1+"""Playlists</h1><div class="seg" id="sg" role="group" aria-label="Which playlists"><button data-seg="0">Playlists</button><button data-seg="1">Rare mixes</button><button data-seg="2">Fan-made</button></div>
<div data-sp="0"><div id="mx"></div></div>
<div data-sp="1" hidden><p class="lede">Tapes, leaks and lost tracks. Each is one long recording that keeps going by itself.</p><div class="go2" id="rr"></div></div>
<div data-sp="2" hidden><p class="lede">Kept by other people. Rumoured and Unconfirmed include fakes.</p><div class="go2" id="rrp"></div></div>
<p class="mute sm" id="mxi" style="margin-top:26px"></p></div></section>""")
# Explore
cut('<section id="v-library" data-v hidden>','<section id="v-records"','<section id="v-library" data-v hidden><div class="w sec tight">'+H1+"""Explore</h1><form class="find" id="hfind" style="margin-top:14px;max-width:none"><input type="search" id="hq" placeholder="Search any track or record" aria-label="Search any track or record" autocomplete="off"></form><div id="hr" aria-live="polite"></div>
<div id="hx"><div class="strip" id="h-albums"></div>
<div class="go2"><a href="#records"><b>All records</b></a><a href="#dig-deep"><b>Rare finds</b><span>Tapes, live recordings and oddities, by depth</span></a><a href="#artists"><b>Other artists</b><span>Autechre, Aphex Twin, Susumu Yokota. Preview</span></a><a href="#shelf"><b>Saved</b></a></div>
<details class="opt"><summary>More</summary><div class="go2"><a href="#ways"><b>Guided sequences</b></a><a href="#tracks"><b>Every track, as a list</b></a><a href="#versions"><b>Versions</b><span>One tune across releases</span></a><a href="#decoder"><b>Voices and codes</b></a><a href="#history"><b>History</b></a><a href="#tape-room"><b>Tape room</b><span>A synthesiser to play with</span></a></div></details></div></div></section>
<section id="v-ways" data-v hidden><div class="w sec tight">"""+H1+"""Guided sequences</h1><div class="paths" id="paths"></div><div class="row" style="margin-top:30px"><button id="rnd">Surprise me</button><span class="mute sm num" id="tot"></span></div></div></section>

""")
cut('<footer style="background:var(--deep)">','</footer>','<footer><div class="w sm mute" style="padding-block:20px 28px"><p style="max-width:75ch">An unofficial fan archive. It holds no audio; music plays from YouTube, SoundCloud and Spotify. Tapes and rarities are fan uploads. Checked December 2026 against Wikipedia, bocpages.org, NTS and rareboc.org. Collectors disagree about the pre-1995 releases.</p></div>')
r("#card{flex:1 0 100%}",""".h1{font-size:clamp(32px,6vw,46px)}.tight{padding-block:22px 10px}.hd{display:flex;justify-content:space-between;align-items:center;gap:12px}.hd h2{font-size:26px}#fyl{margin-top:8px}
.tx{border:0;background:none;color:var(--sun);padding-inline:0}.opt{margin-top:10px;border-top:1px solid var(--line)}.opt summary{cursor:pointer;padding:14px 0;font-weight:500}.opt[open]{padding-bottom:12px}
.go2{border-bottom:1px solid var(--line)}.go2>a{display:grid;grid-template-columns:minmax(0,1fr) 20px;align-items:center;column-gap:12px;padding:12px 0;border-top:1px solid var(--line);color:inherit;text-decoration:none;min-height:58px}.go2 b{font-weight:600;font-size:18px;line-height:1.25}.go2 span{grid-column:1;color:var(--mute);font-size:15px;line-height:1.35}.go2>a::after{content:"";grid-column:2;grid-row:1/span 2;width:9px;height:9px;border:solid var(--mute);border-width:2px 2px 0 0;transform:rotate(45deg)}.go2>a.pl::after{width:0;height:0;border:solid transparent;border-width:8px 0 8px 13px;border-left-color:var(--sun);transform:none}.opt .go2{border:0}#hx>.opt{border:0;margin-top:0}
.seg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:16px 0 6px;background:var(--deep);border-radius:24px;padding:4px;max-width:520px}.seg button{border:0;background:none;border-radius:20px;justify-content:center;padding:0 6px;min-height:42px}.seg [aria-pressed=true]{background:var(--ink);color:#14282b}
.pr{border-top:1px solid var(--line)}.pr:last-child{border-bottom:1px solid var(--line)}.pr>div{display:grid;grid-template-columns:minmax(0,1fr) 48px;align-items:center}.pr .pm{display:grid;grid-template-columns:44px minmax(0,1fr);gap:0 12px;align-items:center;text-align:left;border:0;background:none;color:inherit;text-decoration:none;padding:13px 0;border-radius:0;width:100%;font:inherit;line-height:1.35}.pr .pm svg{width:44px;height:44px;padding:13px 12px 13px 14px;border-radius:50%;background:var(--sun);fill:#22190a}.pr b{display:block;font-weight:600;font-size:19px}.pr small{font-size:15px;color:var(--mute);display:block}.pr .ch{border:0;background:none;padding:0;justify-content:center;min-height:48px}.pr .ch svg{width:20px;height:20px;fill:none;stroke:var(--mute);stroke-width:2;transition:transform .15s}.pr .ch[aria-expanded=true] svg{transform:rotate(180deg)}.pr ol{margin:0 0 14px 56px;padding-left:20px}.pr li{padding:5px 0}.pr li a{color:inherit}.pr li button{border:0;padding:2px 0;min-height:0;background:none;text-align:left}
.strip{display:flex;gap:12px;overflow-x:auto;scrollbar-width:none;margin:20px calc(-1*max(16px,4vw)) 18px;padding-inline:max(16px,4vw)}.strip a{flex:0 0 132px;color:inherit;text-decoration:none}.strip svg{display:block;width:100%;height:auto;border-radius:4px}.strip b{display:block;font-weight:600;line-height:1.2;margin-top:8px}.strip span{font-size:14px;color:var(--mute)}
#v-ways .paths p{color:var(--mute)}#v-ways .paths button{border-color:var(--line);color:var(--ink)}#v-ways .paths .go{background:var(--sun);border-color:var(--sun);color:#22190a}
.fyb .ttl{border:0;background:none;padding:0;color:inherit;font:inherit;text-align:left;line-height:inherit;min-height:0;letter-spacing:inherit}.fyb .rk0{margin:16px 0 0;font-size:15px;color:var(--mute)}.fyb .r4{margin-top:8px}@media(max-width:760px){.fy>svg{height:170px}.fyb{padding-block:16px 20px}.fyb .why{margin:8px 0 14px}}
#card{flex:1 0 100%}""")
# routes
r("const VIEWS=['artists',","const VIEWS=['ways','artists',")
cut("{const top=[","if(h==='home')foryou();","""{const top=['playlists','home','library'].includes(h)&&!r,own=h==='ranking'?'home':'library';for(const a of $('nav').children){const on=a.hash==='#'+(top?h:own);on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')}$('back').hidden=top;$('back').hash=r?'#records':'#'+own;$('back').querySelector('span').textContent=r?'All records':own==='home'?'Listen':'Explore'}if(h==='library'){$('hq').value='';hs()}""")
# search as you type
r("$('hfind').onsubmit=e=>{e.preventDefault();$('tq').value=$('hq').value;tf='all';tf='all';location.hash='tracks'};","$('hfind').onsubmit=e=>{e.preventDefault();$('hq').blur()};$('hq').oninput=()=>hs();")
r("function artists(){","""function hs(){const v=$('hq').value.trim().toLowerCase();$('hx').hidden=!!v;if(!v)return $('hr').innerHTML='';const n=x=>String(x).toLowerCase().replace(/[’']/g,''),w=n(v);
 const rs=REL.filter(x=>n(x.title).includes(w)||String(x.year)===w).slice(0,4),seen=new Set(),ts=Object.values(IT).filter(i=>(i.sp||i.yt)&&(n(i.t).includes(w)||n(i.by).includes(w)&&i.kind==='other')).sort((a,b)=>(n(b.t).startsWith(w)-n(a.t).startsWith(w))||(a.kind==='tape')-(b.kind==='tape')).filter(i=>{const k=tk(i)+sub(i);return !seen.has(k)&&seen.add(k)}).slice(0,25);
 $('hr').innerHTML=(rs.length?`<div class="go2" style="margin-top:14px">${rs.map(x=>`<a href="#${x.id}"><b>${esc(x.title)}</b><span>${x.year}, ${x.tracks.length} tracks</span></a>`).join('')}</div>`:'')+(ts.length?`<ul class="tl" data-ls style="margin-top:14px">${ts.map(i=>rowI(i,sub(i))).join('')}</ul>`:rs.length?'':'<p class="mute" style="margin-top:18px">Nothing found. Try part of a title.</p>')}
function artists(){""")
cut("$('arn').textContent=",";\n","$('arn').textContent='A preview. '+(lov().length?'Each list starts with the track closest to what you love.':'Pick a track you love on Listen first, and each list will start with your closest match.')")
r("rowI(x[1],x[1].rel+'. '+arw(x[1],x[2],x[0]))","rowI(x[1],x[1].rel)")
r("""<p class="lede">Seefeel, Bola, Plaid and Global Communication are next in line.</p>""","""<p class="lede">Seefeel, Bola, Plaid and Global Communication.</p>""")
# rare rows and links
cut("rfc=()=>","rvl=","")
r("`<a ${rva(i+a)}><b>${esc(x[0])}</b><span>${esc(x[3])} ${esc(x[2])}, by ${esc(x[1])}.</span></a>`","`<a class=\"pl\" ${rva(i+a)}><b>${esc(x[0])}</b><span>${esc(x[2])}. ${esc(x[3])}</span></a>`")
cut("$('rrf').innerHTML=","$('rrp').innerHTML=","""$('rr').innerHTML=rvl(0);{const a=$('rrh'),x=window.RARE[0];a.href='https://music.youtube.com/watch?v='+x[4];a.dataset.out='';a.dataset.rv=0;a.target='_blank';a.rel='noopener';a.className='pl';a.innerHTML=`<b>Play an hour of rarities</b><span>${esc(x[0])}, 32 pieces in one mix</span>`}
""")
r("$('rrp').innerHTML=window.RAREP.map(x=>`<a data-out href=\"${YM+x[3]}\" target=\"_blank\" rel=\"noopener\"><b>${esc(x[0])}</b><span>${esc(x[2])} By ${esc(x[1])}.</span></a>`).join('');","$('rrp').innerHTML=[...window.RAREP.map(x=>[x[0],x[2],x[3]]),...window.READY].map(x=>`<a class=\"pl\" data-out href=\"${YM+x[2]}\" target=\"_blank\" rel=\"noopener\"><b>${esc(x[0])}</b><span>${esc(x[1])}</span></a>`).join('');")
cut("function playlists(){","$('v-playlists').onclick=","""let sgn=0;
function playlists(){const app=!SOLO||PM==='app',pi=I.play;for(const b of $('sg').children)b.setAttribute('aria-pressed',+b.dataset.seg===sgn);for(const d of document.querySelectorAll('[data-sp]'))d.hidden=+d.dataset.sp!==sgn;
 $('mxi').innerHTML=SOLO?(app?'Plays in YouTube Music. <button class="tx" data-pm="page">Play in this page instead</button>':'Plays in this page. <button class="tx" data-pm="app">Use YouTube Music instead</button>'):'Opens in YouTube Music.';
 $('mx').innerHTML=window.MIXES.map((x,i)=>{const n=`${pi}<span><b>${esc(x.n)}</b><small>${x.t.length} tracks. ${esc(x.d)}</small></span>`;return `<div class="pr"><div>${app?`<a class="pm" data-out href="${mxl(x)}" target="_blank" rel="noopener">${n}</a>`:`<button class="pm" data-mx="${i}">${n}</button>`}<button class="ch" data-mt="${i}" aria-expanded="false" aria-label="Tracks in ${esc(x.n)}"><svg viewBox="0 0 24 24"><path d="M5 9l7 7 7-7"/></svg></button></div><ol hidden>${x.t.map((t,n)=>`<li>${app?`<a data-out href="https://music.youtube.com/watch?v=${t[2]}" target="_blank" rel="noopener">${esc(t[0])}</a>`:`<button data-mx="${i}" data-n="${n}">${esc(t[0])}</button>`}${t[1]==='Boards of Canada'?'':` <span class="mute">${esc(t[1])}</span>`}</li>`).join('')}</ol></div>`}).join('')}
""")
r("$('v-playlists').onclick=e=>{let b;","$('v-playlists').onclick=e=>{let b;if(b=e.target.closest('[data-seg]')){sgn=+b.dataset.seg;return playlists()}")
r("b.closest('.mx').querySelector('ol')","b.closest('.pr').querySelector('ol')")
# Listen
r("<h2>${esc(F1[1].t)}</h2>","<h2><button class=\"ttl\" data-sh=\"${esc(F1[1].k)}\">${esc(F1[1].t)}</button></h2>")
r("<button data-sk>Another</button><button data-sh=\"${esc(F1[1].k)}\">More</button></div>${r4(F1[1].k)}","<button data-sk>Skip</button><button data-sh=\"${esc(F1[1].k)}\">About</button></div>${r4(F1[1].k)}")
r("$('fyl').innerHTML=FL.map(x=>rowI(x[1],sub(x[1])+'. '+why(x[1],x[2]))).join('');","$('upn').hidden=false;$('fyl').innerHTML=FL.slice(0,fmore?12:5).map(x=>rowI(x[1],sub(x[1]))).join('');$('fymore').hidden=fmore||FL.length<6;")
cut("$('fyn').textContent=R.seed?",";$('fysp').hidden=SOLO","$('fyn').textContent=`${order().length} ${order().length===1?'track':'tracks'}. Compare two at a time to sharpen it`")
r("let F1=null,FL=[];","let F1=null,FL=[],fmore=false;$('fymore').onclick=()=>{fmore=true;foryou(1)};")
r("$('fyl').innerHTML='';$('fyn').textContent='Your picks will appear here.';$('fyall').hidden=$('fysp').hidden=true}","$('upn').hidden=true;$('fyn').textContent='Empty until you pick a track'}")
r("<button data-sn>New to them? Play twelve</button><button data-sm>Borrow the maker’s ranking</button>","<button data-sn>I’m new, play twelve</button><button class=\"tx\" data-sm>Borrow the maker’s ranking</button>")
r("Pick any you know. One is enough. Everything else here is chosen from that.","Tap one or more and I’ll find what to play next.")
r("R.seed?'I started it from the tracks you told me about. Change anything.':","")
r("`${o.length} tracks in order.","`${o.length} ${o.length===1?'track':'tracks'} in order.")
r("Pick a track you love on For you and it starts from there.","Pick a track you love on Listen and it starts from there.")
# --- a landing page that says what to do
r('<section id="v-home" data-v><div class="fy" id="fy"></div>','<section id="v-home" data-v><div class="w top"><p class="wm">Hexagon Sun</p><h1 class="h1" id="hh"></h1><p class="lede" id="hl"></p><div id="hc"></div></div><div class="fy" id="fy"></div>')
r(".h1{font-size:clamp(32px,6vw,46px)}",""".top{padding-block:18px 20px}.wm{color:var(--sun);font-weight:600;margin-bottom:6px}.top .lede{margin-top:6px}.big{display:grid;grid-template-columns:56px minmax(0,1fr);gap:0 14px;align-items:center;width:100%;max-width:560px;margin-top:18px;padding:12px;border:0;border-radius:14px;background:var(--sun);color:#22190a;text-decoration:none;text-align:left;font:inherit;line-height:1.3}.big svg{width:56px;height:56px;padding:17px 15px 17px 19px;border-radius:50%;background:#22190a;fill:var(--sun)}.big b{display:block;font-size:21px;font-weight:600}.big span span{font-size:15px}.stb{position:sticky;bottom:calc(66px + env(safe-area-inset-bottom,0px));padding:10px 0;z-index:3}.stb button{width:100%;max-width:560px;justify-content:center;min-height:52px;font-size:18px;box-shadow:0 0 0 8px var(--deep)}.fyb .ask{margin-top:18px;font-weight:500}
.h1{font-size:clamp(30px,6vw,46px)}""")
r("@media(max-width:760px){.fy>svg{height:170px}","@media(max-width:760px){.fy>svg{height:130px}")
i=s.index("function starter(){");j=s.index("\ndocument.addEventListener('click'",i)
s=s[:i]+"""function starter(){const n=Object.keys(R.t).length,mx=window.MIXES[0],app=!SOLO||PM==='app',big=`${I.play}<span><b>Just press play</b><span>${mx.t.length} tracks to start with${app?', in YouTube Music':''}</span></span>`;
 $('hh').textContent='Find your next Boards of Canada track';$('hl').textContent='Start with a playlist, or tell me what you love and I’ll pick for you.';
 $('hc').innerHTML=app?`<a class="big" data-out href="${mxl(mx)}" target="_blank" rel="noopener">${big}</a>`:`<button class="big" data-sn>${big}</button>`;
 $('fy').innerHTML=`<div class="fyb" style="grid-column:1/-1"><h2 style="font-size:26px">Or get picks made for you</h2><p class="why">Tap <b>Love it</b> on any you already know. One is enough.</p><ul class="tl stl">${ST.filter(k=>IT[k]).slice(0,6).map(k=>{const i=IT[k];return `<li style="grid-template-columns:44px minmax(0,1fr) auto">${pb(i)}<span class="t"><b style="font-weight:600">${esc(i.t)}</b><small>${esc(i.rel)}</small></span><button data-st="${k}" aria-pressed="${!!R.t[k]}">${R.t[k]?'Loved':'Love it'}</button></li>`}).join('')}</ul>${n?`<div class="stb"><button class="go" data-sg>Show my picks</button></div>`:''}<button class="tx" data-sm style="margin-top:10px">Or borrow the maker’s taste</button></div>`;$('fyl').innerHTML='';$('upn').hidden=true;$('fyn').textContent='Empty until you pick a track'}"""+s[j:]
r("$('fy').innerHTML=F1?`","$('hh').textContent=hm||'Here’s your next track';$('hl').textContent='Play it, then say what you think. Each answer makes the next pick better.';$('hc').innerHTML='';$('fy').innerHTML=F1?`")
r("let F1=null,FL=[],fmore=false;","""let F1=null,FL=[],fmore=false,hm='';
const whyH=(i,l)=>{const w=shared(i,l).map(x=>x==='nothing cosy'?'a cold edge':x),v=R.t[l.k]>2?'love':'like';return `Picked because you ${v} ${l.t}.`+(w.length?` Both have ${andl(w)}.`:'')};""")
r("${esc(why(F1[1],F1[2]))}</p><div class=\"row\">","${esc(whyH(F1[1],F1[2]))}</p><div class=\"row\">")
r("<button data-sk>Skip</button><button data-sh=\"${esc(F1[1].k)}\">About</button></div>${r4(F1[1].k)}","<button data-sk>Skip</button><button class=\"tx\" style=\"padding-inline:8px\" data-sh=\"${esc(F1[1].k)}\">About it</button></div><p class=\"ask\">What did you think?</p>${r4(F1[1].k)}")
r("$('fym').textContent='';setTimeout(()=>{foryou();scrollTo({top:0,behavior:'smooth'})},420)","setTimeout(()=>{hm='Saved. Try this next';foryou();hm='';scrollTo({top:0,behavior:'smooth'})},420)")
exec(open('uipatch.py').read())
open('site/index.html','w').write(s)
# standalone build
h=s
sc=''.join('<script>'+open('site/'+f).read().replace('</','<\\/')+'</script>\n' for f in('data.js','finds.js','taste.js','artists.js','full.js','guides.js','mixes.js','packs.js'))
t='<script src="data.js"></script><script src="finds.js"></script><script src="taste.js"></script><script src="artists.js"></script><script src="guides.js"></script><script src="mixes.js"></script><script src="packs.js"></script>';assert t in h
h=h.replace(t,'<script>window.STANDALONE=1</script>\n'+sc).replace('<title>','<meta name="referrer" content="strict-origin-when-cross-origin"><meta property="og:title" content="Hexagon Sun Archive"><meta property="og:description" content="A Boards of Canada listening companion. Say what you love, and it finds the rest."><title>',1).replace('Play on Spotify<','Play the record<').replace("'Play on Spotify'","'Play'").replace("'Listen on YouTube'","'Play'").replace('Official releases play through your own Spotify; tapes and rarities link to uploads that others host.','Everything plays from YouTube or Spotify’s own embedded players.')
open('solo/hexagon-sun-player.html','w').write(h)
a="const SOLO=!!window.STANDALONE;";open('solo/test.html','w').write(h.replace(a,a+"window.X=s=>eval(s);",1));open('site/test.html','w').write(s.replace(a,a+"window.X=s=>eval(s);",1))
