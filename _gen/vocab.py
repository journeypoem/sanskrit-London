# -*- coding: utf-8 -*-
from vdata import VERBS,NEUT,MASC,ADJ,IND
def vocab(W,WI,T,F):
    from vstat import badge, weak_section
    o=[]; A=o.append
    OK='<span class="tag t-off" style="margin-left:6px">已掌握</span>'
    def tbl(cap,en,groups,cols,rowf):
        h=f'<div class="wrap"><table><caption>{cap}<small>{en}</small></caption><tr>'+''.join(f'<th>{c}</th>' for c in cols)+'</tr>'
        for g,rows in groups:
            if g: h+=f'<tr><th colspan="{len(cols)}" style="background:var(--card);color:var(--accent)">{g}</th></tr>'
            for r in rows: h+='<tr>'+''.join(f'<td>{c}</td>' for c in rowf(r))+'</tr>'
        return h+'</table></div>'
    A('<section id="vocab"><h2>模块四　词汇<small>Module 4 · The examinable vocabulary list (complete, 75 items)</small></h2>')
    A('<p class="note"><span class="tag t-off">官方</span>英文释义<b>逐字照录</b>老师的期末词汇表（引号、括注保持原样），中文释义按英文逐项对译。背诵范围以老师的<b>期末词汇表</b>为准，共 75 项：动词 24 + 使役 4、名词 27、形容词 5、不变词 15。动词、名词、形容词旁的彩色标签是<b>默写记录</b>（见下方说明）；不变词沿用期中标记 <span class="tag t-off">已掌握</span>。</p>')
    A(weak_section(W,T))
    def vrow(r):
        d,i,zh,en,c,rd,hk,m=r
        return [W(d,i)+badge(i),f'{zh}<small class="mu">{en}</small>',c,rd,hk]
    A("""<h3>长元音：词汇表中带 ā、ī、ū 的全部 11 个词 <small>Long vowels in the vocabulary list</small></h3>
<p class="note"><b>窍门</b>：这 11 个词的长元音<b>几乎都在第一个音节</b>（vyāghraḥ 也只是前面多一个 v）。<b>不在这张表里的词，a、i、u 一律写短音。</b></p>
<div class="wrap"><table><caption>表 4.0　长元音词一览<small>All 11 items with ā, ī or ū</small></caption><tr><th>#</th><th>词</th><th>长元音位置</th><th>天城体写法</th><th>记法</th></tr>"""+'<tr><td>1</td><td><span class="dvi">पातयति</span> pātayati<small class="mu">使落下</small></td><td>第 1 音节 pā</td><td>प + ा</td><td>使役：patati → pātayati，元音变长</td></tr><tr><td>2</td><td><span class="dvi">द्रावयति</span> drāvayati<small class="mu">使跑、驱赶</small></td><td>第 1 音节 drā</td><td>द्र + ा</td><td>使役：dravati → drāvayati</td></tr><tr><td>3</td><td><span class="dvi">हारयति</span> hārayati<small class="mu">使人拿</small></td><td>第 1 音节 hā</td><td>ह + ा</td><td>使役：harati → hārayati</td></tr><tr><td>4</td><td><span class="dvi">बालः</span> bālaḥ<small class="mu">孩子</small></td><td>第 1 音节 bā</td><td>ब + ा</td><td>巴拉巴拉：长音在“巴”</td></tr><tr><td>5</td><td><span class="dvi">दूतः</span> dūtaḥ<small class="mu">使者</small></td><td>第 1 音节 dū</td><td>द + ू</td><td>“读他”：读要拉长</td></tr><tr><td>6</td><td><span class="dvi">ईश्वरः</span> īśvaraḥ<small class="mu">主人</small></td><td>开头 ī</td><td>ई（词首独立写法）<br><small>中间的 <span class="dvi">श्व</span> śva 有两种字形，<b>都可以</b> <span class="tag t-off">老师邮件</span>：这是 श् 作合体字第一个成分的两种写法，印刷和手写都常见。</small></td><td>观自在</td></tr><tr><td>7</td><td><span class="dvi">व्याघ्रः</span> vyāghraḥ<small class="mu">老虎</small></td><td>第 1 音节 vyā</td><td>व्य + ा</td><td>舍身饲虎</td></tr><tr><td>8</td><td><span class="dvi">ग्रामः</span> grāmaḥ<small class="mu">村庄</small></td><td>第 1 音节 grā</td><td>ग्र + ा</td><td>格拉·马</td></tr><tr><td>9</td><td><span class="dvi">पाप-</span> pāpa-<small class="mu">邪恶的</small></td><td>第 1 音节 pā（第 2 个 pa 短）</td><td>प + ा + प</td><td>坏爸爸 bà-ba：第一个音重</td></tr><tr><td>10</td><td><span class="dvi">शूर-</span> śūra-<small class="mu">勇敢的；英雄</small></td><td>第 1 音节 śū</td><td>श + ू</td><td>首楞严的“首”</td></tr><tr><td>11</td><td><span class="dvi">वा</span> vā<small class="mu">或</small></td><td>唯一的元音</td><td>व + ा</td><td>“哇，或者……”</td></tr>'+"""</table></div>
<div class="wrap"><table><caption>长元音在天城体中的写法<small>Vowel signs</small></caption><tr><th>长元音</th><th>辅音后</th><th>词首</th><th>对比短元音</th></tr>
<tr><td>ā</td><td>ा（竖线）</td><td>आ</td><td>短 a 不写符号</td></tr>
<tr><td>ī</td><td>ी（竖线在右）</td><td>ई</td><td>短 i：ि（竖线在左）</td></tr>
<tr><td>ū</td><td>ू（下方弯钩朝右）</td><td>ऊ</td><td>短 u：ु（下方小钩）</td></tr></table></div>
<p><b>补充</b>：e、o 在梵文里<b>永远是长元音</b>，IAST 不加横线（deva、veda、kṣetram、bodhati、karoti、eva、evam）。</p>""")
    A('''<details><summary>ś 和 kṣ 后面有没有 a？（转写规则） <small>When to write “a” after ś and kṣ</small></summary>
<p><b>结论</b>：不一定，要看天城体。在这份词汇表里，<b>kṣ 后面一定有元音</b>，没有元音符号时就是 a；<b>ś 后面多半直接接辅音</b>，只有 viśati 的 ś 后面有 a。</p>
<div class="wrap"><table><caption>一、判断规则（适用于所有字母）<small>Inherent a vs. conjuncts</small></caption><tr><th>天城体的样子</th><th>IAST 里有没有 a</th><th>例子</th></tr>
<tr><td><b>完整的字母</b>，上下左右都没有元音符号</td><td><b>有 a</b>（字母自带 a）</td><td><span class="dvi">श</span> = śa，<span class="dvi">क्ष</span> = kṣa</td></tr>
<tr><td>字母<b>带元音符号</b></td><td>不是 a，是那个元音</td><td><span class="dvi">क्षि</span> = kṣi，<span class="dvi">क्षे</span> = kṣe</td></tr>
<tr><td>字母<b>和后面的辅音连写</b>（连写字）</td><td><b>没有元音</b></td><td><span class="dvi">श्य</span> = śy，<span class="dvi">श्व</span> = śv</td></tr></table></div>
<p><b>注意</b>：<span class="dvi">क्ष</span> 本身是 k + ṣ 的连写字，但总是作为一个整体出现；单独写 <span class="dvi">क्ष</span> 时读 kṣ<b>a</b>。</p>
<div class="wrap"><table><caption>二、词汇表里所有带 ś 的词<small>All words with ś</small></caption><tr><th>词</th><th>天城体</th><th>ś 后面</th><th>有没有 a</th></tr>
<tr><td>viśati 进入</td><td><span class="dvi">वि<b>श</b>ति</span></td><td>完整的 श</td><td>✅ 有：vi-<b>śa</b>-ti</td></tr>
<tr><td>paśyati 看见</td><td><span class="dvi">प<b>श्य</b>ति</span></td><td>连写 y</td><td>❌ 没有：pa-<b>śy</b>a-ti</td></tr>
<tr><td>aśvaḥ 马</td><td><span class="dvi">अ<b>श्व</b>ः</span></td><td>连写 v</td><td>❌ 没有：a-<b>śv</b>aḥ</td></tr>
<tr><td>īśvaraḥ 主</td><td><span class="dvi">ई<b>श्व</b>रः</span></td><td>连写 v</td><td>❌ 没有：ī-<b>śv</b>a-raḥ</td></tr>
<tr><td>ślokaḥ 诗句</td><td><span class="dvi"><b>श्ल</b>ोकः</span></td><td>连写 l</td><td>❌ 没有：<b>śl</b>o-kaḥ</td></tr></table></div>
<p><b>记法</b>：只有 viśati 的 ś 后面有 a，其余 4 个词里 ś 都直接连着下一个辅音。</p>
<div class="wrap"><table><caption>三、词汇表里所有带 kṣ 的词<small>All words with kṣ</small></caption><tr><th>词</th><th>天城体</th><th>kṣ 后面</th><th>元音</th></tr>
<tr><td>kṣipati 扔</td><td><span class="dvi"><b>क्षि</b>पति</span></td><td>ि</td><td>i：<b>kṣi</b>-pa-ti</td></tr>
<tr><td>kṣetram 田地</td><td><span class="dvi"><b>क्षे</b>त्रम्</span></td><td>े</td><td>e：<b>kṣe</b>-tram</td></tr>
<tr><td>kṣatriyaḥ 武士</td><td><span class="dvi"><b>क्ष</b>त्रियः</span></td><td>没有符号</td><td><b>a</b>：<b>kṣa</b>-tri-yaḥ</td></tr>
<tr><td>vṛkṣaḥ 树</td><td><span class="dvi">वृ<b>क्ष</b>ः</span></td><td>没有符号</td><td><b>a</b>：vṛ-<b>kṣa</b>ḥ</td></tr></table></div>
<p><b>记法</b>：kṣ 后面一定有元音；没写元音符号，就补 a。</p>
<div class="wrap"><table><caption>四、对应默写中的错误<small>From dictation</small></caption><tr><th>写错的</th><th>原因</th><th>正确</th></tr>
<tr><td>kṣtraḥ</td><td>क्ष 后面没有元音符号，应该补 a</td><td>kṣatriyaḥ</td></tr>
<tr><td>vṛkṣḥ</td><td>同上</td><td>vṛkṣaḥ</td></tr>
<tr><td>paśayati</td><td>श्य 是连写，中间不该加 a</td><td>paśyati</td></tr></table></div>
<div class="wrap"><table><caption>五、别把 ś 和 kṣ 的规律记反<small>Don’t swap the two rules</small></caption><tr><th>字母</th><th>规律</th><th>记法</th></tr><tr><td><span class="dvi">श</span> ś</td><td>多半和下一个辅音<b>连写</b>，没有 a（例外：viśati）</td><td>ś 爱“牵手”：<span class="dvi">श्य श्व श्ल</span></td></tr><tr><td><span class="dvi">क्ष</span> kṣ</td><td><b>一定带元音</b>，没写符号就是 <b>a</b></td><td>kṣ 自己就是连写字，不再牵别人</td></tr></table></div><p class="note"><b>口诀：见刹（<span class="dvi">क्ष</span>）补 a。</b>kṣa 的古代汉译就是“<b>刹</b> chà”——刹帝利 = <b>kṣa</b>triya，佛刹 = buddha-<b>kṣe</b>tra。“刹 ch<b>à</b>”本身带 a，看到 <span class="dvi">क्ष</span> 就想到“刹”，自然补上 a。</p><p class="note"><b>一句话</b>：<b>完整字母补 a，连写字不补 a。</b>写 IAST 时，对着天城体一个字母一个字母地检查。</p></details>''')
    A('<h3>图解记忆：三个 kṣ 词 <small>Picture mnemonic: kṣatriyaḥ, kṣetram, vṛkṣaḥ</small></h3><p><b>一句话</b>：刹帝利（kṣ<b>a</b>triyaḥ）在佛刹的田里歇一歇（kṣ<b>e</b>tram），靠在菩提树下（vṛkṣ<b>a</b>ḥ）。</p><svg width="100%" style="max-width:680px;display:block;margin:8px auto" viewBox="0 0 680 420" role="img"><title>三个 kṣ 词的记忆场景</title><desc>武士站在田里，靠着一棵树：kṣatriyaḥ、kṣetram、vṛkṣaḥ，kṣ 后的元音依次是 a、e、a。</desc><rect x="0" y="0" width="680" height="420" fill="#e8f2f8"/><circle cx="90" cy="70" r="30" fill="#f6c453"/><rect x="0" y="270" width="680" height="150" fill="#9cc56b"/><g stroke="#7aa24d" stroke-width="3"><line x1="0" y1="300" x2="680" y2="300"/><line x1="0" y1="330" x2="680" y2="330"/><line x1="0" y1="360" x2="680" y2="360"/><line x1="0" y1="390" x2="680" y2="390"/></g><rect x="510" y="170" width="26" height="110" fill="#7a5233"/><ellipse cx="523" cy="135" rx="85" ry="70" fill="#4f9a4a"/><ellipse cx="480" cy="160" rx="45" ry="38" fill="#5fae57"/><ellipse cx="570" cy="158" rx="45" ry="38" fill="#5fae57"/><circle cx="300" cy="140" r="20" fill="#e9b98f"/><path d="M280 128 Q300 100 320 128 Z" fill="#8a8f98"/><rect x="282" y="160" width="36" height="62" rx="4" fill="#b23a32"/><line x1="290" y1="222" x2="285" y2="275" stroke="#3d3d3a" stroke-width="7" stroke-linecap="round"/><line x1="310" y1="222" x2="315" y2="275" stroke="#3d3d3a" stroke-width="7" stroke-linecap="round"/><line x1="318" y1="170" x2="350" y2="200" stroke="#e9b98f" stroke-width="7" stroke-linecap="round"/><line x1="352" y1="120" x2="352" y2="270" stroke="#6b6b66" stroke-width="4"/><path d="M346 120 L352 100 L358 120 Z" fill="#8a8f98"/><ellipse cx="272" cy="190" rx="16" ry="26" fill="#d9a43a" stroke="#8a6512" stroke-width="2"/><g font-size="14" fill="#2c2c2a" text-anchor="middle"><rect x="160" y="28" width="230" height="58" rx="6" fill="#fff" stroke="#b23a32"/><text x="275" y="52" font-weight="600">क्षत्रियः 武士 · 刹帝利</text><text x="275" y="74">k<tspan fill="#b23a32" font-weight="600">ṣa</tspan>-tri-yaḥ</text><line x1="275" y1="86" x2="295" y2="116" stroke="#b23a32" stroke-dasharray="3 3"/><rect x="440" y="28" width="210" height="58" rx="6" fill="#fff" stroke="#2f7a32"/><text x="545" y="52" font-weight="600">वृक्षः 树 · 菩提树</text><text x="545" y="74">vṛ-k<tspan fill="#b23a32" font-weight="600">ṣa</tspan>ḥ</text><rect x="60" y="318" width="250" height="58" rx="6" fill="#fff" stroke="#6b8a2f"/><text x="185" y="342" font-weight="600">क्षेत्रम् 田地 · 佛刹</text><text x="185" y="364">k<tspan fill="#1f5fa8" font-weight="600">ṣe</tspan>-tram（田里歇一歇）</text><rect x="400" y="318" width="240" height="58" rx="6" fill="#fff" stroke="#8a8f98"/><text x="520" y="342" font-weight="600">kṣ 后的元音</text><text x="520" y="364">武士 <tspan fill="#b23a32" font-weight="600">a</tspan> · 田 <tspan fill="#1f5fa8" font-weight="600">e</tspan> · 树 <tspan fill="#b23a32" font-weight="600">a</tspan></text></g></svg>')
    A('<h3>4.1　动词 <small>Verbs（24 + 4）</small></h3>')
    A('<details><summary>动词类别是什么？（I、IV、VI、X） <small>期末不考，只帮助理解词干</small></summary><p>第一类 I：词根元音加强（guṇa）+ -a-（√bhū → bhav-a-）；第四类 IV：词根 + <b>-ya-</b>（paś-ya-、hṛṣ-ya-）；第六类 VI：词根 + -a-，有的插入鼻音（viś-a-、muñc-a-）；第十类 X：词根 + <b>-aya-</b>（cint-aya-）；使役：词根元音加强 + -aya-（pāt-aya-）；第八类 VIII：karoti，不规则。类别取自老师词汇表的标注。</p></details>')
    A(tbl('表 4.1　动词（按意思分组）','Verbs, 3rd person singular present — glosses exactly as in the teacher’s list',VERBS,['词 Word','意义 Meaning','类别 Class（不考）','读音近似','记法 Mnemonic'],vrow))
    def nrow_n(r):
        d,i,zh,en,rd,hk=r
        return [F([(d[:-2],'st'),('म्','e N')],[(i[:-2],'st'),('am','e N')])+badge(i),f'{zh}<small class="mu">{en}</small>',rd,hk]
    def nrow(r):
        d,i,zh,en,rd,hk=r
        return [W(d,i)+badge(i),f'{zh}<small class="mu">{en}</small>',rd,hk]
    A('<h3>4.2　名词 <small>Nouns（27）</small></h3>')
    A('<p class="note"><b>判断词性</b>：词汇表给的是主格单数。结尾 <b>-aḥ（ः）＝阳性</b>；结尾 <span class="e N">-am（म्）</span><b>＝中性</b>。背名词时连词尾一起背。中性只有下面 9 个，按“住处、田野、人际”三组记；其余名词全是阳性。</p>')
    A(tbl('表 4.2　中性名词（全部 9 个）','Neuter nouns',NEUT,['词 Word','意义 Meaning','读音近似','记法 Mnemonic'],nrow_n))
    A(tbl('表 4.3　阳性名词（全部 18 个）','Masculine nouns',MASC,['词 Word','意义 Meaning','读音近似','记法 Mnemonic'],nrow))
    A('<h3>4.3　形容词 <small>Adjectives（5）</small></h3>')
    A(tbl('表 4.4　形容词（全部 5 个）','Adjectives: agree with their noun in gender, number and case',[('',ADJ)],['词 Word','意义 Meaning','读音近似','记法 Mnemonic'],nrow))
    from adjdecl import adjdecl
    A(adjdecl())
    A("""<details><summary>形容词需要变形吗？（一致 agreement 详解）</summary>
<p><b>要变形。</b>形容词没有固定的词性，要和所修饰的名词<b>性、数、格一致</b>。</p>
<p><b>一、不用背新表</b>：5 个形容词都是 a 词干——修饰<b>阳性</b>名词按 <b>deva 表</b>变，修饰<b>中性</b>名词按 <b>vana 表</b>变（表 2.1）。阴性需要 ā 词干表（CIS ch. 9），不在期末范围内 <span class="tag t-inf">推断</span>。</p>
<p><b>二、三步</b>：① 看名词的性、数、格；② 形容词用同一张表（m. → deva，n. → vana）；③ 放进同一个格子。</p>
<div class="wrap"><table><tr><th>短语</th><th>名词</th><th>形容词</th><th>出处</th></tr>
<tr><td><span class="dvi">पापः नृपः</span> pāpaḥ nṛpaḥ<br><small class="mu">邪恶的国王（主语）</small></td><td>nṛpa 阳性·单数·主格</td><td>pāpa → <b>pāpaḥ</b></td><td>2025 期末英译梵第 3 题（老师答案）</td></tr>
<tr><td><span class="dvi">पापान् क्षत्रियान्</span> pāpān kṣatriyān<br><small class="mu">邪恶的武士们（宾语）</small></td><td>kṣatriya 阳性·复数·宾格</td><td>pāpa → <b>pāpān</b></td><td>2025 期末梵译英第 2 题</td></tr>
<tr><td><span class="dvi">पापानां नराणाम्</span> pāpānāṃ narāṇām<br><small class="mu">邪恶的人们的</small></td><td>nara 阳性·复数·属格</td><td>pāpa → <b>pāpānām</b></td><td>Ch. 6 Ex. 4 第 16 句</td></tr>
<tr><td><span class="dvi">शूराः नराः</span> śūrāḥ narāḥ<br><small class="mu">勇敢的人们啊</small></td><td>nara 阳性·复数·呼格</td><td>śūra → <b>śūrāḥ</b></td><td>Ch. 6 Ex. 4 第 12 句</td></tr>
<tr><td><span class="dvi">प्रियं गृहम्</span> priyaṃ gṛham<br><small class="mu">亲爱的家（宾语）</small></td><td>gṛha <b>中性</b>·单数·宾格</td><td>priya → <b>priyam</b>（vana 表）</td><td>Ch. 7 Ex. 7 第 1 句</td></tr></table></div>
<p><b>三、注意</b></p><ul>
<li><b>中性名词用 vana 表的形式</b>：mitra 是中性，所以 priya<b>m</b> mitram（不是 priyaḥ）；复数主宾格 priyā<b>ṇ</b>i mitrāṇi。</li>
<li><b>卷舌化照样适用</b>：priya、śūra 含 r → priye<b>ṇ</b>a、śūrā<b>ṇ</b>ām、śūrā<b>ṇ</b>i（见表 2.2）。</li></ul>
<p><b>老师复习包注</b>：形容词常常当名词用（substantivised adjectives），例如 śūraḥ“英雄”、pāpāḥ“恶人们”。</p>
<p><b>四、也可当名词</b>：śūra 作阳性名词＝“英雄”（deva 表）；sukha、duḥkha 作中性名词＝“快乐”“痛苦”（vana 表）。<b>判断</b>：后面有名词与它性数格一致，就是形容词；没有名词，就是名词。</p>
<p><b>五、形容词放在哪里？</b>通常放在名词<b>前面</b>，但不是硬性规定；判断形容词修饰哪个名词，靠<b>性、数、格一致</b>，不靠位置。</p>
<div class="wrap"><table><tr><th>用法</th><th>梵文</th><th>结构</th><th>翻译</th></tr>
<tr><td rowspan="3"><b>作定语</b>（“……的”）<br><small class="mu">一般在名词前</small></td><td><span class="dvi">पापान् क्षत्रियान्</span> pāpān kṣatriyān</td><td>形 + 名</td><td>邪恶的武士们（2025 期末）</td></tr>
<tr><td><span class="dvi">प्रियं गृहम्</span> priyaṃ gṛham</td><td>形 + 名</td><td>亲爱的家（Ch. 7 Ex. 7 第 1 句）</td></tr>
<tr><td><span class="dvi">शूरः अश्वः</span> śūraḥ aśvaḥ</td><td>形 + 名</td><td>勇敢的马（Ch. 7 Ex. 7 第 8 句）</td></tr>
<tr><td rowspan="2"><b>作谓语</b>（“……是……的”）<br><small class="mu">常在名词后，且省略“是”</small></td><td>api bālasya mitrāṇi <b>śūrāṇi</b> pāpāni <b>vā</b></td><td>名 + 形</td><td><i>Are the child’s friends heroic or bad?</i>（Ch. 6 Ex. 4 第 10 句）</td></tr>
<tr><td>nṛpāya janāḥ bālāḥ iva <b>priyāḥ</b></td><td>名 … 形</td><td><i>For a king, the people [are] dear like his children.</i>（Ch. 6 Ex. 4 第 9 句；[are] 表示原文没有“是”）</td></tr></table></div>
<p><b>读句子时判断</b>：① 找一致：形容词和哪个名词性、数、格相同，就是在说哪个名词；② 看有没有动词：有动词 → 通常是定语，译“……的”；这一部分没有动词 → 是谓语，翻译时补上 <b>is / are</b>。</p>
<p><b>英译梵时</b>：定语按“形容词 + 名词”写。</p>
<details style="margin-top:8px"><summary>例句详解：<span class="dvi">नृपाय जनाः बालाः इव प्रियाः ।</span> nṛpāya janāḥ bālāḥ iva priyāḥ</summary>
<p>官方答案（Ruppel）：<i>For a king, the people [are] dear like his children.</i>　中文：对国王来说，人民就像（他的）孩子一样亲爱。</p>
<div class="wrap"><table><tr><th>词</th><th>词形</th><th>词义</th><th>语法规则</th><th>句法功能</th></tr>
<tr><td><span class="dvi">नृपाय</span> nṛpāya</td><td>nṛpa（m.）+ -āya</td><td>国王</td><td>-āya 只能是为格单数</td><td>“对国王来说”</td></tr>
<tr><td><span class="dvi">जनाः</span> janāḥ</td><td>jana（m.）+ -āḥ</td><td>人们</td><td>-āḥ＝主格或呼格复数；无第二人称动词 → 主格</td><td><b>主语</b></td></tr>
<tr><td><span class="dvi">बालाः</span> bālāḥ</td><td>bāla（m.）+ -āḥ</td><td>孩子们</td><td>比较对象与被比较者同格 → 主格</td><td>比较对象</td></tr>
<tr><td><span class="dvi">इव</span> iva</td><td>不变词</td><td>像</td><td>后置，放在比较对象之后</td><td>bālāḥ iva＝像孩子们一样</td></tr>
<tr><td><span class="dvi">प्रियाः</span> priyāḥ</td><td>priya（adj.）+ -āḥ</td><td>亲爱的</td><td>与 janāḥ 一致：阳性·复数·主格</td><td><b>谓语</b>（补 are）</td></tr></table></div>
<p><b>三个关键点</b>：① 没有动词 → 补“是”（答案中的 [are]）；② iva 后置：bālāḥ iva＝like children，比较双方同格；③ 为格 nṛpāya 与 priya 搭配，表示“对谁而言亲爱”。英文的 <i>his</i> 也是翻译时补的。</p>
<div class="wrap"><table><tr><td>nṛpāya</td><td>janāḥ</td><td>bālāḥ iva</td><td>priyāḥ</td></tr>
<tr><td>对国王来说</td><td>人民</td><td>像孩子们一样</td><td>（是）亲爱的</td></tr>
<tr><td><small>为格单数</small></td><td><small>主格复数·主语</small></td><td><small>主格复数 + iva</small></td><td><small>主格复数·谓语</small></td></tr></table></div></details></details>""")
    A("""<details><summary>śūra、sukha、duḥkha 作名词时怎么写？</summary>
<p><b>词干写法一样，词尾按名词的性加。</b>词汇表写成 śūra-、sukha-、duḥkha-（带连字符＝词干），因为它们既可作形容词，也可作名词。作名词时性就固定了：</p>
<div class="wrap"><table><tr><th>词干</th><th>作名词</th><th>词性</th><th>主格单数</th><th>用哪张表</th></tr>
<tr><td><span class="dvi">शूर-</span> śūra-</td><td>英雄 ‘hero’</td><td><b>阳性</b></td><td><span class="dvi">शूरः</span> śūraḥ</td><td>只用 deva 表</td></tr>
<tr><td><span class="dvi">सुख-</span> sukha-</td><td>快乐、幸福 ‘pleasure, happiness’</td><td><b>中性</b></td><td><span class="dvi">सुखम्</span> sukham</td><td>只用 vana 表</td></tr>
<tr><td><span class="dvi">दुःख-</span> duḥkha-</td><td>悲伤、苦难 ‘sorrow, misery’</td><td><b>中性</b></td><td><span class="dvi">दुःखम्</span> duḥkham</td><td>只用 vana 表</td></tr></table></div>
<div class="wrap"><table><tr><th></th><th>作形容词</th><th>作名词</th></tr>
<tr><td>性</td><td>跟着所修饰的名词（阳性或中性）</td><td>固定：śūra 阳性；sukha、duḥkha 中性</td></tr>
<tr><td>例</td><td>śūrāḥ narāḥ 勇敢的人们</td><td>śūraḥ 英雄；sukham 快乐</td></tr></table></div>
<p><b>考试材料中的例子</b>：<b>śūrau</b> yuddhāt mitraṃ bharataḥ（Ch. 6 Ex. 4 第 7 句）——阳性·主格·双数“两个英雄”，官方答案 <i>The two heroes carry their friend from the fight.</i>；… <b>śūrasya</b> gṛhaṃ …（2025 期末英译梵第 2 题，老师答案的第二种词序）——阳性·属格·单数“英雄的”。</p>
<div class="wrap"><table><tr><th>格</th><th>śūra（m. 英雄）</th><th>sukha（n. 快乐）</th></tr>
<tr><td>主格单数</td><td><span class="dvi">शूरः</span> śūraḥ</td><td><span class="dvi">सुखम्</span> sukham</td></tr>
<tr><td>宾格单数</td><td><span class="dvi">शूरम्</span> śūram</td><td><span class="dvi">सुखम्</span> sukham</td></tr>
<tr><td>具格单数</td><td><span class="dvi">शूरेण</span> śūre<span class="R">ṇ</span>a（卷舌化）</td><td><span class="dvi">सुखेन</span> sukhena</td></tr>
<tr><td>主格复数</td><td><span class="dvi">शूराः</span> śūrāḥ</td><td><span class="dvi">सुखानि</span> sukhāni</td></tr></table></div>
<p>śūra 含 r，有卷舌化（śūreṇa、śūrāṇām）；sukha、duḥkha 不含 r，不卷舌。</p></details>""")
    A('<h3>4.4　不变词 <small>Indeclinables（15）</small></h3>')
    A('<p class="note">15 个不变词的官方词义、读音记法、位置、复习包例句和真题位置已合成一张表：见 <a href="#ind">模块三 表 3.3</a>；iti 的详解在表 3.3 下方。</p>')
    A('<p class="note"><b>《心经》串记</b>：“观<b>自在</b>菩萨……舍利<b>子</b>”——自在＝īśvara，子＝putra。</p>')
    A('</section>')
    return ''.join(o)
