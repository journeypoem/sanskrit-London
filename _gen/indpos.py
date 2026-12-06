# -*- coding: utf-8 -*-
# 表 3.3 补充：不变词在 4 套真题里的位置（逐题）
import re, html
from collections import Counter, OrderedDict
import papers as P
from translit import sent as devsent
IND=['api','kim','na','tu','ca','vā','iti','atra','tatra','prati','saha','eva','iva','evam','punar']
ALIAS={'kiṃ':'kim','evaṃ':'evam'}
VOC={'bālau','īśvarāḥ','deva'}
POST={'tu','ca','vā','iti','prati','saha','eva','iva'}
def iast(h): return [html.unescape(re.sub('<[^>]+>','',x)) for x in re.findall(r'<span class="ia[^"]*">(.*?)</span>',h)]
VEND=('ti','taḥ','nti','si','thaḥ','tha','mi','vaḥ','maḥ')
def isverb(w): return w not in IND and w not in ALIAS and w.endswith(VEND) and not w.endswith(('ayoḥ',))
def cur_has_verb(c): return any(isverb(x) for x in c)
def collect(W,WI):
    P.papers(W,WI,lambda *a,**k:'')
    occ={w:[] for w in IND}
    for kind in ('s2e','e2s'):
        for name,tag,title,items,label in P.PARTS[kind]:
            pname=name.split('（')[0]
            if kind=='e2s' and '期末' in pname: continue   # 2025 期末英译梵只有我写的参考答案，不作依据
            part='梵译英' if kind=='s2e' else '英译梵'
            for k,it in enumerate(items,1):
                h=it[0] if kind=='s2e' else it[1]
                txt=iast(h)
                if not txt: continue
                full=txt[0]
                for sent in [s.strip() for s in full.split('.') if s.strip()]:
                    ws=sent.split()
                    # 按限定动词切分句；紧跟动词的 ca / vā 归前一分句
                    cl=[];cur=[]
                    for w in ws:
                        if cur and cur_has_verb(cur) and w not in ('ca','vā'):
                            cl.append(cur);cur=[]
                        cur.append(w)
                    cl.append(cur)
                    multi=len(cl)>1
                    gi=0
                    for c in cl:
                        for i,w in enumerate(c):
                            l=ALIAS.get(w,w)
                            if l in occ:
                                n=len(c); unit='分句' if multi else '句'
                                pos=(unit+'首') if i==0 else ((unit+'末') if i==n-1 else (f'分句第 {i+1} 个词' if multi else f'第 {i+1} 个词'))
                                prev=ws[gi-1] if gi>0 else ''
                                nxt=ws[gi+1] if gi<len(ws)-1 else ''
                                if l=='iti': pos='引语末'; rel=f'跟在 {prev} 后'
                                elif l in POST and prev: rel=f'跟在 {prev} 后'
                                elif nxt: rel=f'在 {nxt} 前'
                                else: rel=''
                                if prev in VOC: rel+=f'（前面是呼格 {prev}）'
                                bold=' '.join(f'<b>{x}</b>' if j==gi else x for j,x in enumerate(ws))
                                occ[l].append(dict(paper=pname,part=part,no=k,pos=pos,rel=rel,iast=bold,dev=devsent(sent),n=n,unit=unit))
                            gi+=1
    return occ
def cell(occ,w):
    L=occ[w]
    if not L: return '<small class="mu">4 套真题都没出现</small>'
    c=Counter(re.sub(r'第 \d+ 个词','中间',o['pos']) for o in L)
    summ='、'.join(f'{k} {v}' for k,v in c.most_common())
    items=''.join(f'<li><small class="mu">{o["paper"]} · {o["part"]} 第 {o["no"]} 题</small><br><span class="dvi">{o["dev"]}</span><br><i>{o["iast"]}.</i>　→ <b>{o["pos"]}</b>（{o["unit"]}共 {o["n"]} 词）{"，"+o["rel"] if o["rel"] else ""}</li>' for o in L)
    return f'<details><summary>共 {len(L)} 次：{summ}</summary><ol>{items}</ol></details>'

RULE={
 'tu':'8 次都在<b>分句第 2 个词</b>：6 次是 na tu＋动词，2 次是 tatra tu na＋动词。',
 'ca':'9 次都<b>跟在被连接的第二项后面</b>：5 次在两个动词之后（分句末），4 次在第二个分句的第一个词后。',
 'vā':'4 次都在<b>句末</b>，跟在第二个选项（动词）后面。',
 'prati':'1 次：跟在目标名词后（nagarāṇi prati“朝城市”）。',
 'api':'9 次：8 次在<b>句首</b>；1 次在呼格 īśvarāḥ 之后（2025 期末）。',
 'kim':'8 次：7 次在<b>句首</b>；1 次在呼格 bālau 之后（2025 期末）。',
 'iti':'1 次（2025 期末）：在引语最后一个词后面，后接 bodhāmi。2025 期末英译梵第 2 题（…understand that…）也要用 iti，但那题没有老师答案，没算进来。',
 'saha':'原题和老师答案里都没出现。2025 期末英译梵第 2 题 with the children 要用 bālaiḥ saha（具格＋saha，saha 在名词后），但那题没有老师答案，没算进来。',
 'na':'16 次都在<b>动词前</b>：10 次直接在动词前，6 次是 na tu＋动词。',
 'atra':'5 次都在<b>句首或分句首</b>。',
 'tatra':'6 次都在<b>句首或分句首</b>。',
}
def wcell(occ,w):
    r=RULE.get(w,'')
    return f'<p><b>{w}</b>：{r if r else "4 套真题都没出现。"}</p>'+(cell(occ,w) if occ[w] else '')
