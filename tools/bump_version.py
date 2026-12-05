"""Bump the app version everywhere it lives: index.html BUILD, version.json, sw.js cache name.

Usage: python3 tools/bump_version.py   (prints the new version, e.g. v18)
"""
import json
import re

html = open('index.html', encoding='utf-8').read()
cur = int(re.search(r"const BUILD = 'v(\d+)';", html).group(1))
new = cur + 1
open('index.html', 'w', encoding='utf-8').write(html.replace(f"const BUILD = 'v{cur}';", f"const BUILD = 'v{new}';"))
open('version.json', 'w').write(json.dumps({'build': f'v{new}'}) + '\n')
sw = open('sw.js', encoding='utf-8').read()
open('sw.js', 'w', encoding='utf-8').write(re.sub(r"lift-log-v\d+", f"lift-log-v{new}", sw))
print(f'v{new}')
