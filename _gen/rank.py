# -*- coding: utf-8 -*-
# 2026-12-04：复习包 34 句按重要性排序（老师说会考 > 老师课上强调 > 2025 期末原型 > 句型数与高频词）
import json
from sents import CH6,CH7,ADD,PACK_OUT6,PACK_OUT7
MODEL={('Ch. 7',4):'梵译英第 1 题',('Ch. 7',3):'梵译英第 1 题',('Ch. 7',6):'梵译英第 1 题',
       ('Ch. 7',7):'梵译英第 2 题、英译梵第 3 题',('Ch. 7',9):'梵译英第 2 题',
       ('Ch. 6',8):'梵译英第 3 题',('Ch. 6',14):'梵译英第 3 题',
       ('Ch. 6',6):'英译梵第 1 题',('Ch. 6',4):'英译梵第 1 题',
       ('Ch. 6',1):'英译梵第 2 题',('Ch. 6',3):'英译梵第 2 题',('Ch. 6',17):'英译梵第 3 题'}
def _lem(l): return l.split('（')[0].split(' ')[0].rstrip('-')
FREQ={r[0]:r[1]+r[2] for r in json.load(open('/tmp/gen/freqrows.json'))}
def _pats(r):
    ws=r[2]; lem=[_lem(t[1]) for t in ws]; gr=[t[3] for t in ws]
    verbs=[g for g in gr if '人称' in g]
    P=[]
    if 'ca' in lem: P.append('两个分句 ca' if len(verbs)>=2 else '名词 ca')
    if any('属格' in g for g in gr): P.append('属格')
    if any('从格' in g for g in gr): P.append('从格')
    if any(l in ('pātayati','vardhayati','drāvayati','hārayati') for l in lem): P.append('使役')
    if 'api' in lem: P.append('api 疑问')
    if any('呼格' in g for g in gr): P.append('呼格')
    for w,lab in (('kim','kim'),('iti','iti'),('prati','prati'),('saha','saha'),('eva','eva')):
        if w in lem: P.append(lab)
    return P,sum(FREQ.get(l,0) for l in lem)
def ranked(mode='s2e'):
    # s2e：原排序（12-04）；e2s：12-06 起周三课上练的 7 句排第 1–7（她选的方案 B）
    rows=[]
    for ch,L,out in (('Ch. 6',CH6,PACK_OUT6),('Ch. 7',CH7,PACK_OUT7),('附加',ADD,set())):
        for r in L:
            if r[0] in out: continue
            key=(ch,r[0]); P,f=_pats(r)
            WED=(1,2,3,4,8,9,10)
            if mode=='e2s' and ch=='附加' and r[0] in WED: tier,why=0,[]
            elif key==('Ch. 7',9): tier,why=(0.5 if mode=='e2s' else 0),[]
            elif mode=='s2e' and ch=='附加' and r[0] in (5,6,7,8): tier,why=1,[]
            elif mode=='e2s' and ch=='附加' and r[0] in (5,6,7): tier,why=1,[]
            elif key in MODEL: tier,why=2,[]
            else: tier,why=3,[]
            if key in MODEL: why.append('2025 期末'+MODEL[key]+'的原型')
            rows.append((tier,(r[0] if (tier==1 or (tier==0 and ch=='附加')) else -len(P)),(0 if (tier==1 or (tier==0 and ch=='附加')) else -f),ch,r,P,f,why))
    rows.sort(key=lambda x:(x[0],x[1],x[2]))
    out=[]
    for k,(tier,_,_,ch,r,P,f,why) in enumerate(rows,1):
        note='；'.join(why+([('句型：'+'、'.join(P))] if P else [])+[f'高频词合计 {f} 次'])
        out.append((k,ch,r,note))
    return out
if __name__=='__main__':
    for k,ch,r,note in ranked(): print(k,ch,r[0],r[1],'|',note)
