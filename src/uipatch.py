# --- redesign: scenes, moods, sets
import json,re
U=lambda f:open(f).read()
r('family=Jost:wght@400;500;600;700&display=swap','family=Geologica:wght@200..700&display=swap')
# yellow is never text on light ground
def _c(m):
    pre=s[max(0,m.start()-70):m.start()]
    return m.group(0) if re.search(r'background:#(14282b|22190a)[^}]*$',pre) else m.group(1)+'color:var(--acc)'
s=re.sub(r'([;{" ])color:var\(--sun\)',_c,s)
i=s.index('<section id="v-home"');j=s.index('<section id="v-ranking"')
s=s[:i]+'''<section id="v-home" data-v><div class="hero2 tl2"><div class="ttl9" id="ttl9"></div><div id="tlk" role="group" aria-label="Show"></div><p id="tlh"></p><canvas id="tl9" tabindex="0" role="slider" aria-label="Every release, in order" aria-valuemin="1"></canvas><div id="tlb"><div id="tly"></div><div id="tlc"></div></div></div>
<div class="shelves"><div class="w shelf2"><div class="hd2"><h2>Twelve tracks</h2></div><div class="mcards" id="moods9"></div></div><div class="w shelf2 boc9" id="k16h"></div><div class="w shelf2 boc9"><div class="hd2"><h2>Tapes</h2><a href="#old-tapes">All</a></div><div class="close2" id="a129"></div><div class="rail" id="tap9" style="margin-top:28px"></div></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Today</h2></div><div class="close2" id="day9"></div></div>
<div class="w shelf2" id="ar9a"></div>
<div class="w shelf2" id="upn"><div class="hd2"><h2>Next</h2><button id="fyall">Play all</button></div><p class="mute sm" id="fym" aria-live="polite"></p><ul class="tl" id="fyl" data-ls></ul><div class="row" style="margin-top:14px"><button id="fymore">Show more</button><a class="btn" href="#ranking">Your ranking</a></div>
<details class="opt"><summary>Change what gets picked</summary><div class="scroll" id="lanes" role="group" aria-label="Where to look"></div><div class="dial"><label><span>Close to home</span><span>Further out</span><input type="range" id="dfar" min="0" max="1" step=".05" aria-label="How far to look"></label><label><span>Accessible</span><span>Obscure</span><input type="range" id="dobs" min="0" max="1" step=".05" aria-label="Accessible to obscure"></label></div><button id="fysp">Find more artists on Spotify</button></details></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Artists</h2><a href="#artists">How they connect</a></div><div class="rail" id="art9"></div></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Playlists</h2><a href="#playlists">All</a></div><div class="rail" id="pls9"></div></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Documentaries</h2><a href="#films">The music in them</a></div><div class="wides" id="flm9"></div></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Records</h2><a href="#records">All</a></div><div class="rail" id="alb9"></div></div>
<div class="w shelf2" id="ar9b"></div>
<div class="w shelf2"><div class="hd2"><h2>Sets</h2><a href="#sets">All</a></div><div class="rail" id="sets9"></div></div></div>
<div hidden><button id="sun9"></button><div id="vc9"></div><div id="rare9"></div><div id="his9"></div><span id="hh"></span><span id="hl"></span><span id="hc"></span><div id="fy"></div><span id="fyn"></span><a id="rrh"></a></div></section>
<section id="v-set" data-v hidden></section>
<section id="v-sets" data-v hidden><div class="w sec"><h1 class="h1">Sets</h1><p class="lede">Forty-seven, from the artists themselves, or picked by a label, a station, a critic or a fan. Search every track in them.</p><form class="find" id="sfm" style="margin-top:18px;max-width:none"><input type="search" id="sq" placeholder="Find a track or artist in the sets" aria-label="Find a track or artist in the sets" autocomplete="off"></form><div class="scroll" id="sf9" style="margin-top:12px"></div><div id="sr9" aria-live="polite"></div><div class="wides" id="sl9"></div></div></section><section id="v-mix" data-v hidden></section><section id="v-sixteen" data-v hidden></section><section id="v-credits" data-v hidden></section><section id="v-artists" data-v hidden><div class="w sec"></div></section>'''+open('crossover.html').read()+'''
'''+s[j:]
i=s.index('<div id="hx">');j=s.index('</div></div></section>',i)
s=s[:i]+'<div id="hx"><h2 style="margin-top:34px">Look around</h2><div class="rooms" id="rooms9"></div><h2 style="margin-top:44px">The albums</h2><div class="recs" id="h-albums"></div>'+s[j:]
r('<dialog id="tk"','<dialog id="am" aria-label="Artists"><div id="amL"></div><div class="am2"><button data-go="sets">Sets</button><button data-amx>Close</button></div></dialog><dialog id="pd" aria-labelledby="pdt"></dialog><dialog id="tk"')
r('<nav aria-label="Sections">','<button id="menu9" aria-label="Artists"><svg viewBox="0 0 24 24"><circle cx="5" cy="12" r="1.9"/><circle cx="12" cy="12" r="1.9"/><circle cx="19" cy="12" r="1.9"/></svg></button><a class="brand" href="#home">Hexagon Sun</a><nav aria-label="Sections">')
r("const VIEWS=['ways',","const VIEWS=['set','sets','mix','artists','crossover','sixteen','credits','ways',")
r("own=h==='ranking'?'home':'library'","own=['ranking','sets','mix','artists','crossover','sixteen','credits'].includes(h)?'home':'library'")
r("$('back').hash=r?'#records':'#'+own;","$('back').hash=r?'#records':h==='mix'?'#sets':'#'+own;");r("textContent=r?'All records':","textContent=r?'All records':h==='mix'?'Sets':")
r("{yt:i.yt,s:i.s,sp:i.sp?'spotify:track:'+i.sp:null}","{yt:i.yt,s:i.s,e:i.e||0,sp:i.sp?'spotify:track:'+i.sp:null}")
r("let h=location.hash.slice(1)||'home';const r=BY[h];","let h=uiH(location.hash.slice(1)||'home');const r=BY[h];")
r("shelf();marks();scrollTo(0,0)}","shelf();marks();uiR(h,r);scrollTo(0,0)}")
r("<span>${r.year} · ${r.tracks.length?r.tracks.length+' tracks':r.st==='lost'?'unheard':'no track list'}</span>","<span>${r.year}, ${r.tracks.length?r.tracks.length+' tracks':r.st==='lost'?'unheard':'no track list'}</span>")
r("<div class=\"w\">← <span></span></div>","<div class=\"w\"><svg viewBox=\"0 0 24 24\" width=\"18\" height=\"18\" style=\"vertical-align:-3px;fill:none;stroke:currentColor;stroke-width:2.2\"><path d=\"M15 5l-7 7 7 7\"/></svg> <span></span></div>")
s=s.replace('<script src="mixes.js"></script>','<script src="mixes.js"></script><script src="packs.js"></script>')
k=s.rindex('\nroute();\n}')
s=s[:k]+'\nwindow.SCENE='+json.dumps(U('scene.glsl'))+';\n'+U('ui.js').rstrip()[:-1]+U('layer.js')+U('roster.js')+U('timeline.js')+U('more.js')+'}\n'+s[k:]
r('</head><body>','<style>\n'+U('ui.css')+U('timeline.css')+U('more.css')+'</style></head><body>') if '</head><body>' in s else None
# styles inside the body come later, so repeat ours last
s=s.replace('</body></html>','<style>\n'+U('ui.css')+U('timeline.css')+U('more.css')+'</style>\n</body></html>')

# SoundCloud as a third player
r("const k=x.yt?'yt':'sp';if(on&&on!==k){try{on==='yt'?yp?.pauseVideo():sc?.pause()}catch{}}on=k;$('yw').hidden=k!=='yt';","const k=x.snd?'sn':x.yt?'yt':'sp';if(on&&on!==k)hold9();on=k;$('nw').hidden=k!=='sn';$('yw').hidden=k!=='yt';")
r("try{if(k==='yt'){const p=await slow(ytR());","try{if(k==='sn'){const w=await slow(snR(x.snd));if(t!==token)return;np9.want=x.s||0;np9.pos=0;if(np9.cur!==x.snd){np9.cur=x.snd;w.load('https://soundcloud.com/'+x.snd,{auto_play:true,hide_related:true,show_comments:false,visual:false,color:'#ffc24a'})}else{w.play();if(!x.s)w.seekTo(0)}}else if(k==='yt'){const p=await slow(ytR());")
r("(k==='yt'?'YouTube':'Spotify')+' is blocked","(k==='yt'?'YouTube':k==='sn'?'SoundCloud':'Spotify')+' is blocked")
r("function setP(v){","const np9={pos:0,want:0,cur:'',w:null},hold9=()=>{try{on==='yt'?yp?.pauseVideo():on==='sn'?np9.w?.pause():sc?.pause()}catch{}};\nconst snR=u=>snR.p??=(async()=>{if(!window.SC?.Widget)await js('https://w.soundcloud.com/player/api.js');const f=$('snf');f.src='https://w.soundcloud.com/player/?url='+encodeURIComponent('https://soundcloud.com/'+u)+'&auto_play=true&hide_related=true&show_comments=false&visual=false&color=%23ffc24a';np9.cur=u;const w=np9.w=SC.Widget(f),E=SC.Widget.Events;await new Promise(y=>w.bind(E.READY,y));w.bind(E.PLAY,()=>{if(on!=='sn')return w.pause();bad=0;$('pm').textContent='';setP(true)});w.bind(E.PAUSE,()=>on==='sn'&&setP(false));w.bind(E.FINISH,()=>on==='sn'&&done());w.bind(E.ERROR,()=>on==='sn'&&fail('SoundCloud could not play this'));w.bind(E.PLAY_PROGRESS,e=>{np9.pos=e.currentPosition;if(np9.want){const s=np9.want;np9.want=0;w.seekTo(s*1000)}});w.play();return w})().catch(e=>{snR.p=null;throw e});\nfunction setP(v){")
r("function load(l,i){l=l.filter(x=>x.yt||x.sp);","function load(l,i){l=l.filter(x=>x.yt||x.sp||x.snd);")
r("if(on==='yt')st?yp?.pauseVideo():yp?.playVideo();else sc?.togglePlay()","if(on==='yt')st?yp?.pauseVideo():yp?.playVideo();else if(on==='sn')np9.w?.toggle();else sc?.togglePlay()")
r("$('pc').onclick=()=>{token++;hush();try{yp?.pauseVideo()}catch{}try{sc?.pause()}catch{}","$('pc').onclick=()=>{token++;hush();try{yp?.pauseVideo()}catch{}try{np9.w?.pause()}catch{}try{sc?.pause()}catch{}")
r('<div id="sw"><div id="ssl"></div></div>','<div id="sw"><div id="ssl"></div></div><div id="nw" hidden><iframe id="snf" title="SoundCloud" allow="autoplay" style="height:166px"></iframe></div>')

# four tabs
r('Listen</a><a href="#playlists">','Listen</a><a href="#artists"><svg viewBox="0 0 24 24"><circle cx="6" cy="7" r="2.6"/><circle cx="18" cy="6" r="2.6"/><circle cx="12" cy="18" r="2.6"/><path d="M8.6 7l6.800-.700M7.200 9.300l3.600 6.400M16.900 8.300l-3.700 7.300"/></svg>Artists</a><a href="#playlists">')
r("['playlists','home','library'].includes(h)&&!r,own=['ranking','sets','mix','artists','crossover','sixteen','credits'].includes(h)?'home':'library'","['playlists','home','library','artists'].includes(h)&&!r,own=['ranking','sets','mix','crossover','sixteen','credits'].includes(h)?'home':'library'")

r('Tapes and rarities are fan uploads. Checked','Tapes and rarities are fan uploads. Every uploader is named in the <a href="#credits">credits</a>. Checked')
