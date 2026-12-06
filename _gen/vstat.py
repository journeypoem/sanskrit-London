# 默写记录：截至 2026-11-23（全表 5/3 次 + 11-23 弱词表 1 次）
# status: ok 从未写错 / review 错过、最近一次已写对 / weak 最近一次仍写错 / missed 最近一次漏默
ASOF='2026-11-29'
D={
'gacchati':(0,'ok'),'viśati':(0,'ok'),'tiṣṭhati':(1,'review'),'dravati':(0,'ok'),'patati':(0,'ok'),
'nayati':(3,'review'),'bharati':(2,'review'),'harati':(0,'missed'),'paśyati':(4,'weak'),'bodhati':(1,'review'),
'smarati':(0,'ok'),'cintayati':(1,'review'),'icchati':(0,'ok'),'snihyati':(0,'ok'),'hṛṣyati':(0,'ok'),
'karoti':(0,'ok'),'kṣipati':(1,'review'),'likhati':(0,'ok'),'muñcati':(1,'review'),'lumpati':(0,'ok'),
'tyajati':(1,'review'),'vindati':(3,'review'),'bhavati':(4,'review'),'vardhati':(1,'review'),
'pātayati':(1,'review'),'drāvayati':(0,'ok'),'vardhayati':(1,'review'),'hārayati':(0,'ok'),
'gṛham':(0,'ok'),'nagaram':(1,'review'),'puram':(3,'weak'),'kṣetram':(0,'ok'),'vanam':(1,'review'),
'phalam':(1,'review'),'mitram':(0,'ok'),'vacanam':(1,'review'),'yuddham':(1,'review'),
'naraḥ':(1,'review'),'janaḥ':(0,'ok'),'bālaḥ':(1,'review'),'putraḥ':(3,'review'),'puruṣaḥ':(4,'weak'),
'dūtaḥ':(1,'review'),'nṛpaḥ':(1,'review'),'īśvaraḥ':(4,'review'),'kṣatriyaḥ':(4,'review'),'devaḥ':(0,'ok'),
'aśvaḥ':(2,'review'),'siṃhaḥ':(2,'review'),'vyāghraḥ':(2,'review'),'grāmaḥ':(3,'weak'),'vṛkṣaḥ':(4,'weak'),
'guṇaḥ':(1,'review'),'vedaḥ':(0,'ok'),'ślokaḥ':(5,'weak'),
'pāpa':(0,'ok'),'priya':(0,'ok'),'śūra':(1,'review'),'sukha':(0,'ok'),'duḥkha':(6,'weak'),
}
def key(iast):
    k=iast.split(' / ')[-1].rstrip('-')
    return k
STY={'ok':('var(--ok-bg,#e3f1e4)','var(--ok-fg,#1f6b2a)'),'review':('#fff1cc','#7a5600'),
     'weak':('#fde2e1','#a1261f'),'missed':('#ececec','#555')}
def badge(iast):
    k=key(iast)
    if k not in D: return ''
    n,s=D[k]
    txt={'ok':'已掌握','review':f'错过 {n} 次 · 最近已对','weak':f'错 {n} 次 · 最近仍错','missed':(f'错过 {n} 次 · ' if n else '')+'最近漏默'}[s]
    bg,fg=STY[s]
    return f'<span class="tag" style="margin-left:6px;background:{bg};color:{fg};white-space:nowrap">{txt}</span>'

# 弱词表：(天城体, IAST, 中文, 常错点, 正确写法要点)
WEAK=[
('पुरम्','puram','城市（n.）','11-29 归到了“村庄 village”下面','puram 是<b>城市</b>（city），村庄是 grāmaḥ'),
('ईश्वरः','īśvaraḥ','主','漏 ra；漏开头长 ī；11-24 ra 写成了 ya；11-29 已写对','ī-śva-<b>raḥ</b> 三个音节，开头 <b>ई</b>；最后是 <b>र</b>（ra），不是 य（ya）'),
('दुःख','duḥkha','不幸的；苦','漏 visarga；u 写成长 ū；11-24、11-29 ḥ、kh 已对，仍写长 ū（दूःख）','<b>दुः</b> + <b>ख</b>（kh，不是 ग g），短 u'),
('पश्यति','paśyati','看见','写成 paśayati ／ पशायति（11-23、11-29 仍是）','ś、y 连写成 <b>श्य</b>，中间没有 a'),
('पुरुषः','puruṣaḥ','人；仆人','写成 पुहणः；11-29 写成中性 puruṣyam ／ पुरुष्यम्','<b>रु</b> 特殊写法；结尾 <b>ष</b> 不是 ण'),
('श्लोकः','ślokaḥ','诗句','写成 ślokha；11-24 漏 क；11-29 क 对了，但漏了 ḥ（śloka ／ श्लोक）','两块：<b>श्लो</b>｜<b>कः</b>，k 不能漏；ो ＝ 竖线 ा ＋ 上方一笔；不送气 <b>क</b>'),
('वृक्षः','vṛkṣaḥ','树','IAST 漏 a；11-23 क、ष 分开写；11-29 写成中性 vṛkṣam ／ वृक्षम्','<b>वृ</b> + <b>क्ष</b>（一个整体，不拆成 क + ष）+ ः'),
('ग्रामः','grāmaḥ','村庄','11-24 写成 gṛham；11-29 写成 ग्राम्（漏 -aḥ）','<b>ग्रा</b> + <b>म</b> + ः，grā-maḥ（村口拴着一匹马）；不要和 gṛham 房子混'),
('हरति','harati','拿；携带','11-22、11-29 漏默；11-24 已写对','ह-र-ति'),
]
PAIRS=[
('नयति nayati 带领','त्यजति tyajati 舍弃','只有 tyajati 有 t：<b>त्य</b>'),
('पुरम् puram 城市（n.）','पुत्रः putraḥ 儿子（m.）','城没有 t；儿子是 <b>त्र</b>'),
('पुत्रः putraḥ 儿子','पुरुषः puruṣaḥ 人','pu-<b>tra</b>ḥ ／ pu-<b>ru</b>-ṣaḥ'),
('अश्वः aśvaḥ 马','ईश्वरः īśvaraḥ 主','马：<b>a</b>-śvaḥ；主：<b>ī</b>-śva-<b>ra</b>ḥ'),
('भवति bhavati 是','भरति bharati 携带','都是 <b>भ bh</b>，不是 फ ph'),
('श्लोकः ślokaḥ 诗句（k）','सुख sukha、दुःख duḥkha（kh）','śloka 不送气 <b>क</b>；sukha、duḥkha 送气 <b>ख</b>'),
('क्षत्रियः kṣatriyaḥ 武士','क्षेत्रम् kṣetram 田地','kṣa-<b>tri</b>-yaḥ ／ kṣe-<b>tra</b>m'),
('ग्रामः grāmaḥ 村庄（m.）','गृहम् gṛham 房子（n.）','村：<b>ग्रा</b> r 斜线在下 + 长 ā，结尾 -aḥ；房：<b>गृ</b> 元音 ṛ 小钩 + ह，结尾 -am'),
]
def weak_section(W,T):
    o=['<h3>弱词表：每天先默这一组 <small>Weak words to practise daily</small></h3>']
    o.append(f'<p class="note">依据截至 {ASOF} 的默写记录（全表默写：动词 5 次、名词与形容词 3 次；弱词表默写 3 次）。共 {len(WEAK)} 个词，排序：<b>最近仍错</b> → <b>漏默</b> → <b>最近已对</b>（各组内按写错次数）。每天默写这一组，每个词天城体和 IAST 各写 3 遍。标“最近已对”的词<b>再对一次</b>（连续两次全对）就移出本表。</p><p class="note"><b>已移出</b>（连续两次全对）：bhavati、nayati、putraḥ、aśvaḥ、vyāghraḥ、pātayati、dūtaḥ、cintayati（11-24）；kṣatriyaḥ、vindati（11-29）。<br><b>阳性还是中性？</b>期末名词里<b>中性只有 9 个</b>：gṛham、nagaram、puram、kṣetram、vanam、phalam、mitram、vacanam、yuddham（词典形 -am）；其余名词都是<b>阳性 -aḥ</b>（puruṣaḥ、vṛkṣaḥ、grāmaḥ、ślokaḥ……）。之后每 3 天全表默写时复查。</p>')
    order={'weak':0,'missed':1,'review':2}
    lst=sorted(WEAK,key=lambda r:(order[D[key(r[1])][1]],-D[key(r[1])][0]))
    rows=[[str(n+1),W(d,i),z,badge(i).replace('margin-left:6px;',''),e,r] for n,(d,i,z,e,r) in enumerate(lst)]
    o.append(T('表 4.W　弱词表','Weak words: still wrong or missed in the latest dictation',['#','词 Word','意义','记录','常错点','写法要点'],rows))
    o.append('<p class="note"><b>下面各表的标签</b>：<span class="tag" style="background:#e3f1e4;color:#1f6b2a">已掌握</span> 从未写错；<span class="tag" style="background:#fff1cc;color:#7a5600">错过 N 次 · 最近已对</span> 每 3 天复查；<span class="tag" style="background:#fde2e1;color:#a1261f">错 N 次 · 最近仍错</span> 和 <span class="tag" style="background:#ececec;color:#555">最近漏默</span> 都在弱词表里。不变词还没有默写过，沿用期中标记。</p>')
    return ''.join(o)
