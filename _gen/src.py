# 网站内容 → Moodle 源文件链接（需登录 SOAS Moodle 或输入访客密码）
M='https://moodle.soas.ac.uk/mod/resource/view.php?id='
C='https://moodle.soas.ac.uk/course/view.php?id=44939'
SRC={
 'ch4':(M+'1169530','CIS Ch. 4'),
 'pres':(M+'1169369','The Present Tense: Table'),
 'ch6':(M+'1169393','CIS Ch. 6'),
 'decl':(M+'1169370','Declension Tables (a-stems)'),
 'retro':(M+'1337790','Internal Retroflexion'),
 'w7':(C+'#section-7','Moodle Week 7 说明'),
 'w10':(C+'#section-10','Moodle Week 10 说明'),
 'ch7':(M+'1172015','CIS Ch. 7 (complete)'),
 'vocab':(M+'1490273','Final Exam Revision Pack'),
 'pack':(M+'1490273','Final Exam Revision Pack'),
 'w9':(C+'#section-9','Moodle Week 9 说明'),
 'ex4':(M+'1490268','Chapter 6: Sentences and Key'),
 'ex7':(M+'1172867','Sentences from CIS Chapter 7'),
 'key':(M+'1174463','Ruppel, Key to the Exercises'),
 't2025':(M+'1490271','2025 Second In-Class Test S1A'),
 't1':(M+'1490262','2026 First In-Class Test'),
 't1k':(M+'1490263','2026 Answer Key'),
 'def':(M+'1490264','2026 Deferred Test'),
 'defk':(M+'1490267','Deferred Answer Key'),
 't1old':(M+'1487312','In-Class Test 2025-26'),
 'w5':(C+'#section-5','Moodle Week 5（含答案）'),
 'ch5':(M+'1169531','CIS Ch. 5'),
}
def S(*keys):
    a=' · '.join(f'<a href="{SRC[k][0]}" target="_blank" rel="noopener">{SRC[k][1]}</a>' for k in keys)
    return f'<span class="src">源文件：{a}</span>'
# 标题前缀 → 源文件
HEAD={
 '表 0.1　考试范围':('w10',),
 '表 1.2　主题动词现在时变位范例':('pres','ch4'),
 '1.3　使役动词与第十类动词':('ch7',),
 '表 2.1　a 词干名词变格':('decl','ch6'),
 '表 2.1a　阳性 a 词干变格':('decl','ch6'),
 '表 2.1b　中性 a 词干变格':('decl','ch6'),
 '2.2　内部卷舌化 n → ṇ':('retro','w7'),
 '3.5　例句解析：2025 年期末梵译英':('t2025',),
 '模块四　词汇':('vocab',),
}
def inject(html):
    import re
    n=0
    for pre,keys in HEAD.items():
        i=html.find(pre)
        if i<0: continue
        # 找到该标题所在 h2/h3/caption 的结束标签
        m=re.compile(r'</(h2|h3|caption)>').search(html,i)
        if not m: continue
        html=html[:m.start()]+' '+S(*keys)+html[m.start():]; n+=1
    return html,n
