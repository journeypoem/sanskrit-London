# -*- coding: utf-8 -*-
import sys
sys.path.insert(0,'/tmp/gen')
from build import *

CSS = r"""
:root{
  --paper:#f5f6f8; --card:#ffffff; --ink:#1b2130; --muted:#5a6375; --line:#d8dce4;
  --accent:#2c4a87; --accent-soft:#e6ebf6;
  --len-bg:#ffefb8; --len-fg:#6e4a00;
  --neu-bg:#d6f0dc; --neu-fg:#1b6430;
  --sh-bg:#d9e6fa; --sh-fg:#1b4b93;
  --rx-bg:#fadcdc; --rx-fg:#a01e1e;
  --font-body:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Segoe UI","Noto Sans",sans-serif;
  --font-deva:"Tiro Devanagari Sanskrit","Kohinoor Devanagari","Devanagari Sangam MN","Noto Sans Devanagari","Nirmala UI","Mangal",sans-serif;
  color-scheme:light;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --paper:#13161c; --card:#1b1f28; --ink:#e5e8ee; --muted:#a0a8b7; --line:#323947;
  --accent:#9cb3eb; --accent-soft:#25314f;
  --len-bg:#4a3a0c; --len-fg:#ffd978; --neu-bg:#163a21; --neu-fg:#8fe0a6;
  --sh-bg:#1a3056; --sh-fg:#a9c8fb; --rx-bg:#4c1c1c; --rx-fg:#ffaaaa; color-scheme:dark;}}
:root[data-theme="dark"]{
  --paper:#13161c; --card:#1b1f28; --ink:#e5e8ee; --muted:#a0a8b7; --line:#323947;
  --accent:#9cb3eb; --accent-soft:#25314f;
  --len-bg:#4a3a0c; --len-fg:#ffd978; --neu-bg:#163a21; --neu-fg:#8fe0a6;
  --sh-bg:#1a3056; --sh-fg:#a9c8fb; --rx-bg:#4c1c1c; --rx-fg:#ffaaaa; color-scheme:dark;}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
html,body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--font-body);font-size:16px;line-height:1.7}
nav{position:sticky;top:0;z-index:5;background:var(--card);border-bottom:1px solid var(--line)}
nav .in{max-width:980px;margin:0 auto;padding:8px 16px;display:flex;flex-wrap:wrap;gap:4px;align-items:center}
nav a{font-size:14px;color:var(--muted);text-decoration:none;padding:4px 10px;border-radius:6px}
main a{color:var(--accent)}
nav a:hover,nav a:focus-visible{background:var(--accent-soft);color:var(--accent);outline:none}
nav .brand{font-weight:600;color:var(--ink);margin-right:6px}
main{max-width:980px;margin:0 auto;padding:24px 16px 96px}
section{margin:0 0 56px;scroll-margin-top:60px}
h1{font-size:28px;line-height:1.3;margin:4px 0 6px;text-wrap:balance}
h2{font-size:22px;line-height:1.4;margin:0 0 4px;padding-top:10px;border-top:2px solid var(--ink);text-wrap:balance}
h2 small{display:block;font-size:14px;font-weight:400;color:var(--muted)}
h3{font-size:17px;margin:28px 0 8px;text-wrap:balance}
h3 small{font-weight:400;color:var(--muted);font-size:14px}
p{margin:0 0 12px;max-width:74ch}
small{font-size:12px;color:var(--muted);font-weight:400}
.mu{display:block;color:var(--muted);font-size:12px}
.lead{color:var(--muted);margin:0 0 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;margin:0 0 16px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.tile .k{font-size:13px;color:var(--muted)} .tile .v{font-size:19px;font-weight:600}
.wrap{overflow-x:auto;margin:0 0 16px}
table{border-collapse:collapse;width:100%;background:var(--card);font-size:15px}
caption{caption-side:top;text-align:left;font-weight:600;font-size:15px;padding:0 0 6px}
caption small{display:block;font-weight:400}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--accent-soft);font-weight:600;font-size:14px}
th.rh{white-space:nowrap;width:1%;font-size:14px}
.f{display:inline-block;line-height:1.35;margin:1px 0}
.dv{display:block;font-family:var(--font-deva);font-size:20px}
.ia{display:block;font-size:14px}
.dvi{font-family:var(--font-deva);font-size:18px}
td.csame{background:#fde4ef} td.merged{vertical-align:middle}
table.endt td,table.endt th{text-align:center;vertical-align:middle;font-size:17px} table.endt td{font-weight:600} table.endt td.mg{background:var(--sh-bg);color:var(--sh-fg)} table.endt td.nc,table.endt th.nh{background:var(--neu-bg);color:var(--neu-fg)} table.endt td.same{font-weight:400;color:var(--muted);font-size:14px} td.cdiff{padding:4px} .cm,.cn{padding:4px 6px;border-radius:6px;margin:2px 0} .cm{background:#fff1b8} b.rx{color:var(--rx-fg)} table.adjt td{font-weight:400} .cn{background:#d9f2dc}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) td.csame{background:rgba(236,72,153,.22)} :root:not([data-theme="light"]) .cm{background:rgba(234,179,8,.25)} :root:not([data-theme="light"]) .cn{background:rgba(34,197,94,.22)}}
:root[data-theme="dark"] td.csame{background:rgba(236,72,153,.22)} :root[data-theme="dark"] .cm{background:rgba(234,179,8,.25)} :root[data-theme="dark"] .cn{background:rgba(34,197,94,.22)}

.sent{border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:10px 0;background:var(--card)}.sent .sn{font-weight:600;color:var(--accent)}.sent .sd{font-size:22px;margin:4px 0}.sent .si{color:var(--muted);margin-bottom:4px}
.src{font-size:12px;font-weight:400;color:var(--muted);margin-left:6px}.src a{color:var(--accent)}
.iai{font-size:14px;color:var(--muted)}
.st{color:var(--muted)}
.e{font-weight:700}
.L{background:var(--len-bg);color:var(--len-fg);border-radius:2px}
.N{background:var(--neu-bg);color:var(--neu-fg);border-radius:2px}
.S{background:var(--sh-bg);color:var(--sh-fg);border-radius:2px}
.R{background:var(--rx-bg);color:var(--rx-fg);border-radius:2px}
.sep{display:block;font-size:11px;color:var(--neu-fg);margin-top:6px;border-top:1px dashed var(--line);padding-top:4px}
.legend{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:0 0 12px}
.tag{display:inline-block;font-size:12px;font-weight:600;padding:0 7px;border-radius:999px;margin-right:4px;vertical-align:1px}
.t-off{background:var(--neu-bg);color:var(--neu-fg)} .t-inf{background:var(--sh-bg);color:var(--sh-fg)} .t-chk{background:var(--len-bg);color:var(--len-fg)} .t-new{background:#ffe0b2;color:#8a3b00} b.opt{color:var(--rx-fg);font-weight:700} details.vcat{border:1px solid var(--line,#ddd);border-radius:8px;padding:6px 12px;margin:10px 0} details.vcat>summary{font-size:1.1em;cursor:pointer;padding:4px 0} td.rxc{outline:2px solid #d9534f;outline-offset:-3px} .rxs{color:#c0392b;font-size:12px} details.optap{margin:40px 0 10px;font-size:13px;color:var(--muted)} details.optap>summary{font-size:12px;color:var(--muted);opacity:.6;cursor:pointer} details.optap[open]{font-size:15px;color:inherit}
.note{border-left:4px solid var(--accent);background:var(--accent-soft);padding:10px 14px;margin:0 0 16px}
.warn{border-left:4px solid var(--rx-fg);background:var(--rx-bg);padding:10px 14px;margin:0 0 16px}
ul,ol{margin:0 0 12px;padding-left:22px} li{margin:3px 0}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:0 0 12px}
summary{cursor:pointer;font-weight:600;color:var(--accent)}
summary:focus-visible,input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.check label{display:flex;gap:10px;align-items:flex-start;padding:3px 0;cursor:pointer}
.check input{margin-top:6px;width:18px;height:18px;accent-color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 18px;margin:0 0 16px}
.card h4{margin:14px 0 6px;font-size:15px}
.card ol>li{margin:8px 0}
.card details{margin:6px 0 4px;padding:6px 12px}
@media print{nav{display:none} body{background:#fff}}
"""

def T(cap_zh, cap_en, head, rows, cls=''):
    h='<tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr>'
    b=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<div class="wrap"><table class="{cls}"><caption>{cap_zh}<small>{cap_en}</small></caption>{h}{b}</table></div>'

out=[]
o=out.append
o('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Sanskrit Language 1A 期末复习</title><style>@font-face{font-family:"Tiro Devanagari Sanskrit";font-display:swap;src:url(data:font/woff2;base64,'+__import__('base64').b64encode(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'tiro-deva-sanskrit.woff2'),'rb').read()).decode()+') format("woff2")}'+CSS+'mark.hl{padding:0 1px;border-radius:2px;color:inherit;cursor:pointer}mark.hl-y{background:#fff176}mark.hl-g{background:#b9f6ca}mark.hl-p{background:#ffc1e3}#hl-bar{position:absolute;display:none;z-index:9999;background:#fff;border:1px solid #bbb;border-radius:6px;box-shadow:0 2px 8px rgba(0,0,0,.2);padding:4px}#hl-bar .hlb{border:1px solid #999;border-radius:4px;margin:0 2px;padding:3px 8px;font-size:13px;cursor:pointer;background:#fff}#hl-bar .hlb.hl-y{background:#fff176}#hl-bar .hlb.hl-g{background:#b9f6ca}#hl-bar .hlb.hl-p{background:#ffc1e3}#hl-panel{position:fixed;right:10px;bottom:10px;z-index:9998;background:rgba(255,255,255,.95);border:1px solid #ccc;border-radius:6px;padding:6px 8px;font-size:12px;line-height:1.6}#hl-panel button{font-size:12px;margin-right:4px;cursor:pointer}#hl-msg{color:#a33;max-width:14em}@media print{#hl-panel,#hl-bar{display:none}}</style></head><body>')
o('''<nav><div class="in"><span class="brand">梵文 1A 期末</span>
<a href="#overview">概览</a><a href="#key">★ Key Learning</a><a href="#verbs">一 动词</a><a href="#nouns">二 名词</a><a href="#syntax">三 句法与解读</a><a href="#vocab">四 词汇</a><a href="#exam">五 应试</a><a href="#ex-form">六 变换</a><a href="#sentences">七 梵译英</a><a href="#ex-e2s">八 英译梵</a><a href="#links">九 网址</a><a href="#errors">十 错题集</a><a href="#extra">十一 扩充知识</a></div></nav><main>''')

# ================= OVERVIEW =================
o('''<header><h1>Sanskrit Language 1A 期末复习</h1>
<p class="lead">Test 2 · 2026 年 12 月 10 日（周四）11:00 · 60 分钟 · 占 70%。教材：Antonia Ruppel, <i>The Cambridge Introduction to Sanskrit</i>（下称 CIS），Chapters 1–7。</p>
<div class="legend"><span><b>颜色标记</b></span>
<span><span class="st">灰色</span> 词干 stem</span><span><span class="e">粗体</span> 词尾 ending</span>
<span><span class="e L">黄</span> 元音延长 lengthening</span><span><span class="e N">绿</span> 中性特有形式 neuter-only form</span>
<span><span class="e S">蓝</span> 一形多格 syncretism</span><span><span class="e R">红</span> 卷舌化 retroflexion</span></div>
<div class="legend"><span><b>来源标记</b></span><span><span class="tag t-off">官方</span>老师在 Moodle 上写明</span><span><span class="tag t-inf">推断</span>根据材料推出</span><span><span class="tag t-chk">待确认</span>需问老师</span></div>
</header>''')

from src import S
o('<section id="overview"><h2>概览<small>Overview: scope, format and plan</small></h2>')
o('''<div class="grid"><div class="tile"><div class="k">考试日期 Date</div><div class="v">12 月 10 日（周四）</div></div>
<div class="tile"><div class="k">时长 / 比重 Duration / Weight</div><div class="v">60 分钟 / 70%</div></div>
<div class="tile"><div class="k">考前复习课 Revision session</div><div class="v">Week 10, Session 1</div></div></div>''')
o(T('表 0.1　考试范围 <span class="tag t-off">官方</span>','Examinable material as specified in Week 10',
 ['#','内容 Content','教材位置 Reference'],
 [['1','现在时陈述式主动语态的变位 <small>Present indicative active conjugation</small>','CIS ch. 4, p. 39　→ 模块一'],
  ['2','a 词干阳性、中性名词的变格 <small>Declension of masculine and neuter a-stems</small>','CIS ch. 6, pp. 57–58　→ 模块二'],
  ['3','句子 <small>Sentences</small>：Chapter 6 Exercise 4；Chapter 7 Exercise 7','pp. 62–63；pp. 78–79　→ 模块七 ② 复习包、③ 复习包未收的 4 句（<span class="tag t-new">12-06</span> Week 10 页面写明，老师强调）'],
  ['4','期末词汇表（选自 Chapters 1–7），见老师的 <i>Final Exam Revision Pack</i> <small>Vocabulary: see the revision pack</small>','→ 模块四']]))
o('<p class="note" style="border-left:4px solid #c0392b"><span class="tag t-new">12-06 更新</span> <span class="tag t-off">老师说明</span> <b>今年期末结构和 2025 年不同</b>：梵译英 5 句 55 分；英译梵 <b>只有 1 句</b> 15 分；变换 <b>10 题 30 分</b>（5 动词 ＋ 5 名词或形容词）。新旧对比见 <a href="#exam-layout">模块五开头</a>。</p>')
o('<p class="note"><span class="tag t-off">老师说明</span><b>2026-12-03 课上再次强调：<i>Final Exam Revision Pack</i> 就是全部重点。</b>Moodle Week 10 同日更新：Session 1 复习课老师会回答<b>复习包句子和 2025 年期末卷</b>的问题；“You will find everything you need to revise in the Final Exam Revision Pack”。新上传 Maurer 短篇阅读（USEFUL FOR REVISION）。网站上凡是复习包没收的内容（Ch. 6 第 18 句、Ch. 7 第 2、8、10 句、元音等级、OPTIONAL 材料、扩充知识），都已标为非重点或不考。<span class="tag t-new">12-06 更新</span> 其中 Ch. 6 第 18 句、Ch. 7 第 2、8、10 句在 Week 10 写明的考试范围里，现已单独列为模块七、八的 ③。</p>')
o('<p class="note"><span class="tag t-off">官方</span><b>2026-12-02 更新</b>：老师把复习材料合成一份 <i>Final Exam Revision Pack</i>（8 页）：词汇表、卷舌化词形、Ch. 6 和 Ch. 7 句子及答案（不含 Ch. 6 第 18 句、Ch. 7 第 2、8、10 句）、10 个附加句及答案（→ 模块七 ②）、变位表和变格表。'+S('pack')+'</p>')
o('<p><span class="tag t-off">官方</span>期末不要求写出现在时形式的词根和动词类别（roots and verb classes）。</p>')
from mats import mats
o(mats(T))
o('<p class="note"><b>题型、题数、分值和时间分配</b>：见 <a href="#exam-layout">模块五开头的期末考试布局</a>。</p>')
o(T('表 0.3　复习计划','Four-week revision plan',
 ['时间 Week','课堂进度 <span class="tag t-inf">推断</span>','自主复习重点'],
 [['11/12–11/18','Chapter 6：a 词干','表 2.1 默写；表 2.2；Ch. 6 Ex. 4 第 1–9 句'],
  ['11/19–11/25','Chapter 6 → 7','Ch. 6 Ex. 4 第 10–18 句；每日 3 道改数题'],
  ['11/26–12/2','Chapter 7：使役动词、第十类动词','Ch. 7 Ex. 7；表 1.3；词汇表'],
  ['12/3–12/9','复习课','限时 60 分钟做 2025 年试卷和补考卷']]))
o('</section>')

# ================= VERBS =================
from keylearn import keylearn
o(keylearn())
o('<section id="verbs"><h2>模块一　动词<small>Module 1 · Verbal morphology: the present indicative active</small></h2>')
o(T('表 1.1　现在时陈述式主动语态人称词尾','Present indicative active (parasmaipada): personal endings — CIS p. 39',
 ['','单数 <small>Singular</small>','双数 <small>Dual</small>','复数 <small>Plural</small>'],
 [['第一人称 <small>1st</small>',W('-मि','-mi'),W('-वः','-vaḥ'),W('-मः','-maḥ')],
  ['第二人称 <small>2nd</small>',W('-सि','-si'),W('-थः','-thaḥ'),W('-थ','-tha')],
  ['第三人称 <small>3rd</small>',W('-ति','-ti'),W('-तः','-taḥ'),W('-न्ति','-nti')]],'pd'))
o('<p class="note"><b>构成规则 Formation</b>：现在时词干（present stem）= 第三人称单数去掉 -ti，例如 भवति bhavati → भव- bhava-。主题元音（thematic vowel）-a 在以 m、v 开头的词尾前延长为 -ā：<span class="e L">ā</span>mi、<span class="e L">ā</span>vaḥ、<span class="e L">ā</span>maḥ。</p>')
o('<h3>表 1.2　主题动词现在时变位范例：√bhū，भवति bhavati “是、成为” <small>Paradigm of a thematic verb</small></h3>')
o(paradigm(bhu))
o('<p>词汇表中其余主题动词都按此表变位，例如 गच्छति gacchati、पश्यति paśyati、विशति viśati、हृष्यति hṛṣyati。</p>')
o('''<details><summary>附：karoti 不规则变位（了解即可） <small>Irregular: √kṛ, karoti “does”</small></summary>
<p>规则动词的词干固定不变（bhava- 始终是 bhava-）；karoti 的词干在 karo- / kuru- / kurv- 之间交替。老师说明它只用于对比。<span class="tag t-off">老师说明</span> 复习包只列主题动词的词尾表，没有 karoti 全表，所以<b>全表非重点</b>；记住词汇表里的 karoti“他做”这个形式就够了。</p>'''
 + T('表 1.2a　√kṛ 现在时变位','Present of √kṛ (class VIII)',['','单数','双数','复数'],
 [['1st',W('करोमि','karomi'),W('कुर्वः','kurvaḥ'),W('कुर्मः','kurmaḥ')],
  ['2nd',W('करोषि','karoṣi'),W('कुरुथः','kuruthaḥ'),W('कुरुथ','kurutha')],
  ['3rd',W('करोति','karoti'),W('कुरुतः','kurutaḥ'),W('कुर्वन्ति','kurvanti')]],'pd')+'</details>')

o('<h3>1.3　使役动词与第十类动词 <small>Causatives and class X verbs (CIS ch. 7)</small></h3>')
o('<p class="note"><span class="tag t-off">官方</span>考试不要求说出类别名称，只要求：<b>识别 -aya- 形式、正确变位、准确翻译</b>。</p>')
o(T('表 1.3　使役的语义与句法变化 <span class="tag t-off">老师例句</span> <span class="tag t-new">2026-12-02 更新</span>','Causative: meaning and change of construction (examples from the Revision Pack)',
 ['','句子 Sentence','谁做动作','翻译 Translation（老师答案）'],
 [['基本句 <small>不及物</small>',W('बालः मित्रेण सह गृहात् द्रवति ।','bālaḥ mitreṇa saha gṛhāt dravati.')+'<small class="mu">Ch. 7 第 5 句</small>','孩子（主格 bālaḥ）自己跑','The child runs from the house with [his] friend.'],
  ['使役句',W('शूराः नराः व्याघ्रं वनं प्रति द्रावयन्ति ।','śūrāḥ narāḥ vyāghraṃ vanaṃ prati drāvayanti.')+'<small class="mu">Ch. 7 第 6 句</small>','老虎跑，被跑的一方变成<b>宾格</b> vyāghram','The heroic men chase the tiger (‘make the tiger run’) towards the forest.'],
  ['基本句 <small>及物</small>',W('पुरुषः हरति फलानि ।','puruṣaḥ harati phalāni.')+'<small class="mu">附加句第 5 句</small>','仆人（主格 puruṣaḥ）搬','A servant carries the fruit (pl.).'],
  ['使役句 ①',W('हारयति फलानि पुरुषम् ।','hārayati phalāni puruṣam.')+'<small class="mu">附加句第 6 句</small>','仆人变成<b>宾格</b> puruṣam（两个宾格）','He has a servant carry the fruit (pl.).'],
  ['使役句 ②',W('हारयति फलानि पुरुषेण ।','hārayati phalāni puruṣeṇa.')+'<small class="mu">附加句第 7 句</small>','仆人变成<b>具格</b> puruṣeṇa','He has the fruit (pl.) carried by a servant.']]))
o('<p>规则：使役句多出一个<b>使动者</b>作主语；原来做动作的人改用<b>宾格</b>（及物动词也可以用<b>具格</b>）；动词与新主语保持人称、数一致。例句和译文都出自老师的 <i>Final Exam Revision Pack</i>。</p>')
cz=lambda d,i,dd,ii: F([(d,'st'),(dd,'e')],[(i,'st'),(ii,'e')])
o(T('表 1.4　期末词汇表中的 -aya- 动词','-aya- verbs in the final vocabulary list',
 ['基本动词 Base verb','-aya- 形式','词根元音变化 <small>Root vowel</small>','意义 Meaning'],
 [[W('पतति','patati')+'<small class="mu">落下；飞 ‘s/he falls, flies’</small>',F([('पा','e L'),('तयति','st')],[('pā','e L'),('tayati','st')]),'√pat：a → ā','‘s/he causes to fall’ 使落下'],
  [W('द्रवति','dravati')+'<small class="mu">跑 ‘s/he runs’</small>',F([('द्रा','e L'),('वयति','st')],[('drā','e L'),('vayati','st')]),'√dru：u → āv','‘s/he causes to run, puts to flight’ 使跑、驱赶'],
  [W('वर्धति / वर्धते','vardhati / vardhate')+'<small class="mu">生长 ‘s/he grows’</small>',W('वर्धयति','vardhayati'),'√vṛdh：ṛ → ar','‘s/he causes to grow, makes bigger’ 使生长、使变大'],
  [W('हरति','harati')+'<small class="mu">拿；携带 ‘s/he takes, carries’</small>',F([('हा','e L'),('रयति','st')],[('hā','e L'),('rayati','st')]),'√hṛ：ṛ → ār','‘s/he causes Y to take X, causes Y to carry X; s/he has X taken/carried’'],
  ['—　<small>第十类 class X</small>',W('चिन्तयति','cintayati'),'—','‘s/he thinks’ 思考（<b>非使役</b> not causative）']]))
o('<h3>表 1.5　-aya- 动词变位范例：पातयति pātayati “使落下” <small>Paradigm of an -aya- verb (endings as in table 1.1)</small></h3>')
o(paradigm(pat))
o('<p class="warn"><b>易混</b>：नयति nayati“带领”不是 -aya- 动词，而是普通第一类动词：√nī → ne → nay-a-ti。判断时以词汇表的标注为准。</p>')
o('''<h3>1.4　元音等级：零级、guṇa、vṛddhi <small>Vowel gradation (apophony) — 期末不考，只帮助理解</small> <span class="src">源文件：<a href="https://moodle.soas.ac.uk/mod/resource/view.php?id=1169380" target="_blank" rel="noopener">Vowel Gradation: basic info + table</a></span></h3>
<p><span class="tag t-chk">不考</span>Week 10 的考试范围不含这部分，老师也说期末不要求写词根和类别。这里只帮助理解词汇表中某些动词的元音为什么是这样。</p>
<h4>一、核心概念：同一个词根，元音有三个“档位”</h4>
<p>就像英语 <b>sing – sang – sung</b>，同一个词根的元音会随用法变化。梵文把它分成三档，从弱到强：</p>
<div class="wrap"><table><tr><th>档位</th><th>名称</th><th>做法</th><th>类比</th></tr>
<tr><td>0 档</td><td><b>zero 零级</b></td><td>词根原样，元音最弱</td><td>小声</td></tr>
<tr><td>1 档</td><td><b>guṇa 二级</b></td><td>元音前面加一个 <b>a</b></td><td>正常音量</td></tr>
<tr><td>2 档</td><td><b>vṛddhi 三级</b></td><td>元音前面加一个 <b>ā</b></td><td>大声</td></tr></table></div>
<h4>二、元音等级总表（CIS Chapter 7 原表 <i>Vowel grades</i>） <span class="src">源文件：<a href="https://moodle.soas.ac.uk/mod/resource/view.php?id=1172015" target="_blank" rel="noopener">CIS Ch. 7 (complete)</a></span></h4>
<div class="wrap"><table><tr><th>Basic or zero grade<br>零级</th><th>Full grade / <i>guṇa</i><br>加 a</th><th>Lengthened grade / <i>vṛddhi</i><br>加 ā</th></tr>
<tr><td><b>ṛ / ṝ</b></td><td><b>ar</b></td><td><b>ār</b></td></tr>
<tr><td><b>ḷ</b></td><td><b>al</b></td><td><b>āl</b></td></tr>
<tr><td><b>i / ī</b></td><td><b>ay / e</b></td><td><b>āy / ai</b></td></tr>
<tr><td><b>u / ū</b></td><td><b>av / o</b></td><td><b>āv / au</b></td></tr>
<tr><td>–（没有零级）</td><td><b>a</b></td><td><b>ā</b></td></tr></table></div>
<p><b>怎么读这张表</b>：</p>
<ul><li><b>ay / e、av / o、āy / ai、āv / au</b>：斜线前的写法用在<b>元音前</b>，斜线后的用在<b>辅音前或词尾</b>。例：√bhū → bho + a → <b>bhav</b>ati（后面是元音 a，所以写 av）；√budh → <b>bodh</b>ati（后面是辅音 dh，所以写 o）。</li>
<li><b>ṛ / ṝ</b> 和 <b>ḷ</b>：加 a 后变成 ar、al；加 ā 后变成 ār、āl。期末词汇里只有 ṛ（vṛdh → vardh，hṛ → hār），ḷ 不出现。</li>
<li><b>最后一行</b>：a 本身就是 guṇa，没有更弱的零级；它的 vṛddhi 是 ā（pat → pātayati）。</li></ul>
<p class="note"><b>记法</b>：a + i 合成 e，a + u 合成 o，a + ṛ 合成 ar；vṛddhi 就是把这个 a 换成 ā。</p>
<details><summary>三、讲义里的例子（佛教词最好记）</summary>
<div class="wrap"><table><tr><th>词根</th><th>零级</th><th>guṇa</th><th>vṛddhi</th></tr>
<tr><td>√budh 觉醒</td><td><b>buddha</b> 佛陀</td><td><b>bodh</b>ati；<b>bodhi</b> 菩提</td><td><b>bauddha</b> 佛教的</td></tr>
<tr><td>√ji 胜</td><td><b>jita</b>；<b>jina</b> 耆那</td><td><b>jay</b>ati；<b>jaya</b> 胜利</td><td><b>jaina</b> 耆那教徒</td></tr>
<tr><td>√bhū 是</td><td><b>bhūta</b></td><td><b>bhav</b>ati；<b>bhava</b> 存在</td><td><b>bhāv</b>ya</td></tr>
<tr><td>√nī 带领</td><td><b>nīta</b></td><td><b>nay</b>ati；<b>netra</b> 眼睛</td><td><b>nāy</b>aka 主角</td></tr>
<tr><td>√bhṛ 承载</td><td><b>bhṛta</b></td><td><b>bhar</b>ati；bhara</td><td><b>bhār</b>yā 妻子</td></tr>
<tr><td>√likh 写</td><td><b>likh</b>ati</td><td><b>lekha</b> 文字</td><td>—</td></tr>
<tr><td>√śuc 忧</td><td>—</td><td><b>śoc</b>ati；<b>śoka</b> → a-śoka 无忧</td><td>—</td></tr>
<tr><td>√hṛṣ 喜</td><td><b>hṛṣ</b>yati</td><td><b>harṣa</b> 喜悦</td><td>—</td></tr></table></div>
<p class="note">最好记的一组：<b>佛陀 buddha（0 档）→ 菩提 bodhi（1 档）→ 佛教的 bauddha（2 档）</b>，元音 u → o → au。</p>
<p><b>和期末词汇的关系</b>：bodhati、bhavati、smarati、bharati、harati、nayati 的现在时词干用 guṇa；likhati、viśati、kṣipati、hṛṣyati 是零级；使役 <b>hār</b>ayati、<b>pāt</b>ayati、<b>drāv</b>ayati 的长 ā 来自 vṛddhi——“使役要加大音量”。</p></details>
<details><summary>四、vardhayati 是怎么变的？为什么不是长 ā？</summary>
<div class="wrap"><table><tr><th>步骤</th><th>形式</th><th>做了什么</th></tr>
<tr><td>① 词根</td><td>√vṛdh <span class="dvi">वृध्</span></td><td>零级，元音 ṛ</td></tr>
<tr><td>② guṇa</td><td>vardh <span class="dvi">वर्ध्</span></td><td>ṛ 前加 a → ar</td></tr>
<tr><td>③ 加 -aya-</td><td>vardh-aya-</td><td>使役标志“使……”</td></tr>
<tr><td>④ 加 -ti</td><td>vardhayati <span class="dvi">वर्धयति</span></td><td>第三人称单数</td></tr></table></div>
<div class="wrap"><table><tr><th>词根</th><th>元音位置</th><th>使役时</th><th>结果</th></tr>
<tr><td>√hṛ 拿</td><td>ṛ 在词根末尾</td><td>vṛddhi（ṛ → ār）</td><td>h<b>ār</b>ayati</td></tr>
<tr><td>√vṛdh 长</td><td>ṛ 在词根中间，后面还有 dh</td><td>只到 guṇa（ṛ → ar）</td><td>v<b>ar</b>dhayati</td></tr></table></div>
<p>粗略规律：词根末尾的元音升到 vṛddhi（hṛ → hār，dru → drāv）；中间的元音后面有辅音时一般只到 guṇa（vṛdh → vardh）；中间是短 a 且后面只有一个辅音时变长 ā（pat → pāt）。Ruppel 的答案注明：var 后面跟着 r、dh 两个辅音，已经是重音节，所以 a 保持短音。</p>
<p class="note"><b>默写口诀</b>：vardhati 会写，vardhayati 就会写——中间多一个 <b>ya</b>，前面都是 <b>वर्ध</b>（不是 व्र）。</p></details>
<details><summary>五、零级、guṇa、vṛddhi 这三个名称的来历</summary>
<h4>1. 三个名称分别是什么意思</h4>
<div class="wrap"><table><tr><th>名称</th><th>来源</th><th>字面意思</th><th>和期末词汇的联系</th></tr>
<tr><td><b>guṇa</b> <span class="dvi">गुण</span></td><td>梵语语法学家波你尼（Pāṇini）的术语</td><td>“股、线；品质；次要的”（Monier-Williams 词典）</td><td>就是词汇表里的 guṇaḥ“品质、美德”</td></tr>
<tr><td><b>vṛddhi</b> <span class="dvi">वृद्धि</span></td><td>同样是波你尼的术语</td><td>“增长、增加”</td><td>和 vardhati“生长”同一个词根 √vṛdh</td></tr>
<tr><td><b>零级</b> zero grade</td><td>西方历史语言学的术语，不是梵语原有的叫法</td><td>“零”表示元音前面什么也没加</td><td>无</td></tr></table></div>
<h4>2. 波你尼的原文 <span class="tag t-off">文献事实</span></h4>
<p>波你尼的语法书《八章书》（Aṣṭādhyāyī）开头两条规则就是给这两个术语下定义：</p>
<div class="wrap"><table><tr><th>规则</th><th>原文</th><th>意思</th></tr>
<tr><td>1.1.1</td><td><i>vṛddhir ādaic</i></td><td>“vṛddhi 指 ā、ai、au”</td></tr>
<tr><td>1.1.2</td><td><i>adeṅ guṇaḥ</i></td><td>“guṇa 指 a、e、o”</td></tr></table></div>
<p>可以看出，波你尼<b>只给两个“加强”的档位起了名字</b>。词根原本的样子（i、u、ṛ）不需要专门命名，就是普通形式。</p>
<p>“零级”是 19 世纪西方学者比较梵语、希腊语、拉丁语时用的说法，原文是英语 zero grade、德语 Schwundstufe（意为“消失级”）。西方的三档叫法和梵语术语对应如下：</p>
<div class="wrap"><table><tr><th>西方术语</th><th>梵语术语</th><th>例子</th></tr>
<tr><td>zero grade 零级</td><td>（没有名称）</td><td>budh</td></tr>
<tr><td>full grade 全级</td><td><b>guṇa</b></td><td>bodh</td></tr>
<tr><td>lengthened grade 延长级</td><td><b>vṛddhi</b></td><td>baudh</td></tr></table></div>
<h4>3. 为什么取这样的名字 <span class="tag t-inf">推断</span></h4>
<p>下面是根据字面意思做的解释。波你尼本人没有说明命名的理由。</p>
<ul><li><b>vṛddhi“增长”</b>：元音前面加了<b>长 ā</b>，是“长得最多”的一档，名字和作用正好对应。</li>
<li><b>guṇa“股、次一级”</b>：元音前面只加了一个<b>短 a</b>，是“次一级”的加强。也有人把它理解为“像加了一股线”。</li>
<li><b>零级</b>：从现代语言学的角度看，元音前面“什么都没加”，所以叫零。</li></ul>
<h4>4. 怎么记</h4>
<p class="note"><b>guṇa 是词汇表里的“品质”，vṛddhi 是“生长”（vardhati 的亲戚）。</b><br>零级什么都没加 → guṇa 加了一点（a）→ vṛddhi 长得最多（ā）。</p>
</details>
<details><summary>六、三个档位分别在什么时候用？</summary>
<p><b>先说结论</b>：用哪一档不是随意的，要看<b>做的是哪种变化</b>（现在时、使役，还是造新词）。不过期末考试<b>不需要你自己判断用哪一档</b>，因为所有动词都已经以现成的形式写在词汇表里。下面的内容只是帮你看懂这些形式是怎么来的。</p>
<h4>1. 三个档位各用在哪里</h4>
<div class="wrap"><table><tr><th>档位</th><th>主要用在哪里</th><th>期末词汇里的例子</th><th>范围外的例子（只看不背）</th></tr>
<tr><td><b>零级</b></td><td>① 一部分动词的现在时（第 IV、VI 类）<br>② 过去分词“已经……的”</td><td>likhati、viśati、kṣipati、muñcati、hṛṣyati</td><td>buddha“觉悟了的”、jita“被征服的”、bhūta“已成为的”</td></tr>
<tr><td><b>guṇa</b></td><td>① 第 I 类动词的现在时<br>② 词根<b>中间</b>元音的使役动词<br>③ 很多普通名词</td><td>bhavati、nayati、bodhati、smarati、bharati、harati、vardhati；vardhayati</td><td>bodhi“菩提”、jaya“胜利”、śoka“忧”、harṣa“喜”</td></tr>
<tr><td><b>vṛddhi</b></td><td>① 词根<b>末尾</b>元音，或中间是<b>短 a</b> 的使役动词<br>② 表示“属于……的、和……有关的”的派生形容词</td><td>hārayati、drāvayati、pātayati</td><td>bauddha“佛教的”、jaina“耆那教的”</td></tr></table></div>
<h4>2. 用“音量”来理解</h4>
<div class="wrap"><table><tr><th>档位</th><th>什么时候“用这个音量”</th></tr>
<tr><td>零级（小声）</td><td>动作“已完成”的分词，以及一部分动词</td></tr>
<tr><td>guṇa（正常）</td><td>最常见：大多数动词的现在时和普通名词</td></tr>
<tr><td>vṛddhi（大声）</td><td>要“加强”意思时：<b>使役</b>（“使……做”），或<b>派生</b>（“属于……的”）</td></tr></table></div>
<p class="note"><b>记法</b>：平常说话用 guṇa；“使别人做”或“属于某某的”，就提高到 vṛddhi。</p>
<h4>3. 对期末最有用的一条</h4>
<p>期末词汇里只有使役动词和这个有直接关系，而且只有两种情况：</p>
<div class="wrap"><table><tr><th>情况</th><th>原动词</th><th>使役动词</th><th>档位</th></tr>
<tr><td>词根末尾元音，或中间是短 a</td><td>harati、dravati、patati</td><td><b>hā</b>rayati、<b>drā</b>vayati、<b>pā</b>tayati</td><td>vṛddhi（变长 ā）</td></tr>
<tr><td>词根中间元音，后面有辅音</td><td>vardhati</td><td><b>var</b>dhayati</td><td>guṇa（不变长）</td></tr></table></div>
<p><b>默写时</b>：</p>
<ul><li>前三个使役动词一定是<b>长 ā</b>。</li><li>vardhayati 和 vardhati 前半部分一样，都是 <span class="dvi">वर्ध</span>。</li></ul>
<p class="note"><b>提醒</b>：期末不考“这个词用了哪一档”。默写时直接按词汇表写就行，这些规律只帮助你理解和记忆。</p>
</details>
<details><summary>七、老师补充：什么时候变 guṇa，什么时候不变（An important note on guṇa） <span class="tag t-new">2026-12-02 新增</span></summary>
<p><span class="tag t-off">官方</span>老师 2026-12-02 在 Moodle Week 9 新加的说明 <span class="src">源文件：<a href="https://moodle.soas.ac.uk/course/view.php?id=44939#section-9" target="_blank" rel="noopener">Moodle Week 9 说明</a></span>。期末不考词根和动词类别，这条规则帮助理解和查词典。</p>
<h4>1. 规则</h4>
<div class="wrap"><table><tr><th>情况</th><th>变不变</th><th>例子</th></tr>
<tr><td>短 i、u、ṛ ＋ <b>一个</b>辅音</td><td><b>变 guṇa</b></td><td>budh → <b>bo</b>dhati；vṛdh → <b>var</b>dhati、<b>var</b>dhayati；cur → <b>co</b>rayati（cl. 10）</td></tr>
<tr><td><b>长</b>元音 ＋ 辅音</td><td>不变</td><td>jīv → jīvati；pūj → pūjayati（cl. 10）；使役 jīv → jīvayati、dīp → dīpayati、krīḍ → krīḍayati</td></tr>
<tr><td>短元音 ＋ <b>两个</b>辅音</td><td>不变</td><td>nind → nindati；cumb → cumbati；cint → cintayati（cl. 10）</td></tr>
<tr><td>元音在词根<b>末尾</b></td><td>一定加强（长元音也加强）</td><td>现在时 guṇa：nī → nayati、bhū → bhavati；使役 vṛddhi：hṛ → hārayati、dru → drāvayati</td></tr></table></div>
<p>适用范围：第 I 类、第 X 类动词的现在时词干，以及使役词干。英文原文：<i>a short i, u or ṛ followed by a single consonant takes guṇa … But a long vowel followed by a consonant, or a short vowel followed by two consonants, remains unchanged.</i></p>
<h4>2. 老师的例子</h4>
<div class="wrap"><table><tr><th>类别</th><th>例子</th><th>为什么不变</th></tr>
<tr><td>第 I 类：长元音 ＋ 辅音</td><td>jīvati“活着”、bhāṣate“说”、īkṣate“看”</td><td>ī、ā 已经是长元音</td></tr>
<tr><td>第 I 类：短元音 ＋ 两个辅音</td><td>nindati“责备”、cumbati“亲吻”、bhikṣate“乞讨”</td><td>后面是 nd、mb、kṣ 两个辅音</td></tr>
<tr><td>第 X 类</td><td><b>pūjayati</b>“尊敬、供奉”（长 ū）；<b>cintayati</b>“想”（短 i ＋ nt）</td><td>对比 cur → <b>co</b>rayati“偷”：短 u ＋ 一个辅音，所以变 guṇa</td></tr>
<tr><td>使役</td><td>jīvayati“使复活”、dīpayati“点燃”、krīḍayati“使玩耍”</td><td>对比 vṛdh → <b>var</b>dhayati：短 ṛ ＋ 一个辅音，所以变 guṇa</td></tr></table></div>
<p class="note">老师还注明：pūjayati 在历史上可能是从名词 pūjā“供奉”造的动词（denominative）；Ruppel（CIS ch. 7, p. 71）认为 cintayati 也是从名词 cintā“思想”造的。</p>
<h4>3. 倒推词根（查词典用）</h4>
<p>看到 <b>co</b>rayati：o 后面只有一个辅音，所以 o 一定是短 u 的 guṇa，词根是 <b>cur</b>。如果词根是 cūr，长 ū 不会变，应该写成 cūrayati。同理：bodhati → budh，vardhati → vṛdh。</p>
<p class="note"><b>和期末词汇的关系</b>：cintayati 不变 guṇa（两个辅音），vardhayati 变 guṇa（一个辅音），hārayati、drāvayati 是词根末尾元音变 vṛddhi。默写时照词汇表写即可。</p>
</details>''')
o('</section>')

# ================= NOUNS =================
o('<section id="nouns"><h2>模块二　名词<small>Module 2 · Nominal morphology: masculine and neuter a-stems</small></h2>')
from nounmerge import parts as _np
_NI,_NT,_NM=_np()
o(_NI)
o(_NT)
o('<h3>表 2.1　a 词干名词变格：阳性 देव- deva-“神”与中性 वन- vana-“森林” <small>Declension of a-stems — CIS pp. 57–58</small></h3>')
o('<p>中性只在<span class="e N">主格、宾格、呼格</span>与阳性不同（每格下方绿色一行）；其余五格阳性、中性完全相同。默写时请把阳性、中性分开各写一遍。</p>')
o('<p class="note"><b>底色</b>：<span style="background:#fde4ef;padding:1px 6px;border-radius:4px;color:#7a1d4a">粉色</span> 阳性与中性形式相同；<span style="background:#fff1b8;padding:1px 6px;border-radius:4px;color:#6b5200">黄色</span> 阳性（和中性不同处）；<span style="background:#d9f2dc;padding:1px 6px;border-radius:4px;color:#1d5a2a">绿色</span> 中性（和阳性不同处）。文字只分<span class="st">灰色词干</span>和<b>黑色词尾</b>；同形词尾（蓝色）见表 2.1a，中性特有词尾（绿色）见表 2.1b。</p>')
o(decl())
o('<h4 id="t21a">表 2.1a　阳性 a 词干变格：देव- deva-“神”（m.） <small>Masculine a-stem paradigm: deva- “god” — CIS pp. 57–58</small></h4>')
o('<p>适用于词汇表中所有阳性 a 词干名词（如 नर nara、नृप nṛpa、अश्व aśva），以及修饰阳性名词的形容词。<span class="S">蓝色</span>为同形词尾 <small>syncretism</small>：双数只有三个形式，为格与从格复数相同。</p>')
o(decl_m())
o('<h4 id="t21b">表 2.1b　中性 a 词干变格：वन- vana-“森林”（n.） <small>Neuter a-stem paradigm: vana- “forest” — CIS pp. 57–58</small></h4>')
o('<p>适用于词汇表中所有中性 a 词干名词（如 फल phala、गृह gṛha、नगर nagara），以及修饰中性名词的形容词。<span class="N">绿色</span>为与阳性不同的形式：主格、宾格（单数 -am、双数 -e、复数 -āni）和呼格双数、复数。中性的<b>主格和宾格在每个数里都同形</b>；呼格单数 vana 与阳性 deva 一样，不加 -m。其余五格词尾与表 2.1a 完全一样。</p>')
o(decl_n())
o('<p class="note"><b>默写自查</b>：先默写表 2.1a 的全部 24 格，再写表 2.1b。写中性时只需改主格、宾格、呼格三行，然后核对另外五行是不是与阳性一致。</p>')
o('<h3>2.2　内部卷舌化 n → ṇ <small>Internal retroflexion of n (ṇatva) — CIS p. 59</small></h3>')
o('''<div class="card"><h4 style="margin-top:0">应试规则（只记这一条）</h4>
<p>写<b>名词、形容词</b>时，只有三个词尾可能卷舌：<b>具格单数 -ena、属格复数 -ānām、中性主／宾／呼格复数 -āni</b>。<br>
如果这个词是下面<b>表 2.2 的 16 个词</b>之一（词里有 r、ṛ、ṣ），这三个词尾里的 n 一律写成 <b>ṇ</b>：-eṇa、-āṇām、-āṇi；其他词照常写 n。</p>
<p><b>永远不变的两种</b>：宾格复数 <b>-ān</b>（n 在词末）和动词 <b>-nti</b>（n 后面是 t），不管词里有没有 r。</p>
<p class="note"><b>考场两步</b>：① 先看词尾：是 -ena／-ānām／-āni 吗？不是 → 写 n。② 是 → 再看这个词在不在 16 个词里：在 → 写 ṇ；不在 → 写 n。</p></div>
<div class="wrap"><table><tr><th>对比</th><th>写法</th><th>为什么</th></tr>
<tr><td>具格单数</td><td>nar<b>eṇ</b>a <span class="dvi">नरेण</span>　vs.　dev<b>en</b>a <span class="dvi">देवेन</span></td><td>nara 有 r；deva 没有</td></tr>
<tr><td>属格复数 vs. 宾格复数</td><td>nar<b>āṇ</b>ām <span class="dvi">नराणाम्</span>　vs.　nar<b>ān</b> <span class="dvi">नरान्</span></td><td>-ān 的 n 在词末，不变</td></tr>
<tr><td>中性复数</td><td>mitr<b>āṇ</b>i <span class="dvi">मित्राणि</span>　vs.　van<b>ān</b>i <span class="dvi">वनानि</span></td><td>mitra 有 r；vana 没有</td></tr>
<tr><td>动词（最容易写错）</td><td>bhara<b>n</b>ti <span class="dvi">भरन्ति</span>，<b>不是</b> bharaṇti</td><td>-nti 的 n 后面是 t，不变</td></tr></table></div>
<p><span class="tag t-off">官方</span> 2025 年期末改数 6 题里有 2 题要卷舌：mitraiḥ → <b>mitreṇa</b>；nagarasya → <b>nagarāṇām</b>。</p>''')
o('<div class="wrap"><table><caption>表 2.2　期末词汇中的卷舌化形式（16 个词） <span class="tag t-off">老师列表 · 复习包也收录</span><small>Forms with retroflexion (from the vocabulary list for the final in-class test) — teacher’s list (Week 7), repeated in the Final Exam Revision Pack</small></caption><tr><th>词干 Stem</th><th>具格单数 <small>Instr. sg.</small></th><th>属格复数 <small>Gen. pl.</small></th><th>中性主宾格复数 <small>Nom./Acc. pl. n.</small></th></tr>'+retro_rows()+'</table></div>')
o('<p>不卷舌的名词、形容词 <small>unaffected</small>：deva、aśva、jana、bāla、vana、phala、yuddha、vacana、dūta、guṇa、veda、śloka、siṃha、pāpa、sukha、duḥkha。</p>')
o('''<details><summary>依据和原理（不用背，点开）</summary>
<p><b>一、为什么说会考</b></p><ul>
<li><span class="tag t-off">官方</span> Week 7 老师列出 “Forms with retroflexion (<i>from the vocabulary list for the final in-class test</i>)”，就是表 2.2；Week 8 Session 1 课上讲了 CIS p. 59 的规则。</li>
<li><span class="tag t-off">官方</span> Week 10 考试范围第 2 项是 a 词干变格、第 4 项是词汇表：用词汇表里的词变格，就会碰到卷舌化。考的是<b>写对词形</b>，不是背或解释规则。</li></ul>
<p><b>二、原理</b>：r、ṛ、ṣ 发音时舌尖后卷，词里先出现这三个音，后面的 n 就跟着发成 ṇ（<span class="dvi">न</span> n 舌尖抵上齿背；<span class="dvi">ण</span> ṇ 舌尖卷向上颚）。n 后面必须紧跟元音（或 m、y、v、n）才会变，所以词末的 -ān 和 -nti 不变。</p>
<p><b>三、“中间隔了阻断音就不变”要不要管</b>：完整规则说，r／ṣ 和 n 之间如果隔着 c、j、ś、t、d、l、s 等音就不变。但期末这 16 个词里都没有这种情况，所以<b>不用管</b>。</p>
<p><b>四、讲义 Internal Retroflexion.pdf</b>：只需要 n → ṇ 这一行（按表 2.2 掌握）；s → ṣ 一行不用单独学（处格复数 -eṣu 本来就在变格表里）；“Internal Consonant Sandhi” 链接是延伸阅读。</p>
</details>''')
o(_NM)
o('</section>')


# ================= SYNTAX =================
o('<section id="syntax"><h2>模块三　句法与解读<small>Module 3 · Syntax and parsing</small></h2>')
o('''<h3>3.1　读句三步 <small>A three-step parsing procedure</small></h3>
<ol><li><b>看词尾，列出全部候选</b>（表 3.1）。</li><li><b>查词性</b>（m. / n.），排除不可能的候选。</li><li><b>用句子决定</b>：动词的人称和数、saha、prati、iti、是否有呼格。</li></ol>''')
ex=lambda d,i: W(d,i)
o(T('表 3.1　a 词干词尾反查表','Ending → possible cases (reverse look-up of table 2.1)',
 ['词尾 Ending','可能的格与数 Possible readings','例 Example'],
 [['-aḥ','阳性主格单数 <small>m. Nom. sg.</small>',ex('देवः','devaḥ')],
  ['-am','阳性宾格单数；中性主格、宾格单数','devam / vanam'],
  ['-ena / -eṇa','具格单数 <small>Instr. sg.</small>',ex('देवेन','devena')],
  ['-āya','为格单数 <small>Dat. sg.</small>',ex('देवाय','devāya')],
  ['-āt','从格单数 <small>Abl. sg.</small>',ex('देवात्','devāt')],
  ['-asya','属格单数 <small>Gen. sg.</small>',ex('देवस्य','devasya')],
  ['<span class="e S">-e</span>','处格单数；<b>中性</b>主、宾、呼格双数','deve / vane'],
  ['-a','呼格单数 <small>Voc. sg.</small>',ex('देव','deva')],
  ['<span class="e S">-au</span>','阳性主、宾、呼格双数',ex('देवौ','devau')],
  ['<span class="e S">-ābhyām</span>','具、为、从格双数',ex('देवाभ्याम्','devābhyām')],
  ['<span class="e S">-ayoḥ</span>','属、处格双数',ex('देवयोः','devayoḥ')],
  ['-āḥ','阳性主格、呼格复数',ex('देवाः','devāḥ')],
  ['-ān','阳性宾格复数 <small>m. Acc. pl.</small>',ex('देवान्','devān')],
  ['-āni / -āṇi','中性主、宾、呼格复数',ex('वनानि','vanāni')],
  ['-aiḥ','具格复数 <small>Instr. pl.</small>',ex('देवैः','devaiḥ')],
  ['<span class="e S">-ebhyaḥ</span>','为、从格复数',ex('देवेभ्यः','devebhyaḥ')],
  ['-ānām / -āṇām','属格复数 <small>Gen. pl.</small>',ex('देवानाम्','devānām')],
  ['-eṣu','处格复数 <small>Loc. pl.</small>',ex('देवेषु','deveṣu')]]))
o('<p class="note">格的功能与英译：每格的英译见 <a href="#declmem">2.0 词尾总表</a>；记忆问题、功能和例句见 <a href="#meeting-the-god">2.4</a>。</p>')
from indsec import indsec
o(indsec(W,WI))
o(T('表 3.4　外连声：词末 -m','External sandhi: word-final -m (the only rule required) — CIS p. 40',
 ['条件 Environment','写法 Result','例 Example'],
 [['后接元音 <small>before a vowel</small>','保持 -m（म्）',ex('किम् अत्र','kim atra')+ex('किम् इच्छसि','kim icchasi')],
  ['后接辅音 <small>before a consonant</small>','变为 anusvāra -ṃ（ं）',ex('किं तत्र','kiṃ tatra')+ex('वनं विशति','vanaṃ viśati')],
  ['句末 <small>end of sentence</small>','保持 -m（म्）',ex('हारयति फलानि पुरुषम्','hārayati phalāni puruṣam')]]))
o('<p class="note">老师 12-03：这是外连声规则，目前当拼写惯例记。siṃhaḥ 里的 ṃ 是词本身的拼法，与此无关。</p>')

o('<p class="note">规律：句中出现第二人称动词时，先找呼格。2025 年期末梵译英的逐词分析在模块七 ① 真题的答案里。</p></section>')

# ================= VOCAB =================
from vocab import vocab
o(vocab(W,WI,T,F))

# ================= EXAM =================
o(open('/tmp/gen/exam_head.html').read())
from patterns import patterns
o(patterns(W,T))
o('''<h3 id="ready">5.4　准备就绪的标准 <small>Readiness criteria</small></h3><ol>
<li>3 分钟内默写表 2.1a、2.1b（阳性、中性分开），全对。</li><li>任选 5 个动词写出全部 9 个形式，含 -aya- 动词。</li>
<li>复习包 34 句不看答案双向翻译（模块七 ②、模块八 ②），正确率 90% 以上。</li><li>限时 60 分钟完成 2025 年期末卷，85 分以上（<span class="tag t-new">12-06 更新</span> 去年结构不同，只作练习）。</li><li>三份期中卷的 18 道动词变换全对（今年变换考 5 个动词）。</li></ol>''')
o('</section>')

# ================= PRACTICE =================
from exmod import exmods
o(exmods(W,WI,T))
from links import links
o(links(T))
from errors import errors
o(errors(W,T))
from ext import ext
o(ext())
from optmod import optional
o(optional())
o('</main><script>(function(){var K="skt1a-final-checklist",s={};try{s=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}document.querySelectorAll("#checklist input").forEach(function(b){if(s[b.id])b.checked=true;b.addEventListener("change",function(){s[b.id]=b.checked;try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}})})})();</script><script>'+open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'hl.js'),encoding='utf-8').read()+'</script></body></html>')

import os
os.makedirs('/home/claude/sanskrit-site',exist_ok=True)
from src import inject
html,nsrc=inject(''.join(out)); print('src links',nsrc)
from foldvocab import fold_vocab
html=fold_vocab(html)
open('/home/claude/sanskrit-site/index.html','w',encoding='utf-8').write(html)
print('written', sum(len(x) for x in out))
