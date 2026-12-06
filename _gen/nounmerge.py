# -*- coding: utf-8 -*-
# 把 ★ 变格巧记 并入 模块二（去重）
import re
from declmem import declmem
def parts():
    s=declmem()
    s=s[s.index('</h2>')+5:s.rindex('</section>')]
    intro=s[:s.index('<h3>00')]
    intro=intro.replace('完整变格表见 <a href="#t21a">表 2.1a</a>、<a href="#t21b">表 2.1b</a>；这里只讲怎么背。','完整变格表见表 2.1；2.3–2.5 讲怎么背。')
    blocks={}
    for m in re.finditer(r'<h3([^>]*)>(\d\d)　(.*?)</h3>(.*?)(?=<h3|\Z)',s[s.index('<h3>00'):],re.S):
        blocks[m.group(2)]=(m.group(1),m.group(3),m.group(4))
    tail=re.search(r'<p class="src">谐音只是记忆辅助.*?</p>',s,re.S).group(0)
    b00=blocks['00']; b01=blocks['01']; b02=blocks['02']; b03=blocks['03']; b04=blocks['04']; b05=blocks['05']
    top=f'<h3 id="declmem">2.0　{b00[1]}</h3>{b00[2]}'
    m01=b01[2].replace('<p>每个格的“记忆问题”和单数形式见 03 的合并表。</p>','<p>每个格的“记忆问题”和单数形式见 2.4。</p>')
    mem=(f'<h3>2.3　巧记①：先找规律 · 双数 3–3–2</h3>{m01}<h4>双数：3 – 3 – 2</h4>{b02[2]}'
         f'<h3 id="meeting-the-god">2.4　巧记②：{b03[1]}</h3>{b03[2]}'
         f'<h3>2.5　巧记③：阳性复数口诀 · 中性口诀</h3>'+b04[2].replace('（见 05）','（见下面的中性口诀）'))
    neu=re.search(r'<p class="note"><b>中性黄金口诀</b>.*?</p>',b05[2],re.S).group(0)
    mem+=neu+tail
    return intro,top,mem
