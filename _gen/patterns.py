# -*- coding: utf-8 -*-
# 模块五 5.3：高频词与出题规律（2025 期末 ＋ 复习包 34 句），2026-12-04 重写
from translit import dev, sent as devsent
from hf32 import HF, IND_USE, EXTRA
import vdata
def _gloss():
    G={}
    def st(i):
        i=i.split(' / ')[0].rstrip('-')
        if i.endswith('aḥ'): return i[:-1]
        if i.endswith('am') and i!='evam': return i[:-1]
        return i
    for grp in (vdata.VERBS,vdata.NEUT,vdata.MASC,[('',vdata.ADJ)],vdata.IND):
        for _,items in grp:
            for it in items: G[st(it[1])]=it
    return G
def _f(iast):
    if ' → ' in iast:
        a,b=iast.split(' → ')
        return f'<span class="dvi">{dev(a)}</span> → <span class="dvi">{dev(b)}</span> {a} → {b}'
    return f'<span class="dvi">{dev(iast)}</span> {iast}'
def patterns(W,T):
    FACT='<span class="tag t-off">卷面事实</span>'
    INF='<span class="tag t-inf">推断</span>'
    STAR='<b style="color:#c0392b">★</b>'
    G=_gloss()
    o=['<h3 id="patterns">5.3　高频词与出题规律（2025 年期末 ＋ 复习包 34 句） <span class="tag t-new">2026-12-04 重写</span> <small>Frequent words and patterns</small></h3>']
    o.append('<p class="note"><b>统计口径</b>：只用两份材料——复习包 34 句（Ch. 6 Ex. 4 第 1–17 句、Ch. 7 Ex. 7 第 1、3–7、9 句、附加句 10 句）和 2025 年期末卷 12 题（梵译英 3、英译梵 3、改数 6；英译梵按老师答案计）。按<b>词条</b>计数：bālaḥ、bālau、bālaiḥ 都算 bāla。复习包没有规定翻译方向，所以只按章节分。期末只有 1 套，规律部分分别标了'+FACT+'和'+INF+'。</p>')
    # 一 高频词
    o.append('<h4>一、高频词（46 个：合计 ≥ 3 次的 32 个 ＋ 2025 期末用过的 6 个 ＋ 今年可能考的 8 个）</h4>')
    rows=[]
    for n,(lem,forms,pk,fin,tot) in enumerate(HF,1):
        d,i,zh,en=G[lem][0],G[lem][1],G[lem][2],G[lem][3]
        if forms:
            k=sum(1 for x in forms if x[4])
            items='<br>'.join(f'{STAR if s else ""}{_f(fi)} <small class="mu">{gr}</small> {z} · <i>{e}</i>' for fi,gr,z,e,s in forms)
            lab=f'{len(forms)} 个形式'+(f'（{k} 个 ★）' if k else '')
        else:
            items='<small>'+IND_USE[lem]+'</small>'; lab='用法'
        if lem in EXTRA: items+='<br><small>'+EXTRA[lem]+'</small>'
        fc=f'<details><summary>{lab}</summary>{items}</details>'
        tag=' <span class="tag t-new">2025 考过</span>' if 32<n<=38 else (' <span class="tag t-inf">今年可能考</span>' if n>38 else '')
        rows.append([str(n)+tag,f'<span class="dvi">{d}</span>',i,f'{zh}<br><small class="mu">{en}</small>',fc,str(pk),fin,f'<b>{tot}</b>'])
    o.append(T('表 5.1　高频词 46 个（第 1–32 按合计次数排序；第 33–38 是 2025 期末考过的；第 39–46 是 2025 没考、今年可能考的）','Most frequent words in the 2025 final and the Revision Pack; ★ = form used in the 2025 final',
      ['#','天城体','IAST','释义（中文 / 老师词汇表英文）','句中实际形式（点开）','复习包','2025 期末','合计'],rows))
    o.append('<p class="note">天城体和 IAST 分在两栏，默写时可以遮住一栏。“句中实际形式”点开后列出复习包和 2025 年期末里出现过的每个形式，带 '+STAR+' 的出现在 2025 年期末（含改数题的原形 → 答案）。语法缩写：主、宾、具、为、从、属、处、呼＋单、双、复；动词写人称·数，如“二·复”＝第二人称复数。<br>'
      '第 39–46 行'+INF+'：老师 12-03 强调的附加句第 5–7 句（harati → hārayati，及物动词的使役），以及 2025 没用过的不变词 na、atra、tu、vā、iva、tatra。<br><b>其余 29 个词</b>：各 2 次——vacanam、bharati、priya-、bhavati、vindati；其余 24 个各 1 次。46 ＋ 29 ＝ 75：<b>期末词汇表的每个词都在复习包里出现过</b>'+FACT+'。2025 期末用到的词，表 5.1 已全部收录。</p>')
    # 二 句型
    o.append('<h4>二、常考句型</h4>')
    import sents
    ENG={}
    for nm,L in (('Ch. 6',sents.CH6),('Ch. 7',sents.CH7),('附加',sents.ADD)):
        for r in L: ENG[(nm,r[0])]=(r[1],r[3])
    def ex(nm,n):
        i,en=ENG[(nm,n)]
        return f'<span class="dvi">{devsent(i)}</span><br>{i}.<br><i>{en}</i> <small class="mu">（{nm} #{n}，老师答案）</small>'
    PAT=[
     ('及物动词的使役：宾格＋宾格／宾格＋具格'+'<br><span class="tag t-new">老师点名（12-03）</span>','2 句（附加 #6、#7）','0',[('附加',5),('附加',6),('附加',7)],'三句一组看：#5 是原句，puruṣaḥ（主格）自己搬。变成使役 hārayati“让……搬”以后，新出现的主语是“他”（藏在动词里），原来搬东西的仆人有两种写法：<b>宾格</b> puruṣam（#6，“让仆人搬果子”）或<b>具格</b> puruṣeṇa（#7，“让果子被仆人搬走”，具格有 r → 卷舌 ṇ）。phalāni 在三句里都是宾格复数。2025 只考了不及物动词的使役，这种结构没考过。'),
     ('eva 强调 ＋ 两个分句 ca'+'<br><span class="tag t-new">老师说会考（12-03）</span>','eva 3 句','0',[('Ch. 7',9)],'eva 跟在要强调的 mitrāṇi 后＝“只记得朋友”；smarāmi、nayāmi 第一人称单数，主语“我”藏在动词里；gṛham 宾格表示去处“回家”；第二个分句的宾语（朋友们）省略了，英文补 [them]；ca 跟在第二个分句的第一个词 gṛhaṃ 后。'),
     ('两个分句用 ca 连接','7 句','<b>4 句</b>',('Ch. 6',4),'主语 bālāḥ 两个分句共用，两个动词 bodhanti、hṛṣyanti 都是第三人称复数；ca 跟在第二个分句的第一个词（这里就是 hṛṣyanti）后面。puruṣasya 属格修饰 vacanāni“那人的话”。'),
     ('属格“X 的 Y”','7 句','2 句',('Ch. 6',1),'īśvarasya 属格单数（-asya）＝“主人的”，放在被修饰的 gṛham 前面；gṛham 宾格，辅音前写 gṛhaṃ；viśāmaḥ 第一人称复数，主语“我们”藏在动词里。'),
     ('从格“从……”<br><span class="tag t-new">老师点名（12-03）</span>','6 句','1 句',('附加',8),'老师点名的附加句 #8。grāmāt 从格单数（-āt）＝出发点“从村子”；kṣetram 宾格＝目的地“到田里”，不用介词；gacchati 第三人称单数，主语 putraḥ。'),
     ('使役','5 句','<b>3 句（4 个动词）</b>',('Ch. 7',6),'dravati“跑”（不及物）→ drāvayati“使跑、驱赶”：原来跑的老虎变成宾格 vyāghram；vanaṃ prati“朝森林”；śūrāḥ 是形容词，和 narāḥ 同格同数。'),
     ('api 一般疑问','4 句','2 句',('Ch. 7',7),'api 在句首 → 一般疑问句 Do …?；pāpān 是形容词当名词用（“坏人”），宾格复数；yuddhe 处格“在战斗中”；pātayanti＝patati“落下”的使役，第三人称复数。'),
     ('呼格 ＋ 第二人称','3 句','<b>3 句（梵译英全有）</b>',('Ch. 7',4),'动词 tiṣṭhathaḥ、bhavathaḥ 是第二人称双数（-thaḥ）→ bālau 是呼格“孩子俩啊”，不是主格；kim 在呼格后＝“为什么”；第二个分句 na ca：ca 跟在分句第一个词 na 后；gṛhe 处格“在家”。'),
     ('kim 什么／为什么','3 句','1 句',('Ch. 6',5),'īśvara 呼格单数（只有词干，没有词尾）；icchasi 第二人称单数；“想要”需要宾语而句中没有 → kim＝“什么”；元音前写 kim，不写 kiṃ。'),
     ('iti 引语','3 句','2 句',('Ch. 6',14),'iti 前面是想法的内容，本身是完整的句子（主语 aśvāḥ，动词 hṛṣyanti）；iti 后面是“谁＋明白”（śūraḥ bodhati）。yuddhāt 从格，这里表示原因“因为战斗”。英文译成 that 从句。'),
     ('prati ＋ 宾格“朝……”','3 句','1 句',('Ch. 6',11),'从 vanāt（从格）到 nagaraṃ prati（宾格＋prati）；两个宾语 naraṃ、bālau（宾格双数）用 ca 连，ca 在第二项后；主语只有 aśvaḥ 一个，所以 bharati 用单数。'),
     ('saha ＋ 具格“和……一起”','2 句','1 句',('Ch. 7',5),'mitreṇa 具格单数（有 r → 卷舌 ṇ）＋ 后置 saha；同伴不算主语，所以动词仍是单数 dravati；gṛhāt 从格“从家里”。'),
     ('两个名词用 ca 连接','2 句','0',('Ch. 6',15),'两个单数主语 naraḥ、aśvaḥ 用 ca 连 → 动词用<b>双数</b> paśyataḥ；ca 放在第二项 aśvaḥ 后；api 句首表示一般疑问；vyāghrān 宾格复数。')]
    rows=[[f'<b>{a}</b>',b,c,('<hr style="margin:6px 0">'.join(ex(*x) for x in e) if isinstance(e,list) else ex(*e)),d] for a,b,c,e,d in PAT]
    o.append(T('表 5.2　常考句型（例句和解读）','Sentence patterns: Revision Pack (34) vs 2025 final (6), with a full example each',['句型','复习包（34 句）','2025 期末（6 句）','完整例句（天城体 · IAST · 老师英译）','解读'],rows))
    o.append('<p>'+FACT+' 从全部句子看出的规律：</p><ol>'
      '<li><b>期末句子更长</b>：复习包平均约 5 个词，2025 期末平均约 8 个；2025 期末 6 句里 5 句有两个以上动词，复习包只有 11/34 句。期末是把两三句复习包句子拼成一句（见表 5.3）。</li>'
      '<li><b>每个期末句子同时考 3–4 个语法点</b>：梵译英第 1 题一句里就有呼格双数、kim“为什么”、两个使役、中性复数卷舌化、prati、ca。</li>'
      '<li><b>主语多是“人”，宾语多是“物”或“动物”</b>：主语常见 bāla、nara、īśvara、śūra、kṣatriya、deva、nṛpa；宾语常见 gṛha、vana、nagara、phala、aśva、siṃha、vyāghra。</li></ol>')
    # 三 原型
    o.append('<h4>三、2025 年期末原句与复习包原型</h4>')
    o.append(T('表 5.3　2025 年期末原句与复习包原型','2025 final sentences and their Revision Pack models',['2025 期末原句','对应的复习包句子'],
      [['bālau kiṃ nagarāṇi <b>vardhayathaḥ</b> siṃhān ca nagarāṇi <b>prati drāvayathaḥ</b>','Ch. 7 #4 bālau kim atra tiṣṭhathaḥ ＋ #3 puraṃ vardhayanti ＋ #6 vanaṃ prati drāvayanti'],
       ['īśvarāḥ api <b>pāpān</b> kṣatriyān <b>yuddheṣu pātayatha</b> mitrāṇi ca <b>smaratha</b>','Ch. 7 #7 pāpān yuddhe pātayanti ＋ #9 mitrāṇi eva smarāmi'],
       ['deva mitram aśvau paśyati vanaṃ ca nayati <b>iti bodhāmi</b>','Ch. 6 #8、#14 “… iti … bodhati”'],
       ['devāḥ aśvānāṃ <b>guṇān smaranti hṛṣyanti ca</b>','Ch. 6 #6 devasya guṇān smarati ＋ #4 hṛṣyanti ca'],
       ['śūrasya <b>gṛhaṃ</b> bālaiḥ <b>saha viśasi iti</b> mitre bodhataḥ','Ch. 6 #1 gṛhaṃ viśāmaḥ ＋ #3 aśvābhyāṃ saha'],
       ['api pāpaḥ nṛpaḥ kṣetre <b>vṛkṣebhyaḥ phalāni pātayati</b>','Ch. 6 #17 vṛkṣe phalāni ＋ Ch. 7 #7']]))
    # 四 额外发现
    o.append('<h4>四、额外的发现</h4><ol>')
    o.append('<li>'+FACT+' <b>期末把复习包里的人称、数全换了。</b>复习包 42 个动词里第三人称单数 19 个（45%），第二人称只有 4 个；2025 期末 11 个动词里第二人称就有 5 个（vardhayathaḥ、drāvayathaḥ、pātayatha、smaratha、viśasi），9 种人称×数用了 7 种。背熟原句还不够，要会把同一句换人称、换数。</li>')
    o.append('<li>'+FACT+' <b>期末用了复习包里从没出现过的变格形式</b>：复数处格 yuddheṣu、复数具格 bālaiḥ、复数从格 vṛkṣebhyaḥ、中性双数 mitre（the two friends）在复习包 34 句里一次都没有；改数题又考了中性双数 vane。所以表 2.1 的全部 24 格都要会。</li>')
    o.append('<li>'+FACT+' <b>卷舌形式：梵译英要认，改数要写</b>。2025 期末共 5 个卷舌形式：<b>梵译英</b> 3 个（第 1 题 nagarāṇi ×2、第 2 题 mitrāṇi），是题目给好的，认出 -āṇi 是中性复数主／宾格即可；<b>改数</b> 2 个（mitraiḥ → mitreṇa、nagarasya → nagarāṇām），要自己写出 ṇ，6 题里占 2 题；<span class="tag t-new">12-06 更新</span> 今年变换 10 题 30 分，还会考动词；<b>英译梵</b> 0 个（aśvānām、phalāni 词里没有 r，不卷舌）。但复习包高频词里 mitrāṇi、gṛhāṇi、puruṣeṇa、narāṇām 都会卷舌，今年英译梵写到也要写对。</li>')
    o.append('<li>'+FACT+' <b>改数用的词全是翻译题里的高频词</b>：mitra、nagara、śūra、aśva、nṛpa、vana，都在 2025 年翻译题里出现过，也都在表 5.1 前 21 名；6 题考了 6 个不同的格（具、属、主、处、宾、呼）。</li>')
    o.append('<li>'+INF+' <b>2025 没考、但复习包里高频的，今年可能出</b>：名词 nara（6）、puruṣa（4）、putra（3）、vyāghra（3）；不变词 eva（3）——2025 只用了 ca、api、kim、iti、prati、saha 六个，eva、na、tu、vā、iva、atra、tatra 都没用。<br>'
      '<b>及物动词的使役</b>：2025 只考了不及物动词的使役（使长、使跑、使落）；老师 12-03 课上强调的附加句第 5–7 句正是 harati → hārayati“让仆人搬果子”，宾格＋宾格和宾格＋具格这两种结构 2025 一次都没考。老师说会考的 Ch. 7 第 9 句 mitrāṇi <b>eva</b> smarāmi gṛhaṃ ca nayāmi 正好有 eva。</li></ol>')
    # 五 怎么练
    o.append('<h4>五、怎么练</h4>')
    o.append('<ol><li>'+INF+' 先练老师点名的 5 句（附加句第 5–8 句、Ch. 7 第 9 句，见表 5.2 带“老师点名”的行）和 5 个使役句：模块七 ② 看天城体译英，模块八 ② 看英文写天城体。</li>'
      '<li>'+INF+' 每练一句，再把主语换成双数、复数或“你／你们”，动词跟着改——期末就是这样出题的。</li>'
      '<li>'+INF+' 表 5.1 的 32 个词，每个名词口头过一遍复数处格、具格、从格（-eṣu、-aiḥ、-ebhyaḥ）。</li></ol>')
    html=''.join(o)
    import re
    k=html.index('<h4>')
    head,body=html[:k],html[k:]
    parts=[x for x in re.split(r'(?=<h4>)',body) if x.strip()]
    out=[]
    for x in parts:
        m=re.match(r'<h4>(.*?)</h4>',x,re.S)
        out.append(f'<details class="vcat"><summary><b>{m.group(1)}</b></summary>{x[m.end():]}</details>')
    return head+''.join(out)
