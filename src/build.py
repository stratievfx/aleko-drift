#!/usr/bin/env python3
"""Builds ../index.html and stamps ../sw.js from game.html, route.json, geo.json and head.html. Run: python3 src/build.py"""
import hashlib
import re
from pathlib import Path

SRC = Path(__file__).parent
OUT = SRC.parent
read = lambda n: (SRC / n).read_text(encoding='utf-8')

s = read('game.html')
s = s.replace('/*ROUTE*/[]', read('route.json').replace(' ', '')).replace('/*GEO*/{}', read('geo.json'))
# everything is served from this folder: fonts, three.js, icons
i, j = s.index('<link rel="preconnect"'), s.index('/* VOICE')
s = s[:i] + read('head.html') + s[j:]
s = re.sub(r'<meta name="claude:search"[^>]*>\n', '', s)
s = s.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js', 'three.min.js')
k = s.rindex('</body>')
s = s[:k] + "<script>if('serviceWorker'in navigator&&location.protocol==='https:'||location.hostname==='localhost')navigator.serviceWorker.register('sw.js').catch(()=>{})</script>\n" + s[k:]
(OUT / 'index.html').write_text(s, encoding='utf-8')

sw = OUT / 'sw.js'
sw.write_text(re.sub(r"aleko-[0-9a-f]{8}", 'aleko-' + hashlib.md5(s.encode()).hexdigest()[:8], sw.read_text(encoding='utf-8')), encoding='utf-8')
print(len(s), 'bytes')
