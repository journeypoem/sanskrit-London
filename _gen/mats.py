# -*- coding: utf-8 -*-
from src import M
NEW='<span class="tag t-new">2026-12-02 新增</span>'
def L(title,rid): return f'<a href="{M}{rid}" target="_blank" rel="noopener">{title}</a>' if rid else title
OPT=lambda t:f'<b class="opt">（{t}）</b>'
ROWS=[
# (title, rid, teacher label, moodle weeks, site use, date added, folder)
('A. 考试范围内（Week 10 四项）',),
('Final Exam Revision Pack','1490273','老师：词汇见复习包；12-03 课上强调：复习包就是全部重点','W9、W10','模块四 词汇（核对）；模块七 ② 复习包附加句；表 1.3 例句；表 0.1 说明','2026-12-02','00_SOAS_Final Exam_Revision Pack.pdf'),
('Final In-Class Test Vocabulary List','1338142','内容已并入复习包','W6–W8','模块四 词汇（75 项）','2026-11-12','01_范围与词汇'),
('CIS Chapter 4','1169530','','W4–W6','模块一 现在时变位','2026-11-12','02_动词变位'),
('The Present Tense: Table','1169369','','W4','表 1.2','2026-11-12','02_动词变位'),
('CIS, Chapter 6','1169393','','W6、W7','模块二 变格','2026-11-12','03_名词变格'),
('Declension Tables (a-stems)','1169370','老师：只需前两张表（阳性、中性）','W6、W7','表 2.1；表 2.1a、2.1b（2026-11-19）','2026-11-12','03_名词变格'),
('Internal Retroflexion','1337790','','W7、W8','2.2 卷舌化列表；考点说明（2026-11-25）','2026-11-12','03_名词变格'),
('Chapter 6: Sentences and Key','1490268','','W6、W7','模块七 ② 复习包（2026-11-25）；模块八 ② 反过来用（2026-12-03）','2026-11-12','04_考试句子'),
('Sentences from CIS Chapter 7','1172867','','W8、W9','模块七 ② 复习包；模块八 ② 反过来用','2026-11-25','04_考试句子'),
("Antonia Ruppel's Key Answers to her own exercises in CIS",'1174463','','W9','模块七、八 ③：第 2、8、10 句译文（复习包没收，但在 Week 10 考试范围里；12-06 从“非重点”改为单独列出）','2026-11-25','04_考试句子'),
('B. 范围外，但网站用来帮助理解或练习',),
('Chapter 7 on Vowel Gradation (complete)','1172015','','W8、W9','1.3 使役与第十类动词；1.4 CIS 元音等级表（2026-11-26）','2026-11-12','期末参考／动词'),
('Vowel Gradation: basic info + table with examples','1169380','','W8','1.4 元音等级','2026-11-25','期末参考／动词'),
('Moodle Week 9 说明：An important note on guṇa',None,'说明文字，不是文件','W9','1.4 下拉“七、老师补充”','2026-12-02','—'),
('2025 Second In-Class Test S1A','1490271','老师：去年结构不同，只作练习，不是今年的模板','W10','3.5 例句解析；模块六、七、八 ① 真题','2026-11-12','05_真题与模拟'),
('Correction Sheet: 2025 In-Class Test S1A','1496090','老师：考试不用写转写和分析，这些只供复习','W10（12-06 新上传）','7.1 及模块六、七、八 ① 真题的答案（替换原参考答案）','2026-12-06','05_真题与模拟'),
('2026 First In-Class Test ＋ 2026 Answer Key','1490262','','W5','模块六、七、八 ① 真题','2026-11-12','期末参考／期中测验'),
('2026 Deferred First In-Class Test ＋ Answer Key','1490264','','W5','模块六、七、八 ① 真题','2026-11-12','期末参考／期中测验'),
('In-Class Test 2025-26','1487312','','W5','模块六、七、八 ① 真题','2026-11-12','期末参考／期中测验'),
('Useful Online Resources (Monier-Williams …)',None,'','W7、W10','模块九 常用网址','2026-11-12','—'),
('Walter Maurer, <i>The Sanskrit Language</i>, “Rattling the Dry Bones of Grammar”, pp. 47–50','1495860','USEFUL FOR REVISION；老师：不用背其中的新词；例子里词末 m 在辅音前写 म्，我们按课上写 ं','W10（12-03 新上传）','未收入正文；要点见 Key Learning 12-03（词尾决定谁做什么，词序自由，宾语放前面表示强调）','—','期末参考'),
('C. 老师标为 OPTIONAL 或提醒小心的材料（放在页面最底部的折叠附录，不考）',),
('A note on roots quoted in guṇa','1494905','OPTIONAL (FOR NOW)','W9（W10 另有一份）','<a href="#optional">附录</a>（摘要）','2026-12-02','期末参考／动词'),
('Michael Coulson on Causatives (Teach Yourself Sanskrit, Ch. 7)','1339019','OPTIONAL','W9','<a href="#optional">附录</a>（摘要）','2026-12-02','期末参考／动词'),
('More sample sentences with causatives（Deshpande）','1173736','OPTIONAL PRACTICE（W9 写 OPTIONAL）','W8、W9','<a href="#optional">附录</a>（摘要）','2026-12-02','期末参考／额外练习'),
('More sentences with a-stems ＋ Correction Sheet','1337789','OPTIONAL PRACTICE','W8','<a href="#optional">附录</a>（12 句 ＋ 老师译文）','2026-12-02','—'),
('Dialogues and Sentences to practice and consolidate a-stems and the present tense',None,'OPTIONAL PRACTICE','W7','<a href="#optional">附录</a>（摘要）','2026-12-02','期末参考／额外练习'),
('Functions of Grammatical Cases',None,'老师：Handle with care，例句有很多高级连音','W6、W7','<a href="#optional">附录</a>（摘要）','2026-12-02','—'),
('D. 网站没有收入',),
('Thematic verb classes',None,'老师：期末不考词根和动词类别','W4–W6','未收入','—','—'),
('CIS Chapter 5 (Road Map: Nominals)','1169531','','W6','未收入（老师指定 pp. 48–9 一致关系，网站在 4.3 讲了）','—','期末参考'),
]
def mats(T):
    rows=[]
    for r in ROWS:
        if len(r)==1:
            rows.append([f'<b>{r[0]}</b>','','','','']); continue
        t,rid,lab,wk,use,dt,fd=r
        title=L(t,rid)+(OPT(lab) if lab else '')
        d=NEW if dt=='2026-12-02' else dt
        rows.append([title,wk,use,d,fd])
    return ('<h3 id="mats">表 0.4　老师材料一览：标注、用途和加入时间 <small>Teacher materials: labels, use on this site, date added</small></h3>'
      '<p class="note">括号里是老师在 Moodle 上的标注（OPTIONAL、OPTIONAL (FOR NOW) 等）或老师的说明。“加入网站”是这份材料的内容第一次放进网站的日期（来自网站的更新记录）；后来补充的部分在“网站用途”里另注日期。“期末文件夹”指电脑里 期末考试 Test 2 文件夹或旁边的 期末参考（非考试范围）文件夹。</p>'
      + T('表 0.4','Teacher materials',['材料（Moodle 标题）','Moodle 位置','网站用途','加入网站','期末文件夹'],rows))
