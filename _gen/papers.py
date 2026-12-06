# -*- coding: utf-8 -*-
PARTS={'s2e':[],'e2s':[],'tf':[]}
def papers(W,WI,T):
    import re
    for k in PARTS: PARTS[k].clear()
    o=[]
    cur=['','']
    def A(x):
        m=re.search(r'<div class="card"><h3[^>]*>\d\.\d　(.*?) (<span class="tag.*?</span>)</h3>',x)
        if m: cur[0]=m.group(1); cur[1]=m.group(2)
        o.append(x)
    def ans(label, body):
        return f'<details><summary>{label}</summary>{body}</details>'
    def item(n,q,a,label='显示标准答案'):
        return f'<li>{q}{ans(label,a)}</li>'
    def trans_part(title,items,label):
        PARTS['s2e' if '梵译英' in title else 'e2s'].append((cur[0],cur[1],title,items,label))
        h=f'<h4>{title}</h4><ol>'
        for q,a in items: h+=item(None,q,a,label)
        return h+'</ol>'
    def tf_part(title,items,label):
        PARTS['tf'].append((cur[0],cur[1],title,items,label))
        h=f'<h4>{title}</h4><ol>'
        for (gd,gi),task,(ad,ai),note in items:
            h+=f'<li>{W(gd,gi)} → {task}'+ans(label,W(ad,ai)+(f'<small class="mu">{note}</small>' if note else ''))+'</li>'
        return h+'</ol>'
    A('<section id="papers"><h2>模块七　往年真题<small>Module 7 · Past papers with answers (answers folded)</small></h2>')
    A('<p class="note">建议做法：限时完成整套，再逐题点开答案核对。<span class="tag t-off">老师答案</span>全部来自老师在 Moodle 发布的答案（2025 年期末的 Correction Sheet 于 2026-12-06 发布）。</p>')

    # ---- 7.1 2025 final ----
    OK='显示老师答案'
    A('<div class="card"><h3 style="margin-top:0">7.1　2025 年期末考试（Second In-Class Test, 8 Dec 2025, 60 分钟） <span class="tag t-off">老师答案</span></h3>')
    A('<p><small>答案来源：<b>Correction Sheet: 2025 In-Class Test S1A</b>（Moodle Week 10，2026-12-06 发布）。<b>注意</b>：老师说明去年的结构和今年不同（3 句英译梵，改数只考名词），这套只用来练习，不要当作今年的模板。老师还说明：考试时不用写转写，也不用分析句子，答案里的转写和分析只供复习。</small></p>')
    A(trans_part('Part 1　梵译英 Translate into English（46 分）',[
      (W('बालौ किं नगराणि वर्धयथः सिंहान् च नगराणि प्रति द्रावयथः ।','bālau kiṃ nagarāṇi vardhayathaḥ siṃhān ca nagarāṇi prati drāvayathaḥ.')+'<small class="mu">16 分</small>',
       '<p><i>Children (du.), why are you (du.) making the cities grow and chasing the lions towards the cities?</i></p><p><small>Also accepted: <i>Children (du.), are you (du.) making the cities grow and chasing the lions towards the cities?</i>（kiṃ 作一般疑问标记）</small></p><small class="mu">bālau 呼格双数；kiṃ 译“why?”——两个并列动词 vardhayathaḥ、drāvayathaḥ 已各有宾语（nagarāṇi、siṃhān），所以 kiṃ 不能是“what?”；vardhayathaḥ 是 √vṛdh 的使役，第二人称双数；drāvayathaḥ 是 √dru 的使役（make … run, chase）；nagarāṇi prati 宾格复数 ＋ prati，注意卷舌 ṇ。逐词分析见下方。</small>'),
      (W('ईश्वराः अपि पापान् क्षत्रियान् युद्धेषु पातयथ मित्राणि च स्मरथ ।','īśvarāḥ api pāpān kṣatriyān yuddheṣu pātayatha mitrāṇi ca smaratha.')+'<small class="mu">15 分</small>',
       '<p><i>Masters, do you bring down the evil warriors in the fights and remember [your] friends?</i></p><small class="mu">īśvarāḥ 呼格复数；api 标记一般疑问，放在呼格后；pāpān kṣatriyān 阳性宾格复数，形容词与名词一致；yuddheṣu 处格复数 in the fights；pātayatha 是 √pat 的使役，第二人称复数（make … fall, bring down）。</small>'),
      (W('देव मित्रम् अश्वौ पश्यति वनं च नयति इति बोधामि ।','deva mitram aśvau paśyati vanaṃ ca nayati iti bodhāmi.')+'<small class="mu">15 分</small>',
       '<p><i>O god, I understand that the friend sees the two horses and leads [them] to the forest.</i></p><small class="mu">deva 呼格单数；mitram 中性主格单数，作 paśyati、nayati 的主语；aśvau 宾格双数；vanaṃ 宾格单数，nayati 的去向；宾语“它们”（两匹马）省略；iti 结束的从句是 bodhāmi（我知道）的内容。</small>')],OK))
    A(trans_part('Part 2　英译梵 Translate into Sanskrit（写天城体，42 分）',[
      ('The gods remember the virtues of the horses and are happy.<small class="mu">12 分</small>',
       W('देवाः अश्वानां गुणान् स्मरन्ति हृष्यन्ति च ।','devāḥ aśvānāṃ guṇān smaranti hṛṣyanti ca.')+'<small class="mu">aśvānām 属格复数，在辅音前写作 -ṃ；guṇān 阳性宾格复数。</small>'),
      ('The two friends understand that you (singular) are entering the house of the hero with the children.<small class="mu">15 分</small>',
       W('मित्रे शूरस्य गृहं बालैः सह विशसि इति बोधतः ।','mitre śūrasya gṛhaṃ bālaiḥ saha viśasi iti bodhataḥ.')+'<small class="mu">亦可（老师答案的第二种）：शूरस्य गृहं बालैः सह विशसि इति मित्रे बोधतः । śūrasya gṛhaṃ bālaiḥ saha viśasi iti mitre bodhataḥ.<br>mitre 中性主格双数（mitra 是中性），动词第三人称双数 bodhataḥ；iti 结束的从句是两个朋友知道的内容，从句动词 viśasi 第二人称单数；gṛhaṃ 宾格单数，viśasi 的去向；bālaiḥ saha 具格复数 ＋ saha。</small>'),
      ('Is the evil king making fruits fall from the trees in the field?<small class="mu">15 分</small>',
       W('अपि पापः नृपः क्षेत्रे वृक्षेभ्यः फलानि पातयति ।','api pāpaḥ nṛpaḥ kṣetre vṛkṣebhyaḥ phalāni pātayati.')+'<small class="mu">api 标记一般疑问（<b>写 kiṃ 也接受</b>）；pāpaḥ nṛpaḥ 阳性主格单数，形容词与名词一致；kṣetre 处格单数；vṛkṣebhyaḥ 从格复数；phalāni 宾格复数，pātayati（√pat 使役，第三人称单数）的宾语。<b>其他词序也接受</b>。</small>')],OK))
    A(tf_part('Part 3　改数 Transformation: same case, different number（12 分）',[
      (('मित्रैः','mitraiḥ'),'单数 singular',('मित्रेण','mitreṇa'),'中性具格复数 → 单数；卷舌化'),
      (('नगरस्य','nagarasya'),'复数 plural',('नगराणाम्','nagarāṇām'),'中性属格单数 → 复数；卷舌化'),
      (('शूरः','śūraḥ'),'双数 dual',('शूरौ','śūrau'),'阳性主格单数 → 双数'),
      (('अश्वे','aśve'),'复数 plural',('अश्वेषु','aśveṣu'),'处格单数（阳性，-e 只能是处格）→ 复数'),
      (('नृपम्','nṛpam'),'复数 plural',('नृपान्','nṛpān'),'阳性宾格单数 → 复数；词末 -n 不卷舌'),
      (('वन','vana'),'双数 dual',('वने','vane'),'中性呼格单数 → 双数')],OK))
    A('</div>')

    K='显示老师答案'
    # ---- 7.2 2026 Test 1 ----
    A('<div class="card"><h3 style="margin-top:0">7.2　2026 年期中考试（First In-Class Test, 29 Oct 2026, 45 分钟） <span class="tag t-off">老师答案</span></h3>')
    A(trans_part('Part 1　梵译英（35 分）',[
      (W('क्षिपावः न तु हरथः ।','kṣipāvaḥ na tu harathaḥ.'),'<p><i>The two of us throw [it], but you two do not take [it].</i></p>'),
      (W('तत्र गच्छामः । किं न विशसि ।','tatra gacchāmaḥ. kiṃ na viśasi.'),'<p><i>We go there. Why do you (sing.) not enter? / Do you (sing.) not enter?</i></p>'),
      (W('अपि लिखथ ।','api likhatha.'),'<p><i>Are you (plur.) writing? / Do you (plur.) write?</i></p>'),
      (W('अपि मुञ्चति लुम्पति वा ।','api muñcati lumpati vā.'),'<p><i>Does he/she release [him] or rob [him]?</i></p>'),
      (W('न तु स्मरामः ।','na tu smarāmaḥ.'),'<p><i>But we do not remember.</i></p>'),
      (W('अत्र विन्दतः हृष्यतः च ।','atra vindataḥ hṛṣyataḥ ca.'),'<p><i>The two of them find [it] here and are happy.</i></p>')],K))
    A(trans_part('Part 2　英译梵（天城体 + IAST，35 分）',[
      ('The two of you see and understand.',W('पश्यथः बोधथः च ।','paśyathaḥ bodhathaḥ ca.')),
      ('She enters here, but does not go there.',W('अत्र विशति तत्र तु न गच्छति ।','atra viśati tatra tu na gacchati.')+'<small class="mu">亦可：atra viśati na tu tatra gacchati（tu 紧跟分句第一个词）</small>'),
      ('Do you [sing.] want?',W('अपि इच्छसि ।','api icchasi.')+'<small class="mu">亦可：किम् इच्छसि kim icchasi（元音前 kim 不变 ṃ）</small>'),
      ('Why do they rob?',W('किं लुम्पन्ति ।','kiṃ lumpanti.')),
      ('We [plur.] are not happy.',W('न हृष्यामः ।','na hṛṣyāmaḥ.')),
      ('He carries or he throws.',W('भरति क्षिपति वा ।','bharati kṣipati vā.'))],K))
    A(tf_part('Part 3　改数（同时态、同人称，换数；30 分）',[
      (('इच्छामः','icchāmaḥ'),'单数',('इच्छामि','icchāmi'),'1st pl → 1st sg'),
      (('स्निह्यसि','snihyasi'),'双数',('स्निह्यथः','snihyathaḥ'),'2nd sg → 2nd du'),
      (('मुञ्चतः','muñcataḥ'),'复数',('मुञ्चन्ति','muñcanti'),'3rd du → 3rd pl'),
      (('लिखावः','likhāvaḥ'),'复数',('लिखामः','likhāmaḥ'),'1st du → 1st pl'),
      (('विन्दथ','vindatha'),'单数',('विन्दसि','vindasi'),'2nd pl → 2nd sg'),
      (('हरन्ति','haranti'),'双数',('हरतः','harataḥ'),'3rd pl → 3rd du')],K))
    A('</div>')

    # ---- 7.3 deferred ----
    A('<div class="card"><h3 style="margin-top:0">7.3　2026 年期中补考（Deferred First In-Class Test, 9 Nov 2026） <span class="tag t-off">老师答案</span></h3>')
    A(trans_part('Part 1　梵译英',[
      (W('इच्छन्ति न तु विन्दन्ति ।','icchanti na tu vindanti.'),'<p><i>They want [it], but they do not find [it].</i></p>'),
      (W('अत्र क्षिपामि । किं न हरथ ।','atra kṣipāmi. kiṃ na haratha.'),'<p><i>I throw [it] here. Why do you (plur.) not take [it]? / Do you (plur.) not take [it]?</i></p>'),
      (W('अपि बोधन्ति ।','api bodhanti.'),'<p><i>Do they understand? / Are they awake?</i></p>'),
      (W('अपि भरथः मुञ्चथः वा ।','api bharathaḥ muñcathaḥ vā.'),'<p><i>Do you two carry [it] or release [it]?</i></p>'),
      (W('न तु लुम्पामि ।','na tu lumpāmi.'),'<p><i>But I do not rob.</i></p>'),
      (W('तत्र गच्छथ विशथ च ।','tatra gacchatha viśatha ca.'),'<p><i>You (plur.) go there and enter.</i></p>')],K))
    A(trans_part('Part 2　英译梵',[
      ('The two of us find and take.',W('विन्दावः हरावः च ।','vindāvaḥ harāvaḥ ca.')),
      ('We [plur.] see here, but they do not see there.',W('अत्र पश्यामः तत्र तु न पश्यन्ति ।','atra paśyāmaḥ tatra tu na paśyanti.')+'<small class="mu">亦可：atra paśyāmaḥ na tu tatra paśyanti</small>'),
      ('Are the two of them writing?',W('अपि लिखतः ।','api likhataḥ.')+'<small class="mu">亦可：किं लिखतः kiṃ likhataḥ</small>'),
      ('Why are the two of you happy?',W('किं हृष्यथः ।','kiṃ hṛṣyathaḥ.')),
      ('I do not remember.',W('न स्मरामि ।','na smarāmi.')),
      ('She sees or she finds.',W('पश्यति विन्दति वा ।','paśyati vindati vā.'))],K))
    A(tf_part('Part 3　改数',[
      (('स्निह्यन्ति','snihyanti'),'单数',('स्निह्यति','snihyati'),'3rd pl → 3rd sg'),
      (('लिखसि','likhasi'),'双数',('लिखथः','likhathaḥ'),'2nd sg → 2nd du'),
      (('गच्छावः','gacchāvaḥ'),'单数',('गच्छामि','gacchāmi'),'1st du → 1st sg'),
      (('मुञ्चथ','muñcatha'),'单数',('मुञ्चसि','muñcasi'),'2nd pl → 2nd sg'),
      (('क्षिपति','kṣipati'),'复数',('क्षिपन्ति','kṣipanti'),'3rd sg → 3rd pl'),
      (('हृष्यामः','hṛṣyāmaḥ'),'双数',('हृष्यावः','hṛṣyāvaḥ'),'1st pl → 1st du')],K))
    A('</div>')

    # ---- 7.4 2025 Test 1 ----
    A('<div class="card"><h3 style="margin-top:0">7.4　2025 年期中考试（First In-Class Test, 10 Nov 2025, 45 分钟） <span class="tag t-off">老师答案</span></h3>')
    A('<p><small>答案来自老师在 Moodle Week 5 发布的复习说明。</small></p>')
    A(trans_part('Part 1　梵译英',[
      (W('विशामः न तु पश्यथ ।','viśāmaḥ na tu paśyatha.'),'<p><i>We enter, but you (pl.) do not see.</i></p>'),
      (W('विशामि । किं न पश्यति ।','viśāmi. kiṃ na paśyati.'),'<p><i>I enter. [Why] does he/she not see?</i></p>'),
      (W('न तु भरन्ति ।','na tu bharanti.'),'<p><i>But they do not carry.</i></p>'),
      (W('अपि स्निह्यसि ।','api snihyasi.'),'<p><i>Do you (sg.) love?</i></p>'),
      (W('अपि स्मरथः ।','api smarathaḥ.'),'<p><i>Do you two remember?</i></p>'),
      (W('तत्र विशतः ।','tatra viśataḥ.'),'<p><i>The two of them enter there.</i></p>')],K))
    A(trans_part('Part 2　英译梵',[
      ('The two of us understand and remember.',W('बोधावः स्मरावः च ।','bodhāvaḥ smarāvaḥ ca.')),
      ('He goes there and does not enter here.',W('तत्र गच्छति अत्र च न विशति ।','tatra gacchati atra ca na viśati.')+'<small class="mu">亦可：तत्र गच्छति अत्र न विशति च । tatra gacchati atra na viśati ca.</small>'),
      ('Are you (sg.) writing?',W('किं लिखसि ।','kiṃ likhasi.')),
      ('Why are they happy?',W('किं हृष्यन्ति ।','kiṃ hṛṣyanti.')),
      ('You (pl.) are not awake.',W('न बोधथ ।','na bodhatha.')),
      ('The two of them do not see.',W('न पश्यतः ।','na paśyataḥ.'))],K))
    A(tf_part('Part 3　改数',[
      (('बोधसि','bodhasi'),'复数',('बोधथ','bodhatha'),'2nd sg → 2nd pl'),
      (('विशथः','viśathaḥ'),'单数',('विशसि','viśasi'),'2nd du → 2nd sg'),
      (('स्मरथ','smaratha'),'单数',('स्मरसि','smarasi'),'2nd pl → 2nd sg'),
      (('स्निह्यामि','snihyāmi'),'双数',('स्निह्यावः','snihyāvaḥ'),'1st sg → 1st du'),
      (('भरति','bharati'),'复数',('भरन्ति','bharanti'),'3rd sg → 3rd pl'),
      (('हृष्यामि','hṛṣyāmi'),'复数',('हृष्यामः','hṛṣyāmaḥ'),'1st sg → 1st pl')],K))
    A('</div></section>')
    return ''.join(o)
