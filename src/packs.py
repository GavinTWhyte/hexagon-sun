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
S=[]
for l in open('packs/sets.txt'):
    if l.strip() and not l.startswith('#'):
        c=[x.strip() for x in l.rstrip('\n').split('|')]
        if len(c)!=9 or not re.fullmatch(r'[\w-]{11}',c[4]) or not c[5] or bool(c[6])!=bool(c[7]):bad.append('sets: '+l[:60])
        S.append(c)
print(len(S),'sets')
if bad:print('\n'.join(['PROBLEMS']+bad));sys.exit(1)
out.sort(key=lambda p:['aphex-twin','susumu-yokota'].index(p['slug']) if p['slug'] in ['aphex-twin','susumu-yokota'] else 9)
open('site/packs.js','w').write('// Built by packs.py from packs/*.txt. Traits are Claude’s judgement, not audio analysis.\nwindow.PACKS='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\nwindow.SETS='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
