from translit import dev
import examphr
def D(w): return f'<span class="dvi">{dev(w)}</span> {w}'
def declmem():
    qs=[('deva','属格','双数','devayoḥ','属格、处格 双数'),('vana','主格','复数','vanāni','中性 主格、宾格、呼格 复数'),('deva','宾格','复数','devān','宾格 复数'),('vana','工具格','单数','vanena','具格 单数'),('deva','与格','双数','devābhyām','具格、为格、从格 双数'),('vana','呼格','单数','vana','中性 呼格 单数'),('deva','处所格','复数','deveṣu','处格 复数'),('vana','从格','复数','vanebhyaḥ','为格、从格 复数')]
    rows=''.join(f'<tr><td>{i+1}</td><td>{w} / {c} / {n}</td><td><details><summary>答案</summary>{D(a)}<br><small>反过来：这个形式可能是 {r}</small></details></td></tr>' for i,(w,c,n,a,r) in enumerate(qs))
    return f'''<section id="declmem"><h2>★ 变格巧记专区<small>Memorising the a-stem paradigm</small></h2>
<p>阳性 deva-“神”与中性 vana-“森林”（CIS Ch. 6, pp. 57–58）。完整变格表见 <a href="#t21a">表 2.1a</a>、<a href="#t21b">表 2.1b</a>；这里只讲怎么背。内容来自你的《考前记忆手册》（Sanskrit_a_stem_memory.pdf）和对话中的“3 步背法”，已合并去重。</p>
<p class="note">术语对照：手册里的<b>工具格</b> = 具格（Instrumental），<b>与格</b> = 为格（Dative），<b>处所格</b> = 处格（Locative）。</p>


<p>🎧 <a id="audioPage" href="./sanskrit-a-stems-v2-audio.html" target="_blank" rel="noopener">词尾星座 + 期末词汇音频页</a></p>

<h3>00　词尾总表（一页看完） <small>Endings only</small></h3>
<p>只列词尾和英译，按你默写的格式：左边阳性（deva），右边中性（vana）。<b>合并的格子 = 同形词尾</b>；中性只写和阳性不同的格，其余五格同阳性。</p>
<div class="wrap"><table class="endt">
<tr><th rowspan="2">格</th><th rowspan="2">英译</th><th colspan="3">阳性 m.（deva-）</th><th colspan="3" class="nh">中性 n.（vana-）</th></tr>
<tr><th>单数</th><th>双数</th><th>复数</th><th class="nh">单数</th><th class="nh">双数</th><th class="nh">复数</th></tr>
<tr><th>主格</th><td class="en"><small>主语；也用于指主语的词（表语：<i>He is the king</i>）</small></td><td>aḥ</td><td rowspan="2" class="mg">au</td><td>āḥ</td><td rowspan="2" class="nc">am</td><td rowspan="2" class="nc">e</td><td rowspan="2" class="nc rxc">āni<br><small class="rxs">有 r／ṛ／ṣ → ā<b>ṇ</b>i</small></td></tr>
<tr><th>宾格</th><td class="en"><small>直接宾语；运动的目标 to, towards</small></td><td>am</td><td>ān</td></tr>
<tr><th>具格</th><td class="en"><small>with, by（工具；同伴；被动的施事）</small></td><td class="rxc">ena<br><small class="rxs">有 r／ṛ／ṣ → e<b>ṇ</b>a</small></td><td rowspan="3" class="mg">ābhyām</td><td>aiḥ</td><td colspan="3" rowspan="5" class="same">同阳性<br><small>（变 van- 即可：vanena、vanābhyām、vanebhyaḥ……）<br><span class="rxs">卷舌同阳性：具格单数 mitr<b>eṇ</b>a、属格复数 mitr<b>āṇ</b>ām</span></small></td></tr>
<tr><th>为格</th><td class="en"><small>for, to（间接相关的人；目的）</small></td><td>āya</td><td rowspan="2" class="mg">ebhyaḥ</td></tr>
<tr><th>从格</th><td class="en"><small>(out) of, from；because of（原因）；than（比较）</small></td><td>āt</td></tr>
<tr><th>属格</th><td class="en"><small>of, ’s；也可 for/to（代替为格）</small></td><td>asya</td><td rowspan="2" class="mg">ayoḥ</td><td class="rxc">ānām<br><small class="rxs">有 r／ṛ／ṣ → ā<b>ṇ</b>ām</small></td></tr>
<tr><th>处格</th><td class="en"><small>in, on, at, near（地点、时间）；into, at（运动的落点：扔到、进到）；among（双数、复数）；for（感情的对象：snihyati ＋ 处格）</small></td><td>e</td><td>eṣu</td></tr>
<tr><th>呼格</th><td class="en"><small>O …!</small></td><td>a</td><td>au</td><td>āḥ</td><td class="nc">a</td><td class="nc">e</td><td class="nc rxc">āni<br><small class="rxs">有 r／ṛ／ṣ → ā<b>ṇ</b>i</small></td></tr>
</table></div>
<p class="note"><span class="rxs">■ 红框</span>＝会卷舌的词尾，只有这 3 个：<b>-ena、-ānām、-āni</b>。词里有 r、ṛ、ṣ（表 2.2 的 16 个词）就写 ṇ；宾格复数 -ān 的 n 在词末，不变。</p>
<p class="note">读法：双数 <b>3 · 3 · 2</b>（au／ābhyām／ayoḥ）；复数为格 = 从格（ebhyaḥ）；主格 = 呼格（复数 āḥ、双数 au）；中性只记 <b>am · e · āni</b>，呼格单数是 a。</p>
<p class="note">⚠ <b>易错提醒（2026-12-01 默写）</b>：具格复数写 <b>-aiḥ</b>（devaiḥ，देवैः），<b>a 上面不加长音符</b>。ai 本身就是一个复合元音（ऐ / ै），已经算长音，不要写成 āiḥ。</p>
<p class="note">🌙 <b>口诀：那么睡一宿</b>（复数属格 → 处格，表里上下两格）：<b>“那么”</b> = 属格复数 <b>-ānām</b>（devānām，देवानाम्）；<b>“睡一宿”</b> = 处格复数 <b>-eṣu</b>（deveṣu，देवेषु）。阳性、中性相同。</p>
<h3>01　先找规律，再背词尾</h3>
<p>主宾工与，从属处呼。阳性 deva（神）与中性 vana（森林）只在主、宾、呼格的部分形式不同；其余五格完全共用。</p>
<p>每个格的“记忆问题”和单数形式见 03 的合并表。</p>
<p><b>实际要背多少</b>：表面上 2 性 × 8 格 × 3 数 = 48 格，实际约 20 个。</p>
<div class="wrap"><table><tr><th>部分</th><th>表面格数</th><th>实际要背</th><th>原因</th></tr>
<tr><td>阳性双数</td><td>8</td><td><b>3</b></td><td>只有 -au、-ābhyām、-ayoḥ 三种形式</td></tr>
<tr><td>阳性单数</td><td>8</td><td><b>8</b></td><td>每格都不同，用故事和咒语记</td></tr>
<tr><td>阳性复数</td><td>8</td><td><b>6</b></td><td>主格 = 呼格；为格 = 从格</td></tr>
<tr><td>中性</td><td>24</td><td><b>3</b></td><td>只有主格、宾格（含呼格双、复数）不同，其余照抄阳性</td></tr></table></div>

<h3>02　双数：3 – 3 – 2</h3>
<div class="wrap"><table><tr><th>格组</th><th>阳性</th><th>中性</th></tr>
<tr><td>主宾呼</td><td><b>-au</b> {D("devau")}</td><td><b>-e</b> {D("vane")}</td></tr>
<tr><td>工与从</td><td><b>-ābhyām</b> {D("devābhyām")}</td><td><b>-ābhyām</b> {D("vanābhyām")}</td></tr>
<tr><td>属处</td><td><b>-ayoḥ</b> {D("devayoḥ")}</td><td><b>-ayoḥ</b> {D("vanayoḥ")}</td></tr></table></div>
<p class="note">口诀：主宾呼 au（中性 e），工与从 ābhyām，属处 ayoḥ。</p>

<h3 id="meeting-the-god">03　与神相遇的旅程 · 阳性单数八格（含各格功能与英译）</h3>
<p>想象一次与神相遇的旅程。按八格顺序朗读：</p>
<div class="wrap"><table><tr><th>格</th><th>记忆问题 → 功能</th><th>英译</th><th>考试材料里的英文 <span class="tag t-new">12-07</span><br><small>2025 期末 ＋ 复习包 ＋ Week 10 课本练习</small></th><th>单数形式</th><th>例（课本、真题）</th><th>故事（手册） ／ 另一个钩子</th></tr>
<tr><td>主格 Nom.<br><small>Nominative</small></td><td>谁？<br><small>主语；指主语的词也用主格（表语，如名词句里的形容词）</small></td><td>—</td><td class="en" style="min-width:15em">{examphr.html_list("主格")}</td><td>{D("devaḥ")}</td><td>{D("bālaḥ gacchati")}</td><td>啊！神来了。<br><small>词汇表本身就是这个形式</small></td></tr>
<tr><td>宾格 Acc.<br><small>Accusative</small></td><td>动作的对象？<br><small>直接宾语；运动的目标；prati 的对象</small></td><td>— ／ to, towards</td><td class="en" style="min-width:15em">{examphr.html_list("宾格")}</td><td>{D("devam")}</td><td>{D("vanaṃ viśati")}<br>{D("nagaraṃ prati")}</td><td>啊姆！看见神，惊讶闭嘴。<br><small>m 像“目标”</small></td></tr>
<tr><td>具格 Ins.<br><small>Instrumental</small></td><td>用什么？与谁？<br><small>工具、手段；同伴（常加 saha）；被动句里的施事 by <span class="tag t-new">12-07 按教材</span></small></td><td>with, by</td><td class="en" style="min-width:15em">{examphr.html_list("具格")}</td><td>{D("devena")}</td><td>{D("aśvābhyāṃ saha")}</td><td>一拿起神的手，与神同行。<br><small>有 r 的词卷舌化：nareṇa</small></td></tr>
<tr><td>为格 Dat.<br><small>Dative</small></td><td>给谁？为了什么？<br><small>动作间接涉及的人；目的</small></td><td>for, to</td><td class="en" style="min-width:15em">{examphr.html_list("为格")}</td><td>{D("devāya")}</td><td>{D("nṛpāya")}</td><td>啊呀！给神献花。<br><small>大悲咒 namo ratna-<b>trayāya</b>（喝啰怛那哆啰<b>夜耶</b>）：“向三宝”</small></td></tr>
<tr><td>从格 Abl.<br><small>Ablative</small></td><td>从哪里？因为什么？<br><small>来源（地点、时间、人）；原因；比较（老师讲义：<i>softer even than a flower</i>） <span class="tag t-new">12-07 按教材</span></small></td><td>(out) of, from；because of；than</td><td class="en" style="min-width:15em">{examphr.html_list("从格")}</td><td>{D("devāt")}</td><td>{D("yuddhāt")}</td><td>从神那里离开，末尾 t 收住。<br><small>-āt 读音像英语 <b>out</b></small></td></tr>
<tr><td>属格 Gen.<br><small>Genitive</small></td><td>谁的？<br><small>所属；也可代替为格，译 for/to（老师讲义：<i>To friends, this is a welcome sight</i>） <span class="tag t-new">12-07 按教材</span></small></td><td>of, ’s；for/to</td><td class="en" style="min-width:15em">{examphr.html_list("属格")}</td><td>{D("devasya")}</td><td>{D("īśvarasya gṛham")}</td><td>啊，是呀！这是神的宝物。<br><small>s 像英语所有格 <b>’s</b></small></td></tr>
<tr><td>处格 Loc.<br><small>Locative</small></td><td>在哪里？落到哪里？<br><small>处所、时间、情境；<b>运动的落点</b>（扔到……）；感情的对象（snihyati ＋ 处格） <span class="tag t-new">12-07 按教材</span></small></td><td>in, on, at, near（在哪里）<br>into, at（落到哪里：<i>throws … at the tiger</i>）<br>among（双数、复数：在……之中）<br>for（感情的对象：<i>loves [his] son</i>，snihyati ＋ 处格）</td><td class="en" style="min-width:15em">{examphr.html_list("处格")}</td><td>{D("deve")}</td><td>{D("vane")}<br>{D("yuddheṣu")}<br>{D("vyāghre kṣipati")}<small>（复习包附加 #3：<i>throws … at the tiger</i>）</small></td><td>诶！在哪里？在神那里。<br><small>只有一个 e</small></td></tr>
<tr><td>呼格 Voc.<br><small>Vocative</small></td><td>呼唤谁？<br><small>称呼；常和第二人称动词连用</small></td><td>O …!</td><td class="en" style="min-width:15em">{examphr.html_list("呼格")}</td><td>{D("deva")}</td><td>{D("deva")}<br>{D("īśvarāḥ")}</td><td>直接呼唤：神啊！<br><small>去掉词尾</small></td></tr></table></div>
<p class="note"><span class="tag t-new">12-07 按教材</span> “功能”“英译”两栏按教材核对补充，以教材为准：<b>CIS 第 5 章 Road Map: Nominals</b>（Week 6 讲义，第 43–45 页 a–h 节；末尾总表 <i>The Nutshell</i>：Nom subject · Voc o…! · Acc dir. object, goal · Instr with, by · Dat for/to · Abl (out) of, from · Gen of; for/to · <b>Loc in, on, at; into</b>），以及老师 Week 7 讲义 <b>Functions and uses of grammatical cases</b>（处格：<i>station or circumstance</i>；<i>end result of motion</i>：<span class="dvi">जले बालं क्षिपति</span> jale bālaṃ kṣipati “He throws the child <b>into</b> the water”；<i>object of feelings</i>；从格的比较 <i>than</i>）。原表处格只写了 in, on, among，少了 at、into。</p>
<p class="note">“考试材料里的英文”一栏的出处缩写：6 #n ＝ CIS Ch. 6 Ex. 4（复习包）；7 #n ＝ Ch. 7 Ex. 7；附 #n ＝ 复习包附加句；期末 ＝ 2025 年期末（老师 Correction Sheet）。英文都照老师或教材 Key 的译文。</p>
<p class="note"><b>单数节奏</b>：aḥ · am · ena · āya / āt · asya · e · a</p>

<h3>04　阳性复数（deva）</h3><p>下表和口诀都是<b>阳性</b>复数；中性复数只有主、宾、呼格改成 -āni（见 05），其余同阳性。</p>
<div class="wrap"><table><tr><th>格</th><th>形式</th><th>口诀（谐音）</th><th>记法</th></tr>
<tr><td>主格、呼格</td><td>{D("devāḥ")}</td><td><b>啊！</b></td><td>单数 aḥ 拉长</td></tr>
<tr><td>宾格</td><td>{D("devān")}</td><td><b>安心！</b></td><td>单数 am 拉长、m 换 n（词末 n 不卷舌）</td></tr>
<tr><td>工具格</td><td>{D("devaiḥ")}</td><td><b>爱！</b></td><td></td></tr>
<tr><td>与格、从格</td><td>{D("devebhyaḥ")}</td><td><b>诶别呀！诶别呀！</b></td><td>两格同形，所以念两遍</td></tr>
<tr><td>属格</td><td>{D("devānām")}</td><td><b>啊那嘛！</b></td><td>咒语 namaḥ samanta-<b>buddhānām</b>（三曼多勃驮<b>喃</b>）：“诸佛的”</td></tr>
<tr><td>处所格</td><td>{D("deveṣu")}</td><td><b>诶宿！</b></td><td>单数处格 e ＋ ṣu</td></tr></table></div>
<p class="note"><b>复数口诀</b>（按八格顺序，三句）：<br>第一句（主、宾、工）：<b>āḥ · ān · aiḥ</b>——啊！安心！爱！<br>第二句（与、从）：<b>ebhyaḥ · ebhyaḥ</b>——诶别呀！诶别呀！<br>第三句（属、处、呼）：<b>ānām · eṣu · āḥ</b>——啊那嘛！诶宿！啊！<br>主呼同为 āḥ；与从同为 ebhyaḥ；宾格 ān 单独记。</p>

<h3>05　中性只改 3 处</h3>
<div class="wrap"><table><tr><th></th><th>单数</th><th>双数</th><th>复数</th></tr>
<tr><td>主格、宾格</td><td><b>-am</b> {D("vanam")}</td><td><b>-e</b> {D("vane")}</td><td><b>-āni</b> {D("vanāni")}</td></tr>
<tr><td>呼格</td><td>-a {D("vana")}（同阳性）</td><td>-e {D("vane")}</td><td>-āni {D("vanāni")}</td></tr>
<tr><td>其余五格</td><td colspan="3">同阳性</td></tr></table></div>
<p class="note"><b>中性黄金口诀</b>：am — e — āni：主格与宾格完全相同；双数、复数呼格也相同。单数呼格为 vana。</p>
<p>完整变格表：<a href="#t21a">表 2.1a</a>、<a href="#t21b">表 2.1b</a>。主、宾、呼格是两种性别的重点比较区域；其余五格词尾完全相同。先背双数，再背单数与复数。</p>

<p class="src">谐音只是记忆辅助，不代表真实梵语发音或词源。可打印版（都在期末考试文件夹）：原版手册 Sanskrit_a_stem_memory.pdf；3 步背法 Sanskrit_a_stem_3步背法.pdf。</p>
</section>'''
