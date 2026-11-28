#!/usr/bin/env python3
"""Crea le pagine di prova del quiz. Uso: python3 make_pages.py <file.liquid> <cartella>
Pagine: it/en/de/fr.html (sfondo chiaro, icona Zipchat finta), dark.html, nobubble.html (senza chat)."""
import os, re, sys
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
s = open(src, encoding='utf-8').read()
body = re.sub(r'\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}\n?', '', s, flags=re.S)
body = re.sub(r'\{%-.*?-%\}\n?', '', body)
assert '{%' not in body, 'tag Liquid non gestito'
BUB = ('<img id="bubble-icon" data-zipchat="bubble-icon" alt="" onclick="window.__zc=(window.__zc||0)+1" '
       'style="position:fixed;left:20px;bottom:80px;width:48px;height:48px;z-index:999;background:#333;border-radius:50%">')
def page(lang, sec, bubble=True, ZC=''):
    return ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<style>body{margin:0;font-family:Inter,system-ui,sans-serif}header{height:70px;background:#fff;border-bottom:1px solid #ddd}'
            '.sec{' + sec + ';padding:30px 5vw;display:flex;flex-direction:column;align-items:flex-start}</style></head>'
            '<body><script>window.__ev=[];window.Shopify={analytics:{publish:function(n,d){__ev.push(n+":"+d.step)}}};'+ZC+'</script><header></header><div class="sec"><div>\n' + body.replace('{{ cq_lang }}', lang) +
            '\n</div></div><div style="height:600px"></div>' + (BUB if bubble else '') + '</body></html>')
light = '--color-foreground:#333333;--color-background:#ffffff;background:#ffffff;color:#333333'
dark = '--color-foreground:#f2f2f2;--color-background:#1f1f1f;background:#1f1f1f;color:#f2f2f2'
for l in ['it', 'en', 'de', 'fr']:
    open(os.path.join(out, l + '.html'), 'w', encoding='utf-8').write(page(l, light))
MOCK='window.__zo=[];window.Zipchat={open:function(o){__zo.push(o);return true}};'
for l in ['it', 'en', 'de', 'fr']:
    open(os.path.join(out, 'zc_' + l + '.html'), 'w', encoding='utf-8').write(page(l, light, True, MOCK))
open(os.path.join(out, 'dark.html'), 'w', encoding='utf-8').write(page('it', dark))
open(os.path.join(out, 'nobubble.html'), 'w', encoding='utf-8').write(page('it', light, False))
print('pagine create in', out)
