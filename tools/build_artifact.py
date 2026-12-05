"""Build the Claude artifact copy of the app from index.html.

The artifact viewer wraps the page in its own document, has no service worker
and cannot reach the Apps Script hook, so this keeps only the title, fonts,
styles and body, and drops the service-worker registration and update check.

Usage: python3 tools/build_artifact.py OUTPUT.html
"""
import re
import sys

src = open('index.html', encoding='utf-8').read()
head = src[src.index('<head>') + 6:src.index('</head>')]
body = src[src.index('<body>') + 6:src.rindex('</body>')]
fonts = re.findall(r'<link[^>]+fonts\.(?:googleapis|gstatic)[^>]*>', head)
styles = re.findall(r'<style>.*?</style>', head, re.S)
out = ('<title>健力日誌</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
       + '\n'.join(fonts) + '\n' + '\n'.join(styles) + '\n' + body)
for snippet in [
    "if ('serviceWorker' in navigator) window.addEventListener('load', () => navigator.serviceWorker.register('sw.js', {updateViaCache:'none'}).catch(() => {}));",
    "setTimeout(checkUpdate, 1500);",
]:
    assert snippet in out, f'not found: {snippet[:60]}'
    out = out.replace(snippet, '')
open(sys.argv[1], 'w', encoding='utf-8').write(out)
print(f'wrote {sys.argv[1]} ({len(out)} bytes)')
