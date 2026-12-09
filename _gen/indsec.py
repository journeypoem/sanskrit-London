# -*- coding: utf-8 -*-
# 表 3.3 不变词：位置与记忆（合并版）
from indpos import collect, cell
from inddrill import PICK, IND
import sents
from translit import sent as devsent, dev
def B(x): return f'<b>{x}</b>'
ROWS=[
('① 开头型','句子从它开始吗？<br><small>遇到呼格：退到呼格后面</small>',[
 ('api','अपि','一般疑问','句首；有呼格时放在呼格后','<b>api</b> naraḥ aśvaḥ ca vyāghrān paśyataḥ（Ch. 6 #15）<br>śūrāḥ narāḥ <b>api</b> siṃhau vane paśyatha（Ch. 6 #12，呼格后）'),
 ('kim','किम्','为什么','句首；有呼格时放在呼格后<br><small>kim 作“什么”时见③</small>','bālau <b>kim</b> atra tiṣṭhathaḥ（Ch. 7 #4，呼格后）'),
 ('tatra','तत्र','那里','句首或分句首','<b>tatra</b> vane putraḥ phalāni vindati（附加 #1）'),
 ('atra','अत्र','这里','多在句首或分句首（真题 5 次全是）；也可在句中','devaḥ <b>atra</b> vane iti bālaḥ bodhati（Ch. 6 #8）'),
 ('evam','एवम्','如此','句首；后接辅音写 evaṃ','<b>evaṃ</b> nṛpaḥ ślokān likhati（附加 #4）<br><small>记忆钩子（非考试材料）：如是我闻 ＝ <span class="dvi">एवं मया श्रुतम्</span> <b>evaṃ</b> mayā śrutam，“如是”就是 evaṃ，也在句首。</small>')]),
('② 跟班型','它跟在谁后面？',[
 ('ca','च','和','后置，<b>不能放在最前</b>：通常跟在被连接的<b>第二项的第一个词</b>后（第二项只有一个词时就在它后面；连接两个分句时跟在第二个分句的第一个词后），也可以更靠后（CIS）。连接的两个名词格相同','naraḥ aśvaḥ <b>ca</b>（Ch. 6 #15）<br>… gṛhāṇi <b>ca</b> lumpanti（Ch. 6 #16）'),
 ('vā','वा','或','后置，<b>不能放在最前</b>：跟在<b>最后一个选项</b>后','śūrāṇi pāpāni <b>vā</b>（Ch. 6 #10）'),
 ('tu','तु','但','后置：跟在<b>所在分句的第一个词</b>后（老师期中答案）。<b>na tu</b> gacchati、tatra <b>tu na</b> gacchati 都对','dūtaḥ <b>tu</b> duḥkham eva vindati（附加 #1）'),
 ('eva','एव','只、正是','跟在<b>要强调的词</b>后；位置决定意思','vṛkṣe <b>eva</b> phalāni paśyāmi“只在树上”（Ch. 6 #17）'),
 ('iva','इव','像','跟在<b>比较对象</b>后，比较双方同格','bālāḥ <b>iva</b> priyāḥ（Ch. 6 #9）'),
 ('prati','प्रति','朝向（＋宾格）','跟在<b>宾格名词</b>后；修饰这个名词的词放在名词前：nṛpasya gṛhaṃ <b>prati</b>“朝国王的房子”','nagaraṃ <b>prati</b>（Ch. 6 #11）'),
 ('saha','सह','和……一起（＋具格）','跟在<b>具格名词</b>后；修饰语放在名词前：nṛpasya putraiḥ <b>saha</b>。具格单独也能表示“和……一起”，但<b>考试加 saha</b>（老师建议）','mitreṇa <b>saha</b>（Ch. 7 #5）<br><small class="mu">仅作了解（老师邮件里的长例）：<span class="dvi">शूरस्य नृपस्य पापैः पुत्रैः सह</span> śūrasya nṛpasya pāpaiḥ putraiḥ <b>saha</b>，<i>with the brave king’s evil sons</i>。形容词和名词保持一致：śūrasya 配 nṛpasya（阳性属格单数），pāpaiḥ 配 putraiḥ（阳性具格复数）。</small>'),
 ('iti','इति','（引语结束）','跟在<b>引语最后一个词</b>后；模板：“引语” iti ＋ 谁 ＋ 想／知道。iti 不是分号：前面的分句就是后面动词的内容，英文译成 <i>that</i> 从句','vedāt sukhaṃ bhavati <b>iti</b> bālaḥ cintayati（附加 #2）<br>siṃhāḥ aśvān prati dravanti <b>iti</b> bālāḥ paśyanti → <i>The children see that the lions are running towards the horses.</i>（老师邮件例句）')]),
('③ 动词前型','它贴在动词前吗？',[
 ('na','न','不','<b>不是后置词</b>，一般放在<b>动词前</b>（Goldman §6.21）；也常见 na tu ＋ 动词、na ca ＋ …','… vacanāni <b>na</b> smarati（Ch. 6 #13）'),
 ('kim（什么）','किम्','什么','作宾语，像宾语一样放在动词前','gṛhe <b>kiṃ</b> karoti（Ch. 6 #2）'),
 ('punar','पुनर्','再次','动词前','aśvān ca <b>punar</b> muñcati（附加 #3）')]),
]
from vdata import IND as VIND
GL={}
for _c,_items in VIND:
    for _d,_i,_zh,_en,_rd,_hk,_m in _items: GL[_i]=(_zh,_en,_rd,_hk,_m)
def _split_hk(hk):
    k=hk.find('<details')
    return (hk,'') if k<0 else (hk[:k],hk[k:])
def indsec(W,WI):
    occ=collect(W,WI)
    ITIDET=''
    o=['<h3 id="ind">表 3.3　不变词的位置（期末词汇表全部 15 个） <small>Indeclinables: where they go</small></h3>',
       '<p class="note"><b>只分三类，每类问一个问题。</b>第二栏是期末词汇表的官方词义（英文逐字照录）；<span class="tag t-off">已掌握</span> 沿用期中标记。例句全部来自复习包；最后一栏是 4 套真题里的逐题位置（点开）：梵译英用原题，英译梵用老师答案（2025 年期末答案 12-06 发布，已计入）。位置按分句算。</p>',
        '<h4>后置词和 na 的位置 <span class="tag t-new">12-09 核对</span></h4><div class="wrap"><table><tr><th>词</th><th>规则</th><th>依据</th></tr><tr><td><b>ca、vā</b></td><td>后置：<b>不能放在最前</b>；通常跟在第一个词后面，也可以更靠后（atra <b>ca</b> na viśanti ／ atra na viśanti <b>ca</b>）</td><td>CIS 第 3 章脚注；期中复习讲义 Ex. 4 f)</td></tr><tr><td><b>na</b></td><td><b>不是后置词</b>，一般放在<b>动词前</b></td><td>CIS 第 3 章词汇；Goldman §6.21</td></tr><tr><td><b>tu</b></td><td>也是后置词，<b>跟在所在分句的第一个词后面</b>：<b>na tu</b> gacchati、tatra <b>tu na</b> gacchati 都对</td><td>老师期中考试答案（<i>since tu follows the first word of its clause</i>）；CIS 第 3 章</td></tr></table></div><p><small class="mu">CIS 第 3 章脚注原文：<i>A postposed element may be put behind the first word in a phrase or sense unit, or follow later on, but may not come first.</i> 词汇表里 ca、vā、tu 标了 <i>(postposed)</i>，na 没有标。Goldman §6.21：na <i>is inserted into the clause, normally before the finite verb</i>。</small></p>',
       '<div class="wrap"><table><tr><th>类型</th><th>词 · 官方词义（期末词汇表）</th><th>位置（跟谁）</th><th>复习包例句</th><th>4 套真题（点开）</th><th>读音 · 记法</th></tr>']
    for typ,q,items in ROWS:
        for k,(w,d,zh,pos,ex) in enumerate(items):
            key=w.split('（')[0]
            real=cell(occ,key) if (key in occ and w!='kim（什么）' and occ.get(key)) else ('<small class="mu">见上一行 kim</small>' if w=='kim（什么）' else '<small class="mu">4 套真题都没出现</small>')
            head=f'<td rowspan="{len(items)}"><b>{typ}</b><br><small>{q}</small></td>' if k==0 else ''
            g=GL.get(key)
            if g and w!='kim（什么）':
                hk,det=_split_hk(g[3]); 
                if det: ITIDET=det.replace('<details style="margin-top:6px">','<details id="iti-detail">',1)
                OKB=' <span class="tag t-off">已掌握</span>' if g[4] else ''
                wcell=f'<span class="dvi">{d}</span> {w}{OKB}<br><small>{g[0]}</small><br><small class="mu">{g[1]}</small>'
                mcell=f'{g[2]}<br><small>{hk}</small>' if hk else g[2]
            else:
                wcell=f'<span class="dvi">{d}</span> {w}<br><small>{zh}</small>'; mcell=''
            o.append(f'<tr>{head}<td>{wcell}</td><td>{pos}</td><td>{ex}</td><td>{real}</td><td>{mcell}</td></tr>')
    o.append('</table></div>')
    if ITIDET: o.append(ITIDET)
    o.append('<p class="note"><b>kim 看意思，拿不准先看动词</b>：动词需要宾语却没有 → “什么”（kiṃ karoti；īśvara kim icchasi）；已有宾语或不需要宾语 → “为什么”（bālau kim atra tiṣṭhathaḥ）。kim 在句首偶尔也标记一般疑问句（kiṃ tatra gacchati），靠上下文判断；英译梵写一般疑问句用 api。</p>')
    # 借中英文
    o.append('<h4>借中文、英文来记</h4><ul>'
      '<li><b>na、tu ＝ 中文“不”“却”</b>：atra viśati tatra <b>tu na</b> gacchati ＝ 这里进，那里<b>却不</b>去（2026 期中老师答案）。唯一不同：分句以 na 开头时说 <b>na tu</b>（“不却”）。</li>'
      '<li><b>api、kim ＝ 英文 Do、Why</b>：英文译句里 Do / Why 在哪，api / kim 就在哪；呼格在前时英文也是 <i>Masters, do you …? / Children (du.), why …?</i></li>'
      '<li><b>iti ＝ 文言“云”</b>：放在引语后面，然后才接“知道 / 想”。</li>'
      '<li><b>ca、vā ＝ 中文列举末尾的“等”</b>：挂在第二项后面，不像英文 and / or 夹在中间。</li></ul>')
    o.append('<p class="note"><b>口诀</b>：问头不贴动，但字坐第二；和或跟在后，iti 把门关；呼格先开口，问号往后让。</p>')
    # 放回练习
    o.append('<h4>放回练习（复习包原句） <span class="tag t-new">2026-12-03</span></h4><p>不变词拿掉了，看英文（老师答案）放回 ＿＿。每填一个，先说出它属于哪一类、跟在谁后面。</p><ol>')
    for lab,L,n in PICK:
        row=[r for r in L if r[0]==n][0]; i,en=row[1],row[3]
        ws=i.split(); blank='<span class="dvi">'+' '.join('＿＿' if w in IND else dev(w) for w in ws)+' ।</span>'; ans=' '.join(f'<b>{w}</b>' if w in IND else w for w in ws)
        o.append(f'<li><i>{en}</i><br>{blank}<small class="mu">（{lab} 第 {n} 句）</small><details><summary>答案</summary><span class="dvi">{devsent(i)}</span><br>{ans}.</details></li>')
    o.append('</ol>')
    o.append('<p class="note"><b>写完英译梵的“三扫”</b>（30 秒）：① 句首：疑问句有没有 api / kim？有呼格时是不是在呼格后？② 动词：na 是否贴着动词？but 有没有写 tu、是不是分句第 2 个词？③ 连接：and / or 有没有 ca / vā、是不是挂在第二项后？that 从句有没有 iti？</p>')
    return ''.join(o)
