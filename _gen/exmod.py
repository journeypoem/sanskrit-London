import re
# -*- coding: utf-8 -*-
# 按考试题型重组的三个练习模块：六 词形与改数；七 梵译英；八 英译梵
import papers as P
from sents import CH6, CH7, CLASS7, ADD, PACK_OUT6, PACK_OUT7
from sentmod import card
from translit import sent as devsent
from src import S

_ANA=[]
def SRC(kind, detail):
    cls={'真题':'t-chk','教材练习':'t-off','老师材料':'t-off'}[kind]
    return f'<span class="tag {cls}">{kind}</span> <small>{detail}</small>'
PAPERSRC={'2025 年期末':('t2025',),'2026 年期中考试':('t1','t1k'),'2026 年期中补考':('def','defk'),'2025 年期中':('t1old','w5')}
def psrc(name):
    for k,v in PAPERSRC.items():
        if name.startswith(k): return S(*v)
    return ''
def short(name): return name.split('（')[0]
OUT=' <span class="tag t-inf">不在复习包 · 非重点</span>'
EMPH={5,6,7,8}
WILL=' <span class="tag t-new">★ 老师说会考（12-03）</span>'
RAK=' <span class="tag t-off">老师说明：rakṣati 不考（12-03）</span>'
EMT=' <span class="tag t-new">老师课上强调（12-03）</span>'
WED={1,2,3,4,8,9,10}
WEDT=' <span class="tag" style="background:#c0392b;color:#fff">★ 周三课上练 · 英译梵重点（12-06）</span>'
LEGEND=('<p class="note"><b>出处标记</b>：'+SRC('真题','往年考试原题')+'　'+SRC('教材练习','CIS 课本练习，老师布置')+'　'+SRC('老师材料','老师的复习包')+'<br>'
        '<b>答案标记</b>：<span class="tag t-off">老师答案</span> 全部是老师在 Moodle 发布的答案（2025 年期末答案 2026-12-06 发布）。答案都折叠在“显示答案”里。</p>')

def cnt(entries): return sum(len(e[3]) for e in entries)
def summary(rows):
    tot=sum(n for _,n in rows)
    h='<div class="wrap"><table><tr><th>出处</th><th>题数</th></tr>'+''.join(f'<tr><td>{a}</td><td>{n}</td></tr>' for a,n in rows)
    return h+f'<tr><th>合计</th><th>{tot}</th></tr></table></div>'
def prow(kind):
    return [(SRC('真题',short(e[0])+' · '+e[2].split('　')[0]),len(e[3])) for e in P.PARTS[kind]]
def paper_block(entries, W, kind):
    o=[]
    for name,tag,title,items,label in entries:
        part=title.split('　')[0]
        o.append(f'<h4>{SRC("真题", short(name)+" · "+part)} {tag} {psrc(name)}</h4><ol>')
        for it in items:
            if kind=='tf':
                (gd,gi),task,(ad,ai),note=it
                o.append(f'<li><span class="dvi">{gd}</span> → {task}<details><summary>{label}</summary>{W(ad,ai)}<small class="mu">原词 {gi}</small>'+(f'<small class="mu">{note}</small>' if note else '')+'</details></li>')
            else:
                q,a=it
                if kind=='s2e':
                    ias=re.findall(r'<span class="ia">(.*?)</span>',q)
                    q=re.sub(r'<span class="ia">.*?</span>','',q)
                    a=''.join(f'<p><i>{x}</i></p>' for x in ias)+a
                extra=''
                if kind=='s2e' and name.startswith('2025 年期末') and _ANA and items.index(it)<len(_ANA):
                    extra=_ANA[items.index(it)]
                o.append(f'<li>{q}<details><summary>{label}</summary>{a}{extra}</details></li>')
        o.append('</ol>')
    return ''.join(o)

def ex_form(W):
    R=prow('tf')+[(SRC('教材练习','CIS ch. 6 Ex. 4 · 判断格与数'),5)]
    N=sum(n for _,n in R)
    o=[f'<section id="ex-form"><h2>模块六　词形与改数（共 {N} 题）<small>Module 6 · Word forms: transformation and parsing (exam Part 3)</small></h2>',
       '<p class="lead">对应期末第 3 部分“改数”：同一个格，换一个数（2025 年期末只考名词）。所有单个词形的练习都放在这里；词汇默写用模块四的弱词表。</p>',LEGEND,summary(R)]
    o.append(f'<h3 id="ex-tf">6.1　改数真题（{cnt(P.PARTS["tf"])} 题） <small>Transformation (past papers)</small></h3>')
    o.append('<p class="note">2025 年期末的改数题只考名词；三份期中卷考的是动词（人称不变，只改数）。</p>')
    o.append(paper_block(P.PARTS['tf'],W,'tf'))
    o.append('<h3 id="ex-parse">6.2　判断格与数（5 题） <small>Parsing</small></h3>')
    o.append('<p>'+SRC('教材练习','CIS ch. 6 Ex. 4 第 2、7、4、16 句（第 4、5 题为节选）')+' '+S('ex4')+'</p><p class="note">句子是课本原句；格的判断和解释是我按老师答案整理的。</p><ol>')
    for d,i,w in [('बालः ईश्वरस्य <u>गृहे</u> किं करोति ।','bālaḥ īśvarasya <u>gṛhe</u> kiṃ karoti.','gṛha, n.'),('शूरौ युद्धात् <u>मित्रं</u> भरतः ।','śūrau yuddhāt <u>mitraṃ</u> bharataḥ.','mitra, n.'),('शूरौ <u>युद्धात्</u> मित्रं भरतः ।','śūrau <u>yuddhāt</u> mitraṃ bharataḥ.','yuddha, n.'),('बालाः पुरुषस्य <u>वचनानि</u> बोधन्ति ।','bālāḥ puruṣasya <u>vacanāni</u> bodhanti.','vacana, n.'),('ईश्वराः पापानां नराणाम् <u>अश्वान्</u> हरन्ति ।','īśvarāḥ pāpānāṃ narāṇām <u>aśvān</u> haranti.','aśva, m.')]:
        o.append(f'<li>{W(d,i)}<small class="mu">{w}</small></li>')
    o.append('</ol><details><summary>答案 Answers</summary><ol><li>-e：处格单数或中性主宾呼格双数 → 句意“在房子里” → <b>处格单数</b></li><li>-am：中性主/宾格单数 → 主语已是 śūrau → <b>宾格单数</b></li><li><b>从格单数</b>：from the fight</li><li>-āni：中性复数 → 主语是 bālāḥ → <b>宾格复数</b></li><li><b>阳性宾格复数</b>，haranti 的宾语</li></ol></details>')
    o.append('</section>')
    return ''.join(o)

def ex_s2e(W):
    R=prow('s2e')+[(SRC('教材练习','CIS ch. 6 Ex. 4'),len(CH6)),(SRC('教材练习','CIS ch. 7 Ex. 7'),len(CH7)),(SRC('老师材料','复习包附加句'),len(ADD))]
    N=sum(n for _,n in R)
    o=[f'<section id="sentences"><h2>模块七　梵译英（共 {N} 句）<small>Module 7 · Sanskrit → English (exam Part 1)</small></h2>',
       '<p class="lead">对应期末第 1 部分。先做真题，再做 Week 10 写明的两组课本练习（考试范围第 3 项），最后做复习包附加句。</p>',LEGEND,summary(R),
       '<p class="note"><b>2026-12-02 更新</b>：老师的 <i>Final Exam Revision Pack</i> '+S('pack')+' 没有收 Ch. 6 第 18 句和 Ch. 7 第 2、8、10 句（含词汇表外的 iha、pūjayati、rakṣati、jayati），这几句标了'+OUT+'。老师 12 月 3 日课上再次强调：<b>复习包就是全部重点</b>，所以这 4 句可以放到最后或跳过。<br>'
       '<b>课本练习和附加句的用法</b>：先遮住两个下拉，自己译成英文；再打开“逐词分析”核对格、数、人称；最后打开“参考译文”。英文译文用老师复习包的答案；复习包没收的 4 句，Ch. 6 第 18 句用老师的 <i>Chapter 6: Sentences and Key</i>，Ch. 7 第 2、8、10 句用 Ruppel 的 <i>Key to the Exercises</i>。中文译文和逐词分析是我按这些答案整理的。</p>']
    o.append(f'<h3 id="ex-s2e-p">7.1　真题（{cnt(P.PARTS["s2e"])} 句） <small>Past papers</small></h3>')
    
    o.append(paper_block(P.PARTS['s2e'],W,'s2e'))
    o.append('<h3>7.2　Chapter 6, Exercise 4（'+str(len(CH6))+' 句） '+S('ex4','ch6')+'</h3><p>'+SRC('教材练习','CIS ch. 6 Ex. 4，pp. 62–63（考试范围）')+'</p>')
    for n,i,w,en,zh,note in CH6: o.append(card(n,i,w,en,zh,note,OUT if n in PACK_OUT6 else ''))
    o.append('<h3>7.3　Chapter 7, Exercise 7（'+str(len(CH7))+' 句） '+S('ex7','key')+'</h3><p>'+SRC('教材练习','CIS ch. 7 Ex. 7，pp. 78–79（考试范围）')+'</p>')
    o.append('<p class="note">标 <span class="tag t-off">课上讲过</span> 的是老师在 Week 9 列出、课上逐句讲过的 7 句（第 1–4、8–10 句）。</p>')
    for n,i,w,en,zh,note in CH7:
        tag=(' <span class="tag t-off">课上讲过</span>' if n in CLASS7 else '')+(RAK if n==8 else '')+(WILL if n==9 else '')
        o.append(card(n,i,w,en,zh,note,tag))
    o.append('<h3 id="addsent">7.4　复习包附加句（'+str(len(ADD))+' 句） <span class="tag t-new">2026-12-02 新增</span> '+S('pack','w9')+'</h3><p>'+SRC('老师材料','Final Exam Revision Pack 第 4 部分 Additional sentences（第 5–7 句改编自 Coulson）')+'</p>')
    o.append('<p class="note">Week 9 第二节课逐句翻译。词全部来自期末词汇表。</p>')
    o.append('<p class="note">'+EMT+' 第 5–8 句老师 12 月 3 日课上特别强调：第 5–7 句是一组（普通句 → 两种使役句），第 8 句是“从哪里（从格）到哪里（宾格）”。</p>')
    for n,i,w,en,zh,note in ADD: o.append(card(n,i,w,en,zh,note,EMT if n in EMPH else ''))
    o.append('</section>')
    return ''.join(o)

def ex_e2s(W):
    R=prow('e2s')+[(SRC('教材练习','CIS ch. 6 Ex. 4 · 反向练习'),len(CH6)),(SRC('教材练习','CIS ch. 7 Ex. 7 · 反向练习'),len(CH7)),(SRC('老师材料','复习包附加句 · 反向练习'),len(ADD))]
    N=sum(n for _,n in R)
    o=[f'<section id="ex-e2s"><h2>模块八　英译梵（共 {N} 句）<small>Module 8 · English → Sanskrit (exam Part 2)</small></h2>',
       '<p class="lead">对应期末第 2 部分。老师说明：<b>只写天城体，不用写 IAST</b>。练习时也只写天城体。</p>',LEGEND,summary(R)]
    o.append(f'<h3 id="ex-e2s-p">8.1　真题（{cnt(P.PARTS["e2s"])} 句） <small>Past papers</small></h3>')
    o.append(paper_block(P.PARTS['e2s'],W,'e2s'))
    o.append(f'<h3 id="ex-rev">8.2　反向练习：看老师的英文译文，写出梵文原句（{len(CH6)+len(CH7)+len(ADD)} 句） <small>Reverse practice</small></h3>')
    o.append('<p class="note">题目是老师给的英文译文，答案是课本或复习包里的梵文原句，都来自老师材料，没有自编内容。梵文词序比较自由，你写的词序和原句不同也可能是对的，要看格和人称。</p>')
    def block(title,src,rows):
        h=f'<h4>{title}</h4><p>{src}</p><ol>'
        for n,i,en,extra in rows:
            h+=f'<li value="{n}">{en}{extra}<details><summary>显示原句</summary><span class="dvi">{devsent(i)}</span><br><i>{i}.</i></details></li>'
        return h+'</ol>'
    o.append(block(f'Chapter 6, Exercise 4（{len(CH6)} 句）',SRC('教材练习','CIS ch. 6 Ex. 4（英文：老师答案）'),[(n,i,en,OUT if n in PACK_OUT6 else '') for n,i,w,en,zh,note in CH6]))
    o.append(block(f'Chapter 7, Exercise 7（{len(CH7)} 句）',SRC('教材练习','CIS ch. 7 Ex. 7（英文：老师答案；第 2、8、10 句为 Ruppel）'),[(n,i,en,(OUT if n in PACK_OUT7 else '')+(RAK if n==8 else '')+(WILL if n==9 else '')) for n,i,w,en,zh,note in CH7]))
    o.append(block(f'复习包附加句（{len(ADD)} 句）',SRC('老师材料','Final Exam Revision Pack（英文：老师答案）'),[(n,i,en,EMT if n in EMPH else '') for n,i,w,en,zh,note in ADD]))
    o.append('</section>')
    return ''.join(o)

def exmods(W,WI,T):
    global _ANA
    from ana25 import ana
    _ANA=ana(T)
    P.papers(W,WI,T)
    # 2026-12-04：模块七、八只保留 2025 年期末真题（期中卷难度低于期末，已移除）
    for k in ('s2e','e2s'):
        P.PARTS[k][:]=[e for e in P.PARTS[k] if e[0].startswith('2025 年期末')]
    return ex_form(W)+ex_s2e(W)+ex_e2s(W)

# ===== 2026-12-03 重组：每个题型 = ① 真题 ＋ ② 复习包（Final Exam Revision Pack）=====
def _ch7_tag(n):
    return (' <span class="tag t-off">课上讲过</span>' if n in CLASS7 else '')+(RAK if n==8 else '')+(WILL if n==9 else '')
def _plan(kind):
    P6=[r for r in CH6 if r[0] not in PACK_OUT6]; P7=[r for r in CH7 if r[0] not in PACK_OUT7]
    O6=[r for r in CH6 if r[0] in PACK_OUT6]; O7=[r for r in CH7 if r[0] in PACK_OUT7]
    return P6,P7,O6,O7
STRUCT=('<p class="note"><b>本模块结构</b>：① 真题（标明哪份卷子、第几部分）；② 老师复习包 <i>Final Exam Revision Pack</i> 里对应的题目。老师 12 月 3 日课上说复习包就是全部重点。<span class="tag t-new">12-06 更新</span> ③ Week 10 页面写明的课本练习里、复习包没收的 4 句（原来折叠为非重点，现在单独列出）。</p>')

def ex_form(W):
    R=prow('tf'); N=sum(n for _,n in R)
    o=[f'<section id="ex-form"><h2>模块六　变换（真题 {N} 题）<small>Module 6 · Forms (exam Part 3)</small></h2>',
       '<p class="lead">对应期末第 3 部分。<span class="tag t-new">12-06 更新</span> <span class="tag t-off">老师说明</span> 今年 <b>10 题、30 分</b>：<b>5 个动词 ＋ 5 个名词或形容词</b>，每题 3 分；可能换数、换人称（动词）或换格（名词、形容词）。</p>'
       '<p class="note"><b>和旧版的区别</b>：原来这里写“同一个格（人称），换一个数；2025 年期末只考名词”。今年<b>动词也考</b>，而且不只换数。往年真题<b>只有换数</b>：名词 6 题（2025 期末）、动词 18 题（三份期中卷）——动词这 18 题今年正好用得上。</p>',LEGEND,summary(R)]
    o.append(f'<h3 id="ex-tf">① 真题（{cnt(P.PARTS["tf"])} 题：名词 6 ＋ 动词 18）</h3>')
    o.append('<p class="note">2025 年期末考名词（同一个格，换数）；三份期中卷考动词（人称不变，只换数）。</p>')
    o.append(paper_block(P.PARTS['tf'],W,'tf'))
    o.append('<h3>② 期中考试（First In-Class Test）复习讲义里的变换例题</h3>'
      '<p class="note"><b>注意</b>：这是老师为<b>期中考试</b>（2026-10-29）发的复习讲义 <i>Revision for First In-Class Test</i>（Moodle Week 3），不是期末复习包。两个例题里，<b>गच्छावः → गच्छामि 就是 2026 年期中补考 Part 3 的原题</b>（见上面 ① 真题）；गच्छति → गच्छन्ति 只是讲义里的例子，期中卷没有考。</p>'
      '<p>'+SRC('老师材料','Revision for First In-Class Test（期中复习讲义）')+' 讲义末尾 <i>Exercise on form transformation</i>：<i>Change number for a given form, using verbs from the list in this handout.</i> 老师只给了两个例子：</p><ol>'
      '<li>'+W('गच्छति','gacchati')+' → 复数 singular → plural'+'<details><summary>显示老师答案</summary>'+W('गच्छन्ति','gacchanti')+'<small class="mu">3rd sg → 3rd pl</small></details></li>'
      '<li>'+W('गच्छावः','gacchāvaḥ')+' → 单数 dual → singular'+'<details><summary>显示老师答案</summary>'+W('गच्छामि','gacchāmi')+'<small class="mu">1st du → 1st sg（＝ 2026 年期中补考 Part 3 原题）</small></details></li></ol>'
      '<p>'+SRC('老师材料','Final Exam Revision Pack')+' 期末复习包里<b>没有变换练习题</b>，只有做变换要用的表：现在时变位表（→ 表 1.1、1.2）和 a 词干变格表（→ 2.0 词尾总表、表 2.1），以及卷舌化形式（→ 表 2.2）。复习包词汇表里的 <b>24 个动词</b>（另有 4 个使役形式，→ 模块四）都可能被考，练习时任选一个形式，按表换数、换人称。</p>')
    o.append('<h3>③ 今年新增、往年没有真题的两种 <span class="tag t-new">12-06 更新</span></h3>'
      '<p class="note"><b>动词换人称</b>：人称变、数不变（或按题目同时变），查表 1.1 的词尾行。<b>名词、形容词换格</b>：数不变，按题目换到另一个格，查表 2.1a、2.1b，最后检查卷舌化。老师没有出过这两种的例题，这里只给方法，不自己出题。</p>')
    o.append('</section>')
    return ''.join(o)

def ex_s2e(W):
    P6,P7,O6,O7=_plan('s2e')
    R=prow('s2e')+[(SRC('老师材料','复习包 Ch. 6 Ex. 4'),len(P6)),(SRC('老师材料','复习包 Ch. 7 Ex. 7'),len(P7)),(SRC('老师材料','复习包附加句'),len(ADD))]
    N=sum(n for _,n in R)
    o=[f'<section id="sentences"><h2>模块七　梵译英（共 {N} 句）<small>Module 7 · Sanskrit → English (exam Part 1)</small></h2>',
       '<p class="lead">对应期末第 1 部分。题目只给天城体。<span class="tag t-new">12-06 更新</span> 今年 <b>5 句、55 分</b>（4 短句各 10 分 ＋ 1 长句 15 分），2025 年是 3 句 46 分。</p>',STRUCT,LEGEND,summary(R),
       '<p class="note"><b>用法</b>：先遮住两个下拉，自己译成英文；再打开“逐词分析”核对格、数、人称；最后打开“参考译文”（英文是老师复习包的答案；中文和逐词分析是我按答案整理的）。</p>']
    o.append(f'<h3 id="ex-s2e-p">① 2025 年期末真题（{cnt(P.PARTS["s2e"])} 句）</h3><p class="note">2025 年期末第 1、2 题的逐词分析附在各自答案下。</p>')
    o.append(paper_block(P.PARTS['s2e'],W,'s2e'))
    o.append(f'<h3>② 复习包（{len(P6)+len(P7)+len(ADD)} 句） '+S('pack')+'</h3>')
    o.append(f'<h4>Chapter 6, Exercise 4（{len(P6)} 句） '+S('ex4','ch6')+'</h4>')
    for n,i,w,en,zh,note in P6: o.append(card(n,i,w,en,zh,note))
    o.append(f'<h4>Chapter 7, Exercise 7（{len(P7)} 句） '+S('ex7')+'</h4><p class="note">标 <span class="tag t-off">课上讲过</span> 的是老师 Week 9 课上逐句讲过的句子。</p>')
    for n,i,w,en,zh,note in P7: o.append(card(n,i,w,en,zh,note,_ch7_tag(n)))
    o.append(f'<h4 id="addsent">附加句 Additional sentences（{len(ADD)} 句） '+S('pack','w9')+'</h4>')
    o.append('<p class="note">'+EMT+' 第 5–8 句老师 12 月 3 日课上特别强调：第 5–7 句是一组（普通句 → 两种使役句），第 8 句是“从哪里（从格）到哪里（宾格）”。</p>')
    for n,i,w,en,zh,note in ADD: o.append(card(n,i,w,en,zh,note,EMT if n in EMPH else ''))
    o.append(f'<h3 id="ex-w10-s2e">③ Week 10 考试范围、复习包未收（{len(O6)+len(O7)} 句）</h3>'+W10NOTE('梵译英'))
    for n,i,w,en,zh,note in O6: o.append(card(f'（来源：CIS Ch. 6 Ex. 4 #{n} · 老师 Chapter 6: Sentences and Key）',i,w,en,zh,note,W10OUT))
    for n,i,w,en,zh,note in O7: o.append(card(f'（来源：CIS Ch. 7 Ex. 7 #{n} · Ruppel Key）',i,w,en,zh,note,W10OUT+_ch7_tag(n)))
    o.append('</section>')
    return ''.join(o)

def ex_e2s(W):
    P6,P7,O6,O7=_plan('e2s')
    R=prow('e2s')+[(SRC('老师材料','复习包 Ch. 6 Ex. 4 · 反向'),len(P6)),(SRC('老师材料','复习包 Ch. 7 Ex. 7 · 反向'),len(P7)),(SRC('老师材料','复习包附加句 · 反向'),len(ADD))]
    N=sum(n for _,n in R)
    o=[f'<section id="ex-e2s"><h2>模块八　英译梵（共 {N} 句）<small>Module 8 · English → Sanskrit (exam Part 2)</small></h2>',
       '<p class="lead">对应期末第 2 部分。老师说明：<b>只写天城体，不用写 IAST</b>。<span class="tag t-new">12-06 更新</span> 今年<b>只有 1 句、15 分</b>（2025 年是 3 句 42 分）；只用词汇表的词，和复习包句子<b>非常像</b>——所以 ② 复习包句子是重点。</p>',STRUCT,LEGEND,summary(R)]
    o.append(f'<h3 id="ex-e2s-p">① 2025 年期末真题（{cnt(P.PARTS["e2s"])} 句）</h3>')
    o.append(paper_block(P.PARTS['e2s'],W,'e2s'))
    o.append(f'<h3 id="ex-rev">② 复习包：看老师的英文，写出梵文原句（{len(P6)+len(P7)+len(ADD)} 句） '+S('pack')+'</h3>')
    o.append('<p class="note">复习包没有专门的英译梵题；这里把复习包的句子反过来用：题目是老师给的英文译文，答案是复习包的梵文原句。梵文词序比较自由，你写的词序和原句不同也可能对，关键看格、数、人称。</p>')
    def block(title,rows):
        h=f'<h4>{title}</h4><ol>'
        for n,i,en,extra in rows:
            h+=f'<li value="{n}">{en}{extra}<details><summary>显示原句</summary><span class="dvi">{devsent(i)}</span><br><i>{i}.</i></details></li>'
        return h+'</ol>'
    o.append(block(f'Chapter 6, Exercise 4（{len(P6)} 句）',[(n,i,en,'') for n,i,w,en,zh,note in P6]))
    o.append(block(f'Chapter 7, Exercise 7（{len(P7)} 句）',[(n,i,en,_ch7_tag(n)) for n,i,w,en,zh,note in P7]))
    o.append(block(f'附加句（{len(ADD)} 句）',[(n,i,en,EMT if n in EMPH else '') for n,i,w,en,zh,note in ADD]))
    o.append(f'<details><summary>复习包没收的 {len(O6)+len(O7)} 句（非重点，点开）</summary>')
    o.append(block('Ch. 6 / Ch. 7',[(n,i,en,OUT) for n,i,w,en,zh,note in O6]+[(n,i,en,_ch7_tag(n)) for n,i,w,en,zh,note in O7]))
    o.append('</details></section>')
    return ''.join(o)

# 2026-12-03：模块八只保留真题（复习包没有英译梵题）
def ex_e2s(W):
    R=prow('e2s'); N=sum(n for _,n in R)
    o=[f'<section id="ex-e2s"><h2>模块八　英译梵（共 {N} 句）<small>Module 8 · English → Sanskrit (exam Part 2)</small></h2>',
       '<p class="lead">对应期末第 2 部分。老师说明：<b>只写天城体，不用写 IAST</b>。复习包里没有英译梵题，本模块只用真题。</p>',LEGEND,summary(R)]
    o.append(f'<h3 id="ex-e2s-p">真题（{cnt(P.PARTS["e2s"])} 句）</h3>')
    o.append(paper_block(P.PARTS['e2s'],W,'e2s'))
    o.append('</section>')
    return ''.join(o)

# 2026-12-03：模块八恢复 ②（复习包句子反过来用，老师没有指定方向）
def ex_e2s(W):
    P6,P7,O6,O7=_plan('e2s')
    R=prow('e2s')+[(SRC('老师材料','复习包 Ch. 6 Ex. 4 · 反过来用'),len(P6)),(SRC('老师材料','复习包 Ch. 7 Ex. 7 · 反过来用'),len(P7)),(SRC('老师材料','复习包附加句 · 反过来用'),len(ADD))]
    N=sum(n for _,n in R)
    o=[f'<section id="ex-e2s"><h2>模块八　英译梵（共 {N} 句）<small>Module 8 · English → Sanskrit (exam Part 2)</small></h2>',
       '<p class="lead">对应期末第 2 部分。老师说明：<b>只写天城体，不用写 IAST</b>。<span class="tag t-new">12-06 更新</span> 今年<b>只有 1 句、15 分</b>（2025 年是 3 句 42 分）；只用词汇表的词，和复习包句子<b>非常像</b>——所以 ② 复习包句子是重点。</p>',STRUCT,LEGEND,summary(R)]
    o.append(f'<h3 id="ex-e2s-p">① 2025 年期末真题（{cnt(P.PARTS["e2s"])} 句）</h3>')
    o.append(paper_block(P.PARTS['e2s'],W,'e2s'))
    o.append(f'<h3 id="ex-rev">② 复习包句子反过来用（老师没有指定方向）（{len(P6)+len(P7)+len(ADD)} 句） '+S('pack')+'</h3>')
    o.append('<p class="note">复习包第 2–4 部分每句都是“天城体 ＋ IAST ＋ 老师英译”三行并排，没有写翻译方向。这里题目用老师的英文，答案用复习包的梵文原句，都来自老师材料。2025 年期末英译梵三句就是从这些句子改编的（见 5.3）。梵文词序比较自由，词序不同也可能对，关键看格、数、人称。</p>')
    def block(title,rows):
        h=f'<h4>{title}</h4><ol>'
        for n,i,en,extra in rows:
            h+=f'<li value="{n}">{en}{extra}<details><summary>显示原句</summary><span class="dvi">{devsent(i)}</span><br><i>{i}.</i></details></li>'
        return h+'</ol>'
    o.append(block(f'Chapter 6, Exercise 4（{len(P6)} 句）',[(n,i,en,'') for n,i,w,en,zh,note in P6]))
    o.append(block(f'Chapter 7, Exercise 7（{len(P7)} 句）',[(n,i,en,_ch7_tag(n)) for n,i,w,en,zh,note in P7]))
    o.append(block(f'附加句（{len(ADD)} 句）',[(n,i,en,EMT if n in EMPH else '') for n,i,w,en,zh,note in ADD]))
    o.append(f'<details><summary>复习包没收的 {len(O6)+len(O7)} 句（非重点，点开）</summary>')
    o.append(block('Ch. 6 / Ch. 7',[(n,i,en,OUT) for n,i,w,en,zh,note in O6]+[(n,i,en,_ch7_tag(n)) for n,i,w,en,zh,note in O7]))
    o.append('</details></section>')
    return ''.join(o)

# ===== 2026-12-04：模块七、八 ② 复习包句子按重要性排序，统一编号 1–34 =====
from rank import ranked
def SRCL(ch,n):
    return {'Ch. 6':f'（来源：复习包 · CIS Ch. 6 Ex. 4 #{n}）','Ch. 7':f'（来源：复习包 · CIS Ch. 7 Ex. 7 #{n}）','附加':f'（来源：复习包 · 附加句 #{n}）'}[ch]
W10OUT=' <span class="tag t-new">Week 10 考试范围 · 复习包未收</span>'
def W10NOTE(dir_):
    return ('<p class="note" style="border-left:4px solid #c0392b"><span class="tag t-new">12-06 更新</span> <span class="tag t-off">老师说明 · Week 10 页面</span> '
      'Moodle Week 10（Session 2）老师写明期末要复习的句子是：<i>exercise 4, pp. 62–63 (Chapter 6) and exercise 7, pp. 78–79 (Chapter 7)</i>。'
      '复习包收了其中 24 句（已在 ②），<b>下面 4 句复习包没收，但在 Week 10 写明的范围里</b>，所以原来折叠为“非重点”的做法改掉，单独列出。'
      '答案来源：Ch. 6 #18 用老师的 <i>Chapter 6: Sentences and Key</i>；Ch. 7 #2、8、10 用 Ruppel 的 <i>Key to the Exercises</i>（老师在 Week 9 发布）。'
      '这 4 句含词汇表外的词 iha、pūjayati、rakṣati、jayati；老师说英译梵只用词汇表的词，所以它们更可能出现在'+dir_+'。</p>')
MOD25=' <span class="tag t-chk">2025 期末原型</span>'
ORDER_NOTE=('<p class="note"><b>排序（梵译英，保留 12-04 的原排序）</b>：34 句按重要性从高到低统一编号。① <span class="tag t-new">★ 老师说会考</span>（Ch. 7 第 9 句）→ '
  '② <span class="tag t-new">老师课上强调</span>（附加句第 5–8 句，按原顺序）→ ③ <span class="tag t-chk">2025 期末原型</span>（2025 年期末题目改编自这些句子，见 5.3 表 5.3）→ '
  '④ 其余按包含的常考句型数（表 5.2）、再按“高频词合计”排序。“高频词合计”＝句中每个词在复习包和 2025 期末里出现次数之和（表 5.1 的“合计”），越大说明句子里的词越常考。'
  '周三课上练的 7 句在这里只加标签 <span class="tag" style="background:#c0392b;color:#fff">★ 周三课上练</span>，位置不变。'
  '<span class="tag t-new">12-06 说明</span> 模块八英译梵的排序和这里不同（周三 7 句排第 1–7），所以两个模块的编号不一样，请按括号里的原出处对照。</p>')
ORDER_NOTE_E2S=('<p class="note"><b>排序（英译梵，12-06 调整）</b>：① <span class="tag" style="background:#c0392b;color:#fff">★ 周三课上练 · 英译梵重点</span>（附加句第 1、2、3、4、8、9、10 句，按原顺序，第 1–7 号。老师在 Moodle Week 10 指定周三课上把这 7 句译成梵语，并说期末英译梵只用词汇表的词、和复习包句子<b>非常像</b>）→ '
  '② <span class="tag t-new">★ 老师说会考</span>（Ch. 7 第 9 句，第 8 号）→ ③ <span class="tag t-new">老师课上强调</span>（附加句第 5–7 句，12-03）→ ④ <span class="tag t-chk">2025 期末原型</span> → ⑤ 其余按常考句型数、高频词合计排序（同模块七）。'
  '模块七梵译英保留原排序，所以两个模块编号不同，请按括号里的原出处对照。</p>')
def _tags(ch,n):
    t=''
    if (ch,n)==('Ch. 7',9): t+=WILL
    if ch=='附加' and n in WED: t+=WEDT
    if ch=='附加' and n in EMPH: t+=EMT
    if ch=='Ch. 7': t+=(' <span class="tag t-off">课上讲过</span>' if n in CLASS7 else '')
    return t
def ex_s2e(W):
    P6,P7,O6,O7=_plan('s2e'); RK=ranked('s2e')
    R=prow('s2e')+[(SRC('老师材料','复习包 34 句（按重要性排序）'),len(RK)),(SRC('教材练习','Week 10 范围 · 复习包未收（CIS Ch. 6 #18、Ch. 7 #2、8、10）'),len(O6)+len(O7))]
    N=sum(n for _,n in R)
    o=[f'<section id="sentences"><h2>模块七　梵译英（共 {N} 句）<small>Module 7 · Sanskrit → English (exam Part 1)</small></h2>',
       '<p class="lead">对应期末第 1 部分。题目只给天城体。<span class="tag t-new">12-06 更新</span> 今年 <b>5 句、55 分</b>（4 短句各 10 分 ＋ 1 长句 15 分），2025 年是 3 句 46 分。</p>',STRUCT,LEGEND,summary(R),
       '<p class="note"><b>用法</b>：先遮住两个下拉，自己译成英文；再打开“逐词分析”核对格、数、人称；最后打开“参考译文”（英文是老师复习包的答案；中文和逐词分析是我按答案整理的）。</p>']
    o.append(f'<h3 id="ex-s2e-p">① 2025 年期末真题（{cnt(P.PARTS["s2e"])} 句）</h3><p class="note">2025 年期末第 1、2 题的逐词分析附在各自答案下。</p>')
    o.append(paper_block(P.PARTS['s2e'],W,'s2e'))
    o.append(f'<h3 id="ex-pack-s2e">② 复习包（{len(RK)} 句，按重要性排序） '+S('pack')+'</h3>'+ORDER_NOTE)
    for k,ch,r,note in RK:
        n,i,w,en,zh,nt=r
        head=f'{k}　<small>{SRCL(ch,n)}</small>'
        o.append(card(head,i,w,en,zh,nt,_tags(ch,n)+f'<br><small class="mu">排序依据：{note}</small>'))
    o.append(f'<h3 id="ex-w10-s2e">③ Week 10 考试范围、复习包未收（{len(O6)+len(O7)} 句）</h3>'+W10NOTE('梵译英'))
    for n,i,w,en,zh,note in O6: o.append(card(f'（来源：CIS Ch. 6 Ex. 4 #{n} · 老师 Chapter 6: Sentences and Key）',i,w,en,zh,note,W10OUT))
    for n,i,w,en,zh,note in O7: o.append(card(f'（来源：CIS Ch. 7 Ex. 7 #{n} · Ruppel Key）',i,w,en,zh,note,W10OUT+_ch7_tag(n)))
    o.append('</section>')
    return ''.join(o)
def ex_e2s(W):
    P6,P7,O6,O7=_plan('e2s'); RK=ranked('e2s')
    R=prow('e2s')+[(SRC('老师材料','复习包 34 句 · 反过来用（按重要性排序）'),len(RK)),(SRC('教材练习','Week 10 范围 · 复习包未收（CIS Ch. 6 #18、Ch. 7 #2、8、10）'),len(O6)+len(O7))]
    N=sum(n for _,n in R)
    o=[f'<section id="ex-e2s"><h2>模块八　英译梵（共 {N} 句）<small>Module 8 · English → Sanskrit (exam Part 2)</small></h2>',
       '<p class="lead">对应期末第 2 部分。老师说明：<b>只写天城体，不用写 IAST</b>。<span class="tag t-new">12-06 更新</span> 今年<b>只有 1 句、15 分</b>（2025 年是 3 句 42 分）；只用词汇表的词，和复习包句子<b>非常像</b>——所以 ② 复习包句子是重点。</p>',STRUCT,LEGEND,summary(R)]
    o.append(f'<h3 id="ex-e2s-p">① 2025 年期末真题（{cnt(P.PARTS["e2s"])} 句）</h3>')
    o.append(paper_block(P.PARTS['e2s'],W,'e2s'))
    o.append(f'<h3 id="ex-rev">② 复习包句子反过来用（{len(RK)} 句，按重要性排序；老师没有指定方向） '+S('pack')+'</h3>')
    o.append('<p class="note" style="border-left:4px solid #c0392b"><span class="tag t-new">12-06 更新</span> <span class="tag t-off">老师说明</span> 周三（12-09）两小时课全部练英译梵，要带复习包。要译的是附加句第 1、2、3、4、8、9、10 句（下面第 1–7 号，标 ★ 周三课上练）。老师原话的意思：<b>先自己译，再对照复习包</b>。</p>')
    o.append('<p class="note">复习包每句都是“天城体 ＋ IAST ＋ 老师英译”三行并排，没有写翻译方向。这里题目用老师的英文，答案用复习包的梵文原句。梵文词序比较自由，词序不同也可能对，关键看格、数、人称。</p>'+ORDER_NOTE_E2S)
    o.append('<ol>')
    for k,ch,r,note in RK:
        n,i,w,en,zh,nt=r
        alt=('<br><small class="mu">周三课上（Moodle）的英文写法：<i>The child thinks that happiness comes from knowledge.</i></small>' if (ch,n)==('附加',2) else '')
        o.append(f'<li value="{k}"><small class="mu">{SRCL(ch,n)}</small>{_tags(ch,n)} {en}{alt}<br><small class="mu">排序依据：{note}</small><details><summary>显示原句</summary><span class="dvi">{devsent(i)}</span><br><i>{i}.</i></details></li>')
    o.append('</ol>')
    o.append(f'<h3 id="ex-w10-e2s">③ Week 10 考试范围、复习包未收（{len(O6)+len(O7)} 句）</h3>'+W10NOTE('梵译英而不是英译梵（这里仍列出，供反过来练）')+'<ol>')
    for n,i,w,en,zh,note in O6:
        o.append(f'<li><small class="mu">（来源：CIS Ch. 6 Ex. 4 #{n} · 老师 Chapter 6: Sentences and Key）</small>{W10OUT} {en}<details><summary>显示原句</summary><span class="dvi">{devsent(i)}</span><br><i>{i}.</i></details></li>')
    for n,i,w,en,zh,note in O7:
        o.append(f'<li><small class="mu">（来源：CIS Ch. 7 Ex. 7 #{n} · Ruppel Key）</small>{W10OUT}{_ch7_tag(n)} {en}<details><summary>显示原句</summary><span class="dvi">{devsent(i)}</span><br><i>{i}.</i></details></li>')
    o.append('</ol></section>')
    return ''.join(o)
