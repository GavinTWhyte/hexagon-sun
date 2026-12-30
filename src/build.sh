#!/bin/bash
# Build the page from src/ into ../index.html. Then commit and push.
set -e
cd "$(dirname "$0")"; mkdir -p site solo
python3 packs.py; python3 patch3.py
V=$(date +%s) python3 - <<'P'
import os
v=os.environ['V'];s=open('solo/hexagon-sun-player.html').read()
D='Boards of Canada in full: records, private tapes, live sets and the artists around them, on one timeline.'
U='https://gavintwhyte.github.io/hexagon-sun/'
s=s.replace('<title>','<meta property="og:type" content="website"><meta property="og:title" content="Hexagon Sun, a Boards of Canada archive"><meta property="og:description" content="'+D+'"><meta property="og:url" content="'+U+'"><meta property="og:image" content="'+U+'og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="description" content="'+D+'"><title>',1)
s=s.replace('<meta name="referrer"','<meta name="robots" content="noindex"><meta name="apple-mobile-web-app-title" content="Hexagon Sun"><meta name="referrer"',1)
u=open('refresh.html').read().replace('%V%',v)
assert s.count('</body>')==1
open('../index.html','w').write(s.replace('</body>',u+'</body>'));open('../version.txt','w').write(v+'\n');print('built',v)
P
rm -f site/index.html site/test.html solo/*.html
