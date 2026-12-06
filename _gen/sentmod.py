from sents import CH6, CH7, CLASS7, ADD, PACK_OUT6, PACK_OUT7
from translit import sent as devsent
from src import S

def card(n, iast, words, en, zh, note, extra_tag=''):
    rows=''.join(f'<tr><td><b>{w}</b></td><td>{d}</td><td>{g}</td><td>{gr}</td><td>{f}</td></tr>' for w,d,g,gr,f in words)
    t=(f'<div class="sent"><div class="sn">{n}{extra_tag}</div>'
       f'<div class="dvi sd">{devsent(iast)}</div>'
       '<details><summary>逐词分析 <small>Word-by-word</small></summary><div class="wrap"><table>'
       '<tr><th>词</th><th>词典形</th><th>词义</th><th>语法形式</th><th>句中作用</th></tr>'
       f'{rows}</table></div></details>'
       f'<details><summary>答案：IAST ＋ 参考译文 <small>Transliteration &amp; translation</small></summary><p><i>{iast}.</i></p><p>{en}</p><p>{zh}</p>'
       + (f'<p class="note">{note}</p>' if note else '') + '</details></div>')
    return t

def sentences():
    o=['<section id="sentences"><h2>考试句子<small>Exam sentences · CIS Ch. 6 Ex. 4, Ch. 7 Ex. 7 &amp; Revision Pack</small></h2>',
       '<p><span class="tag t-off">官方</span>Week 10 写明的考试范围第 3 项：Exercise 4, pp. 62–63（Chapter 6）和 Exercise 7, pp. 78–79（Chapter 7）。下面是这两组练习的全部原句。</p>',
       '<p class="note"><b>2026-12-02 更新</b>：老师在 Moodle 发布了 <i>Final Exam Revision Pack</i> '+S('pack')+'，把两章句子和答案、10 个附加句合在一起。复习包<b>没有收</b> Ch. 6 第 18 句和 Ch. 7 第 2、8、10 句（含词汇表外的词 iha、pūjayati、rakṣati、jayati），这几句标了 <span class="tag t-inf">复习包未收录</span>，优先级放低。</p>',
       '<p class="note"><b>用法</b>：先遮住两个下拉，自己译成英文；再打开“逐词分析”核对格、数、人称；最后打开“参考译文”。熟练后反过来，看中文写梵文（天城体＋IAST）。<br>'
       '<b>答案出处</b>：英文译文按老师复习包的答案；复习包未收录的 4 句，Ch. 6 第 18 句用老师的 <i>Chapter 6: Sentences and Key</i>，Ch. 7 第 2、8、10 句用 Ruppel 的 <i>Key to the Exercises</i>。中文译文和逐词分析是我按这些答案整理的。<br>'
       '<b>说明</b>：按老师的要求，这里不标词根和动词类别。</p>',
       '<h3>A. Chapter 6, Exercise 4（18 句） '+S('ex4','ch6')+'</h3>']
    OUT=' <span class="tag t-inf">复习包未收录</span>'
    for n,i,w,en,zh,note in CH6: o.append(card(n,i,w,en,zh,note,OUT if n in PACK_OUT6 else ''))
    o.append('<h3>B. Chapter 7, Exercise 7（10 句） '+S('ex7','key')+'</h3>')
    o.append('<p class="note">标 <span class="tag t-off">课上讲过</span> 的是老师在 Week 9 列出、课上逐句讲过的 7 句（第 1–4、8–10 句）。</p>')
    for n,i,w,en,zh,note in CH7:
        tag=(' <span class="tag t-off">课上讲过</span>' if n in CLASS7 else '')+(OUT if n in PACK_OUT7 else '')
        o.append(card(n,i,w,en,zh,note,tag))
    o.append('<h3 id="addsent">C. 复习包附加句（10 句） <span class="tag t-new">2026-12-02 新增</span> '+S('pack','w9')+'</h3>')
    o.append('<p class="note"><span class="tag t-off">官方</span>老师复习包第 4 部分 <i>Additional sentences</i>，带答案；Week 9 第二节课逐句翻译。第 5–7 句改编自 Coulson，是一组使役句对比。词全部来自期末词汇表。</p>')
    for n,i,w,en,zh,note in ADD: o.append(card(n,i,w,en,zh,note))
    o.append('</section>')
    return ''.join(o)
