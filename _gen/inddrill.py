# -*- coding: utf-8 -*-
import sents
from translit import sent as devsent
IND={'api','kim','kiṃ','na','tu','ca','vā','iti','atra','tatra','prati','saha','eva','iva','evam','evaṃ','punar'}
PICK=[('Ch. 6',sents.CH6,10),('Ch. 6',sents.CH6,12),('Ch. 7',sents.CH7,4),('Ch. 7',sents.CH7,9),('附加句',sents.ADD,1),('Ch. 6',sents.CH6,11),('Ch. 7',sents.CH7,5),('附加句',sents.ADD,2)]
def drill():
    o=['<div class="card"><h4 style="margin-top:0">三类记法 ＋ 放回练习（复习包原句） <span class="tag t-new">2026-12-03 新增</span></h4>',
       '<p><b>只分三类，每类问一个问题</b>：</p><div class="wrap"><table><tr><th>类型</th><th>问自己</th><th>词</th><th>复习包例句</th></tr>',
       '<tr><td>① 开头型</td><td>句子从它开始吗？</td><td>api、atra、tatra、evam；kim（为什么）</td><td><b>api</b> naraḥ aśvaḥ ca vyāghrān paśyataḥ（Ch. 6 #15）；<b>tatra</b> vane putraḥ …（附加 #1）；<b>evaṃ</b> nṛpaḥ ślokān likhati（附加 #4）<br><small>例外：遇到呼格就退到呼格后面：śūrāḥ narāḥ <b>api</b> …（Ch. 6 #12）；mitra <b>api</b> …（Ch. 7 #2）；bālau <b>kim</b> …（Ch. 7 #4）。动词是第二人称时，开头的名词通常就是呼格。</small></td></tr>',
       '<tr><td>② 跟班型</td><td>它跟在谁后面？</td><td>ca、vā、tu、eva、iva、prati、saha、iti</td><td>ca → 第二项；vā → 最后一个选项；tu → 分句第一个词；eva → 被强调的词；iva → 比较对象；prati → 宾格名词；saha → 具格名词；iti → 引语最后一个词<br><small>iti 句模板：“引语” iti ＋ 谁 ＋ 想／知道（Ch. 6 #8、#14，附加 #2）</small></td></tr>',
       '<tr><td>③ 动词前型</td><td>它贴在动词前吗？</td><td>na；kim（什么）；punar</td><td>… vacanāni <b>na</b> smarati（Ch. 6 #13）；gṛhe <b>kiṃ</b> karoti（Ch. 6 #2）；aśvān ca <b>punar</b> muñcati（附加 #3）</td></tr></table></div>',
       '<p class="note"><b>kim 看意思</b>：“为什么”放句首（有呼格放呼格后）；“什么”是宾语，像宾语一样放在动词前。</p>',
       '<p><b>放回练习</b>：把不变词拿掉了，看英文（老师答案）把它们放回 ＿＿。每填一个，先说出它属于哪一类、跟在谁后面。</p><ol>']
    for lab,L,n in PICK:
        row=[r for r in L if r[0]==n][0]; i,en=row[1],row[3]
        ws=i.split(); blank=' '.join('＿＿' if w in IND else w for w in ws); ans=' '.join(f'<b>{w}</b>' if w in IND else w for w in ws)
        o.append(f'<li><i>{en}</i><br>{blank}<small class="mu">（{lab} 第 {n} 句）</small><details><summary>答案</summary><span class="dvi">{devsent(i)}</span><br>{ans}.</details></li>')
    o.append('</ol></div>')
    return ''.join(o)
