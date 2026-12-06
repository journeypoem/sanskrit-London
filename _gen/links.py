# -*- coding: utf-8 -*-
def links(T):
    def L(url,text): return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
    o=['<section id="links"><h2>模块九　常用网址<small>Module 9 · Useful online resources</small></h2>']
    o.append('<p class="lead">点击链接会在新标签页打开。</p>')
    o.append(T('表 9.1　老师讲义中的网址','From the handout “Sanskrit – Useful Online Resources” (Moodle, Week 7 / 10)',
      ['资源 Resource','用途和用法 Use'],
      [[L('https://www.sanskrit-lexicon.uni-koeln.de/scans/awork/apidev/simple-search/v1.0/list-0.2s.html','梵英词典简易检索<br><small>Sanskrit–English Dictionary (Monier-Williams), simple search</small>'),
        '<ul><li>选择词典：推荐 <b>MW</b>（Monier-Williams），在列表里往下找</li><li>输入：英文键盘用 <b>Harvard–Kyoto</b> 方案（见表 9.3）</li><li>输出：可选 <b>IAST</b> 或<b>天城体</b></li><li>有自动补全功能，查词很方便</li><li>点书页图标可以看到（并下载）词典原书的扫描页</li></ul>'],
       [L('https://www.sanskrit-lexicon.uni-koeln.de/scans/MWScan/2020/web/webtc2/index.php','Monier-Williams 词典高级检索<br><small>Monier-Williams Dictionary, advanced search</small>'),
        '<ul><li>可以用<b>英文词</b>反查梵文释义里出现这个词的词条</li><li>把最大条目数设为 <b>1000</b>，结果更全</li></ul>'],
       [L('https://www.learnsanskrit.org/tools/sanscript/','Sanscript 转写工具<br><small>Sanscript transliteration tool</small>'),
        '在 IAST、天城体、Harvard–Kyoto 等之间互相转换。<b>适合检查自己写的天城体和 IAST 是否一致。</b>'],
       [L('https://en.wikipedia.org/wiki/Harvard-Kyoto','Harvard–Kyoto 转写方案<br><small>Wikipedia</small>'),'查词典时用的输入方案说明'],
       [L('https://en.wikipedia.org/wiki/International_Alphabet_of_Sanskrit_Transliteration','IAST 国际梵文转写字母<br><small>Wikipedia</small>'),'IAST 字母和发音对照']]))
    o.append(T('表 9.2　老师在 Moodle 各周贴出的其他网址','Other links posted on the Moodle course page',
      ['资源 Resource','周次 Week','用途 Use'],
      [[L('https://ubcsanskrit.ca/lesson1/devan%C4%81gar%C4%AB.html','天城体和梵文发音练习<br><small>Practice: the Devanāgarī script and Sanskrit sounds (UBC)</small>'),'Week 1','点每个字母可以听发音'],
       [L('https://www.cambridge-sanskrit.org/','CIS 教材配套免费资源<br><small>Online resources for Ruppel’s textbook</small>'),'Week 1','教材官方配套网站'],
       [L('https://www.learnsanskrit.org/guide/sounds/other-sounds/','anusvāra 与 visarga 详解<br><small>More on anusvāra and visarga</small>'),'Week 2','选读'],
       [L('https://dcc.dickinson.edu/grammar/latin/construction-cases','格的名称（拉丁语法）<br><small>Names of cases (Latin grammar)</small>'),'Week 6','选读，帮助理解各格的名称']]))
    hk=[('ā','A'),('ī','I'),('ū','U'),('ṛ','R'),('ṝ','RR'),('ḷ','lR'),('ṅ','G'),('ñ','J'),('ṭ','T'),('ḍ','D'),('ṇ','N'),('ś','z'),('ṣ','S'),('ṃ','M'),('ḥ','H')]
    o.append(T('表 9.3　Harvard–Kyoto 输入对照（查词典用）','IAST → Harvard–Kyoto keyboard input',
      ['IAST','HK 输入','IAST','HK 输入','IAST','HK 输入'],
      [[hk[i][0],f'<code>{hk[i][1]}</code>',hk[i+5][0],f'<code>{hk[i+5][1]}</code>',hk[i+10][0],f'<code>{hk[i+10][1]}</code>'] for i in range(5)]))
    o.append('<p>例：查 vṛkṣa 输入 <code>vRkSa</code>；查 śūra 输入 <code>zUra</code>；查 gṛha 输入 <code>gRha</code>。其余字母照常输入。</p>')
    o.append('<p class="warn">在国内：维基百科（表 9.1 最后两项）需要 VPN；其他网站一般可以直接打开。</p>')
    o.append('</section>')
    return ''.join(o)
