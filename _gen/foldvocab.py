# -*- coding: utf-8 -*-
import re
JS='<script>(function(){function op(){var h=location.hash.slice(1);if(!h)return;var e=document.getElementById(h);while(e){if(e.tagName==="DETAILS")e.open=true;e=e.parentElement;}var t=document.getElementById(h);if(t)t.scrollIntoView();}window.addEventListener("hashchange",op);document.addEventListener("DOMContentLoaded",op);})();</script>'
def _fold(html,sid):
    i=html.index(f'<section id="{sid}">'); j=html.index('</section>',i)
    sec=html[i:j]
    if '<h3' not in sec: return html
    k=sec.index('<h3')
    head,body=sec[:k],sec[k:]
    out=[]
    for p in re.split(r'(?=<h3[ >])',body):
        if not p.strip(): continue
        m=re.match(r'<h3([^>]*)>(.*?)</h3>',p,re.S)
        if not m: out.append(p); continue
        idm=re.search(r'id="([^"]+)"',m.group(1))
        ida=f' id="{idm.group(1)}"' if idm else ''
        out.append(f'<details class="vcat"{ida}><summary><b>{m.group(2)}</b></summary>{p[m.end():]}</details>')
    return html[:i]+head+''.join(out)+html[j:]
def fold_vocab(html):
    for sid in re.findall(r'<section id="([^"]+)">',html):
        if sid=='key': continue
        html=_fold(html,sid)
    return html.replace('</body>',JS+'</body>',1)
