#!/bin/bash
# Build the page from src/ into ../index.html. Then commit and push.
set -e
cd "$(dirname "$0")"; mkdir -p site solo
python3 packs.py; python3 patch3.py
V=$(date +%s) python3 - <<'P'
import os
v=os.environ['V'];s=open('solo/hexagon-sun-player.html').read()
s=s.replace('<meta name="referrer"','<meta name="robots" content="noindex"><meta name="apple-mobile-web-app-title" content="Hexagon Sun"><meta name="referrer"',1)
u=open('refresh.html').read().replace('%V%',v)
assert s.count('</body>')==1
open('../index.html','w').write(s.replace('</body>',u+'</body>'));open('../version.txt','w').write(v+'\n');print('built',v)
P
rm -f site/index.html site/test.html solo/*.html
