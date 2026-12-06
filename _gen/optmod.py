# -*- coding: utf-8 -*-
# 附录：老师标为 OPTIONAL 的材料（默认折叠，不进导航）
from translit import sent as devsent
from src import M
def L(t,rid): return f'<a href="{M}{rid}" target="_blank" rel="noopener">{t}</a>'
AMEL=[
('yajñasya prabhāveṇa mānuṣaḥ svargaṃ gacchati','A man goes to heaven through the power of sacrifice.'),
('śūrāḥ yuddhe nṛpāya jīvitaṃ tyajanti','The heroes give up life in battle for the king.'),
('naraḥ sukhaṃ dhanena na vindati','A man does not find happiness through wealth.'),
('kṛṣṇāḥ aśvāḥ kṣetre dhāvanti','The black horses are running in the field.'),
('nareśvarasya sūtaḥ rathaṃ ārohati','The king’s charioteer gets on the chariot.'),
('śiṣyaḥ ācāryāya dīrghaṃ patraṃ likhati','The student writes a long letter to the teacher.'),
('aśvaḥ pārthivasya rathaṃ nagarasya mārge vahati','The horse draws the king’s chariot on the road to the city.'),
('mālyena yuktaḥ śiṣyaḥ kaṭe sīdati','The student adorned with a garland sits on the mat.'),
('brāhmaṇāḥ nṛpāya annena devaṃ yajanti','The brahmins offer food (as a sacrificial offering) to the god [“worship the god with food”] for (i.e. on behalf of) the king.'),
('kṛṣīvalāḥ grāmasya dīrghe mārge calanti','The farmers walk on the long road to the village.'),
('phalaiḥ yuktāḥ vṛkṣāḥ udyāne rohanti','Trees laden with fruits grow in the garden.'),
('brāhmaṇaḥ rāmāyaṇasya adhyāyaṃ nṛpāya paṭhati','The brahmin reads a chapter of the Rāmāyaṇa to the king.'),
]
def optional():
    o=['<details class="optap" id="optional"><summary>附：老师标为 OPTIONAL 的材料（不考）</summary>',
       '<p class="note">这里只放老师在 Moodle 上标为 <b>OPTIONAL</b>、<b>OPTIONAL PRACTICE</b>、<b>OPTIONAL (FOR NOW)</b> 的材料，以及老师提醒 <i>Handle with care</i> 的材料。<b>期末不考</b>，复习时可以跳过。老师对 Coulson 讲义和 Deshpande 那章的说明：不需要理解或掌握每一点，以课上讲过的内容为准。<span class="tag t-new">2026-12-02 新增</span></p>']
    # 1 roots in guṇa
    o.append('<details><summary>1. A note on roots quoted in guṇa <b class="opt">（OPTIONAL (FOR NOW)）</b> · Week 9</summary>')
    o.append(f'<p>源文件：{L("OPTIONAL (FOR NOW): A note on roots quoted in guṇa","1494905")}（老师写的讲义，1 页；Week 10 另有一份同名文件，没标 OPTIONAL）。</p>')
    o.append('<p><b>要点</b>：大多数词根按<b>零级</b>引用（√budh、√vṛdh、√cur）。下面三类词根按 <b>guṇa</b> 引用：</p>')
    o.append('<div class="wrap"><table><tr><th>类别</th><th>说明</th><th>老师的例子</th></tr>'
      '<tr><td>① saṃprasāraṇa 词根</td><td>半元音 + a。零级时半元音变回元音。记法：从零级出发“反向 guṇa”，元音后加 a，元音变成半元音（u + a → va）。老师注明这只是记法，历史上方向相反。</td><td>√vac → uc-；√svap → sup-；√vap → up-；√vas → uṣ-；√vah → uh-；√yaj → ij-；√grah → gṛh-</td></tr>'
      '<tr><td>② 元音是 a / ā 的词根</td><td>很多这类词根没有不含 a 的形式，所以零级和 guṇa 同形（“a is guṇa of a”）</td><td>√bhaj、√car、√ās；有零级的：√pat → pt-（pa-pt-ur）、√as → s-</td></tr>'
      '<tr><td>③ 以鼻音 -m、-n 结尾的词根</td><td>零级：a（辅音前）、m / n（元音前）；guṇa：am、an；vṛddhi：ām、ān</td><td>√gam：ga-ta、ja-gm-ur、a-gam-at、ja-gām-a；√han：ha-ta、ghn-anti、han-ti、ja-ghān-a</td></tr></table></div>')
    o.append('</details>')
    # 2 Coulson
    o.append('<details><summary>2. Michael Coulson on Causatives <b class="opt">（OPTIONAL）</b> · Week 9</summary>')
    o.append(f'<p>源文件：{L("OPTIONAL: Michael Coulson on Causatives (from Teach Yourself Sanskrit, Chapter 7)","1339019")}（老师根据 Coulson《Teach Yourself Sanskrit》第 7 章做的讲义，32 页）。</p>')
    o.append('<p><b>内容概要</b>：</p><ul>'
      '<li>使役词干：词根 + <b>-aya-</b>，-aya 前的音节一般要“重”：多用 guṇa（dṛś → darśayati“使看见、展示”），guṇa 后仍轻就用 vṛddhi（kṛ → kārayati；bhū → bhāvayati）；也有例外（gam → gamayati）。</li>'
      '<li>多数以 -ā 结尾的词根加 <b>-p-</b>：sthā → sthāpayati“建立”。</li>'
      '<li>英语里的对应：rise / raise、fall / fell、lie / lay。</li>'
      '<li>及物动词的使役：dāso harati bhāram → hārayati bhāraṃ dāsam（两个宾格）／ hārayati bhāraṃ dāsena（宾格 + 具格）。复习包附加句第 5–7 句就是改编自这一组。</li>'
      '<li>第 X 类动词：几乎都可以看作使役（常没有使役义）或由名词造的动词（denominative，例：varṇayati、kathayati）。</li>'
      '<li>后面是 Coulson 第 7 章练习 7a、7b 的句子和语法注释，含很多课上没学的形式。</li></ul>')
    o.append('</details>')
    # 3 Deshpande
    o.append('<details><summary>3. More sample sentences with causatives <b class="opt">（OPTIONAL PRACTICE；Week 9 的副本标 OPTIONAL）</b> · Week 8、9</summary>')
    o.append(f'<p>源文件：{L("OPTIONAL PRACTICE: More sample sentences with causatives","1173736")}。出自 Madhav Deshpande, <i>A Sanskrit Primer</i>，13 页扫描。书里的内容网站不转录，需要时点链接看原文件。</p>')
    o.append('</details>')
    # 4 AMEL
    o.append('<details><summary>4. More sentences with a-stems ＋ Correction Sheet <b class="opt">（OPTIONAL PRACTICE）</b> · Week 8</summary>')
    o.append(f'<p>源文件：{L("OPTIONAL PRACTICE: More sentences with a-stems","1337788")}；{L("Correction Sheet of “More sentences with a-stems”","1337789")}。原来是 2024–25 年 Introductory Sanskrit（AMEL0003）的第一次课后测验，共 12 句。下面的英文译文照录老师的 Correction Sheet。</p>')
    o.append('<p class="note">句子里有不少<b>词汇表外</b>的词（yajña、svarga、dhana、ratha、śiṣya、ācārya 等）。原卷第 1–6 句要求写 IAST 并判断名词的格与数，第 7–12 句要求把 IAST 写成天城体。</p>')
    rows=''.join(f'<tr><td>{n}</td><td><span class="dvi">{devsent(s)}</span><br><i>{s}.</i></td><td><details><summary>老师译文</summary>{en}</details></td></tr>' for n,(s,en) in enumerate(AMEL,1))
    o.append(f'<div class="wrap"><table><tr><th>#</th><th>句子</th><th>译文（点开）</th></tr>{rows}</table></div>')
    o.append('</details>')
    # 5 Dialogues
    o.append('<details><summary>5. Dialogues and Sentences to practice and consolidate a-stems and the present tense <b class="opt">（OPTIONAL PRACTICE）</b> · Week 7</summary>')
    o.append(f'<p>源文件：{L("OPTIONAL PRACTICE: Dialogues and Sentences to practice and consolidate a-stems and the present tense","1169379")}（16 页）。老师从 Nalini Balbir, <i>Le Sanskrit</i>（2013）节选并英译的短句、对话和格言，有 bhū 的现在时变位表。词汇大多在词汇表外，还有连声和命令式等没学的形式。书里的内容网站不转录。</p>')
    o.append('</details>')
    # 6 Functions of cases
    o.append('<details><summary>6. Functions of Grammatical Cases <b class="opt">（老师：Handle with care）</b> · Week 6、7</summary>')
    o.append(f'<p>源文件：{L("Functions of Grammatical Cases","1169529")}（扫描件，约 45 MB）。老师的提醒：例句里有很多高级连音，<i>Handle with care</i>。网站上格的用法见表 3.2。</p>')
    o.append('</details>')
    o.append('</details>')
    return ''.join(o)
