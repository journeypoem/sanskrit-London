# -*- coding: utf-8 -*-
from translit import dev
from build import W
CASES=[('主格','Nom.'),('宾格','Acc.'),('具格','Inst.'),('为格','Dat.'),('从格','Abl.'),('属格','Gen.'),('处格','Loc.'),('呼格','Voc.')]
M=[('aḥ','au','āḥ'),('am','au','ān'),('ena','ābhyām','aiḥ'),('āya','ābhyām','ebhyaḥ'),('āt','ābhyām','ebhyaḥ'),('asya','ayoḥ','ānām'),('e','ayoḥ','eṣu'),('a','au','āḥ')]
N={0:('am','e','āni'),1:('am','e','āni'),7:('a','e','āni')}
ADJS=[('pāpa','邪恶的、坏的','evil, bad',False),('priya','亲爱的；自己的','dear; one’s own',True),('śūra','勇敢的、强大的','bold, mighty',True),('sukha','快乐的','happy',False),('duḥkha','不幸的','unhappy',False)]
def form(stem,end,retro):
    w=stem[:-1]+end
    if retro and end in('ena','ānām','āni'):
        w=w.replace('ena','eṇa').replace('ānām','āṇām').replace('āni','āṇi')
    ia=w.replace('ṇ','<b class="rx">ṇ</b>') if retro else w
    return W(dev(w),ia)
def one(stem,zh,en,retro):
    o=f'<h4>{dev(stem[:-1]+"a-")} {stem}-　“{zh}” <small>‘{en}’</small></h4>'
    o+='<div class="wrap"><table class="endt adjt"><tr><th rowspan="2">格</th><th colspan="3">阳性 m.（按 deva）</th><th colspan="3" class="nh">中性 n.（按 vana）</th></tr>'
    o+='<tr><th>单数</th><th>双数</th><th>复数</th><th class="nh">单数</th><th class="nh">双数</th><th class="nh">复数</th></tr>'
    for i,(zh_c,en_c) in enumerate(CASES):
        o+=f'<tr><th>{zh_c}<br><small>{en_c}</small></th>'
        o+=''.join(f'<td>{form(stem,e,retro)}</td>' for e in M[i])
        if i in N: o+=''.join(f'<td class="nc">{form(stem,e,retro)}</td>' for e in N[i])
        else: o+=''.join(f'<td>{form(stem,e,retro)}</td>' for e in M[i])
        o+='</tr>'
    return o+'</table></div>'
def adjdecl():
    o=['<details id="adjdecl"><summary><b>4.3a　5 个形容词的完整变格表</b> <small>Full a-stem declension of the 5 adjectives (m. + n.)　点开</small></summary>']
    o.append('<p class="note">每个词一张表：左边阳性（按 deva 表），右边中性（按 vana 表）。<b>绿色格</b>＝中性和阳性不同（只有主格、宾格、呼格）；其余五格中性与阳性完全相同。<br><b>卷舌化</b>：priya、śūra 里有 <b>r</b>，所以具格单数 -eṇa、属格复数 -āṇām、中性主/宾/呼格复数 -āṇi 里的 n 变成 <b class="rx">ṇ</b>（ण）；宾格复数 -ān 在词尾，不变。pāpa、sukha、duḥkha 没有 r/ṛ/ṣ，不变。</p>')
    for a in ADJS: o.append(one(*a))
    o.append('</details>')
    return ''.join(o)
