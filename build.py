"""Inject a data file into the Worldview template.
Usage: python3 build.py demo_data.json worldview-demo.html"""
import json, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'demo_data.json'
out = sys.argv[2] if len(sys.argv) > 2 else 'worldview.html'
d = json.load(open(src))
h = open('worldview-template.html').read()
assert h.count('__DATA__') == 1, 'template must contain exactly one __DATA__ placeholder'
h = h.replace('__DATA__', json.dumps(d, ensure_ascii=False, default=str).replace('</', '<\\/'))
open(out, 'w').write(h)
print(out, len(h) // 1000, 'KB')
