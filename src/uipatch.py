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
s=s[:i]+'''<section id="v-home" data-v><div class="hero2"><div class="ttl9" id="ttl9"></div><button id="sun9">Begin</button><div class="moods" id="moods9" role="group" aria-label="Twelve tracks of"></div></div>
<div class="shelves"><div class="w shelf2 boc9"><div class="hd2"><h2>Tapes</h2><a href="#old-tapes">All</a></div><div class="close2" id="a129"></div><div class="rail" id="tap9" style="margin-top:28px"></div></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Today</h2></div><div class="close2" id="day9"></div></div>
<div class="w shelf2" id="ar9a"></div>
<div class="w shelf2" id="upn"><div class="hd2"><h2>Next</h2><button id="fyall">Play all</button></div><p class="mute sm" id="fym" aria-live="polite"></p><ul class="tl" id="fyl" data-ls></ul><div class="row" style="margin-top:14px"><button id="fymore">Show more</button><a class="btn" href="#ranking">Your ranking</a></div>
<details class="opt"><summary>Change what gets picked</summary><div class="scroll" id="lanes" role="group" aria-label="Where to look"></div><div class="dial"><label><span>Close to home</span><span>Further out</span><input type="range" id="dfar" min="0" max="1" step=".05" aria-label="How far to look"></label><label><span>Accessible</span><span>Obscure</span><input type="range" id="dobs" min="0" max="1" step=".05" aria-label="Accessible to obscure"></label></div><button id="fysp">Find more artists on Spotify</button></details></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Playlists</h2><a href="#playlists">All</a></div><div class="rail" id="pls9"></div></div>
<div class="w shelf2 boc9"><div class="hd2"><h2>Records</h2><a href="#records">All</a></div><div class="rail" id="alb9"></div></div>
<div class="w shelf2" id="ar9b"></div>
<div class="w shelf2"><div class="hd2"><h2>Sets</h2><a href="#sets">All</a></div><div class="rail" id="sets9"></div></div></div>
<div hidden><div id="vc9"></div><div id="rare9"></div><div id="his9"></div><span id="hh"></span><span id="hl"></span><span id="hc"></span><div id="fy"></div><span id="fyn"></span><a id="rrh"></a></div></section>
<section id="v-set" data-v hidden></section>
<section id="v-sets" data-v hidden><div class="w sec"><h1 class="h1">Sets</h1><p class="lede">Live shows, radio and long mixes. Every one is somebody else’s upload, so each names who posted it and where I found it.</p><div class="scroll" id="sf9" style="margin-top:20px"></div><div class="wides" id="sl9"></div></div></section>
'''+s[j:]
i=s.index('<div id="hx">');j=s.index('</div></div></section>',i)
s=s[:i]+'<div id="hx"><h2 style="margin-top:34px">Look around</h2><div class="rooms" id="rooms9"></div><h2 style="margin-top:44px">The albums</h2><div class="recs" id="h-albums"></div>'+s[j:]
r('<dialog id="tk"','<dialog id="am" aria-label="Artists"><div id="amL"></div><div class="am2"><button data-go="sets">Sets</button><button data-amx>Close</button></div></dialog><dialog id="pd" aria-labelledby="pdt"></dialog><dialog id="tk"')
r('<nav aria-label="Sections">','<button id="menu9" aria-label="Artists"><svg viewBox="0 0 24 24"><circle cx="5" cy="12" r="1.9"/><circle cx="12" cy="12" r="1.9"/><circle cx="19" cy="12" r="1.9"/></svg></button><a class="brand" href="#home">Hexagon Sun</a><nav aria-label="Sections">')
r("const VIEWS=['ways',","const VIEWS=['set','sets','ways',")
r("own=h==='ranking'?'home':'library'","own=['ranking','sets'].includes(h)?'home':'library'")
r("{yt:i.yt,s:i.s,sp:i.sp?'spotify:track:'+i.sp:null}","{yt:i.yt,s:i.s,e:i.e||0,sp:i.sp?'spotify:track:'+i.sp:null}")
r("let h=location.hash.slice(1)||'home';const r=BY[h];","let h=uiH(location.hash.slice(1)||'home');const r=BY[h];")
r("shelf();marks();scrollTo(0,0)}","shelf();marks();uiR(h,r);scrollTo(0,0)}")
r("<span>${r.year} · ${r.tracks.length?r.tracks.length+' tracks':r.st==='lost'?'unheard':'no track list'}</span>","<span>${r.year}, ${r.tracks.length?r.tracks.length+' tracks':r.st==='lost'?'unheard':'no track list'}</span>")
r("<div class=\"w\">← <span></span></div>","<div class=\"w\"><svg viewBox=\"0 0 24 24\" width=\"18\" height=\"18\" style=\"vertical-align:-3px;fill:none;stroke:currentColor;stroke-width:2.2\"><path d=\"M15 5l-7 7 7 7\"/></svg> <span></span></div>")
s=s.replace('<script src="mixes.js"></script>','<script src="mixes.js"></script><script src="packs.js"></script>')
k=s.rindex('\nroute();\n}')
s=s[:k]+'\nwindow.SCENE='+json.dumps(U('scene.glsl'))+';\n'+U('ui.js').rstrip()[:-1]+U('layer.js')+'}\n'+s[k:]
r('</head><body>','<style>\n'+U('ui.css')+'</style></head><body>') if '</head><body>' in s else None
# styles inside the body come later, so repeat ours last
s=s.replace('</body></html>','<style>\n'+U('ui.css')+'</style>\n</body></html>')
