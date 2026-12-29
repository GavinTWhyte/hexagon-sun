"""Turn packs/*.txt into site/packs.js. One text file per artist; see packs/README.md for the format."""
import json,glob,re,sys
sec=lambda s:sum(int(x)*60**i for i,x in enumerate(reversed(s.split(':'))))
out=[];bad=[]
for f in sorted(glob.glob('packs/*.txt')):
    slug=f.split('/')[-1][:-4]
    if slug=='sets':continue
    P={'slug':slug,'records':[],'rare':[],'long':[]};mode='';A=None
    for n,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if not l.strip() or l.startswith('# '):continue
        if l.startswith('## '):
            c=[x.strip() for x in l[3:].split('|')];A={'t':c[0],'y':int(c[1]),'l':'OLAK5uy_'+c[2],'as':c[3] if len(c)>3 else '','i':[]};P['records'].append(A);mode='t'
        elif l.startswith('!!'):mode=l[2:].split('|')[0].strip()
        elif not mode:
            k,v=l.split(':',1);k=k.strip();v=v.strip();P[k]=v.split() if k=='intro' else [x.strip() for x in v.split('|')] if k=='feature' else v
        else:
            c=[x.strip() for x in l.split('|')]
            try:
                if mode=='t':
                    t,d,y,v=c;assert re.fullmatch(r'[\w-]{11}',y) and re.fullmatch(r'(\d{7})?',v);A['i'].append([t,sec(d),y,v])
                elif mode=='rare':
                    t,d,y,k,src,up=c[:6];v=c[6] if len(c)>6 else '';assert re.fullmatch(r'(\d{7})?',v);y,_,cut=y.partition('@');assert re.fullmatch(r'[\w-]{11}',y);a,b=map(int,cut.split('-')) if cut else (0,0);P['rare'].append([t,sec(d),y,int(k),src,up,a,b,v])
                elif mode=='long':
                    t,d,y,note,up=c;assert re.fullmatch(r'[\w-]{11}',y);P['long'].append([t,d,y,note,up])
            except Exception as e:bad.append(f'{f}:{n}: {l[:70]} ({e})')
    ids={t[2] for r in P['records'] for t in r['i']}|{t[2] for t in P['rare']}
    bad+=[f'{slug}: intro id {x} is not in the file' for x in P['intro'] if x not in ids]
    if P['feature'][0] not in ids:bad.append(slug+': feature id is not in the file')
    seen=set()
    for r in P['records']:
        for t in r['i']:
            if t[2] in seen:bad.append(f'{slug}: {t[0]} listed twice')
            seen.add(t[2])
    out.append(P);print(slug,len(P['records']),'records',len(ids),'tracks',len(P['rare']),'rare',len(P['long']),'long')
S=[];slugify=lambda s:re.sub(r'[^a-z0-9]+','-',__import__('unicodedata').normalize('NFKD',s.lower().replace('µ','mu')).encode('ascii','ignore').decode()).strip('-')
for n,l in enumerate(open('packs/sets.txt'),1):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'):continue
    if l.startswith('=== '):
        c=[x.strip() for x in l[4:].split('|')]
        try:
            t,who,sl,when,ln,src,up,why,link,note=c;m,_,i=src.partition(':');assert m in('yt','sc');assert m=='sc' and re.fullmatch(r'[\w-]+/[\w-]+',i) or re.fullmatch(r'[\w-]{11}',i);assert up and why and link.startswith('https://') and note
            S.append({'id':slugify(t+' '+who),'t':t,'who':who,'sl':sl,'when':when,'len':int(ln),'m':m,'i':i,'up':up,'why':why,'link':link,'note':note,'tr':[]})
        except Exception as e:bad.append(f'sets.txt:{n}: {l[:70]} ({e!r})')
    else:
        m=re.fullmatch(r'(-|\d+:\d\d) (.+?) - (.+)',l)
        if not m:bad.append(f'sets.txt:{n}: {l[:70]}');continue
        a=None if m[1]=='-' else sec(m[1]);T=S[-1]['tr'];last=max([x[0] for x in T if x[0] is not None],default=-1)
        if a is not None and (a<last or a>S[-1]['len']):bad.append(f'sets.txt:{n}: time out of order or past the end: {l[:60]}')
        T.append([a,m[2],m[3]])
if len({s['id'] for s in S})!=len(S):bad.append('two sets share a name')
print(len(S),'sets',sum(len(s['tr']) for s in S),'tracks listed',sum(x[0] is not None for s in S for x in s['tr']),'timed')
if bad:print('\n'.join(['PROBLEMS']+bad));sys.exit(1)
ORDER='aphex-twin autechre squarepusher mu-ziq susumu-yokota plaid the-black-dog luke-vibert global-communication the-future-sound-of-london seefeel lfo clark venetian-snares b12 bola speedy-j arovane gescom brainwaltzera lanark-artefax proem cim mixmaster-morris floating-points jon-hopkins andy-stott dj-food'.split()
out.sort(key=lambda p:ORDER.index(p['slug']) if p['slug'] in ORDER else 99)
open('site/packs.js','w').write('// Built by packs.py from packs/*.txt. Traits are Claude’s judgement, not audio analysis.\nwindow.PACKS='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\nwindow.SETS='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
