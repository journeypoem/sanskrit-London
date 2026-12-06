# -*- coding: utf-8 -*-
# 高频词 32 个（复习包 34 句 ＋ 2025 期末 12 题，按词条计数）。2026-12-04
# 每个形式：(IAST, 语法, 中文, 英文, 是否出现在 2025 期末)
from translit import dev
HF=[
('bāla',[('bālaḥ','主·单','孩子','the child',0),('bālau','主/宾/呼·双','两个孩子；孩子俩啊','the two children; children (du.)! (voc.)',1),('bālāḥ','主·复','孩子们','the children',0),('bālasya','属·单','孩子的','the child’s',0),('bālaiḥ','具·复','和孩子们（saha）','with the children',1)],12,'梵译英1、英译梵1',14),
('ca',[],9,'梵译英3、英译梵1',13),
('aśva',[('aśvaḥ','主·单','马','the horse',0),('aśvāḥ','主·复','马（复）','the horses',0),('aśvān','宾·复','马（复，宾语）','the horses (obj.)',0),('aśvābhyām','具·双','和两匹马','with the two horses',0),('aśvau','宾·双','两匹马（宾语）','the two horses (obj.)',1),('aśvānām','属·复','马（复）的','of the horses',1),('aśve → aśveṣu','处 单→复（改数）','在马上 → 在马（复）上','on the horse → on the horses',1)],7,'梵译英1、英译梵1、改数1',10),
('mitra',[('mitram','主/宾·单','朋友','the friend',1),('mitrāṇi','主/宾·复','朋友们','the friends',1),('mitrasya','属·单','朋友的','the friend’s',0),('mitreṇa','具·单','和朋友','with the friend',1),('mitre','主·双','两个朋友','the two friends',1),('mitraiḥ → mitreṇa','具 复→单（改数）','和朋友们 → 和朋友','with the friends → with the friend',1)],5,'梵译英2、英译梵1、改数1',9),
('gṛha',[('gṛham','宾·单','房子（宾语）；回家','the house; home',1),('gṛhe','处·单','在房子里；在家','in the house; at home',0),('gṛhāt','从·单','从房子里','from the house',0),('gṛhāṇi','宾·复','房子（复）','the houses',0)],7,'英译梵1',8),
('vana',[('vanam','宾·单','森林（去处）','the forest',1),('vane','处·单','在森林里','in the forest',0),('vanāt','从·单','从森林','from the forest',0),('vana → vane','呼 单→双（改数）','森林啊 → 两片森林啊','O forest → O two forests',1)],6,'梵译英1、改数1',8),
('śūra',[('śūraḥ','主·单','英雄','the hero',0),('śūrau','主·双','两个英雄','the two heroes',0),('śūrāḥ','主/呼·复','勇敢的（人们）；勇士们啊','heroic (men); O heroic men',0),('śūrāṇi','主·复·中','勇敢的（朋友们，中性）','heroic (friends, n.)',0),('śūrasya','属·单','英雄的','the hero’s',1),('śūraḥ → śūrau','主 单→双（改数）','英雄 → 两个英雄','the hero → the two heroes',1)],6,'英译梵1、改数1',8),
('phala',[('phalāni','主/宾·复','果子（复）','fruits',1)],7,'英译梵1',8),
('īśvara',[('īśvara','呼·单','主人啊','O master',0),('īśvarāḥ','主/呼·复','主人们；主人们啊','the masters; O masters',1),('īśvarasya','属·单','主人的','the master’s',0)],5,'梵译英1',6),
('api',[],4,'梵译英1、英译梵1',6),
('nara',[('naraḥ','主·单','男人','the man',0),('naram','宾·单','男人（宾语）','the man (obj.)',0),('narāḥ','主/呼·复','男人们；人们啊','the men; O men',0),('narāṇām','属·复','男人们的','of the men',0)],6,'—',6),
('bodhati',[('bodhati','三·单','他／她理解','s/he understands',0),('bodhanti','三·复','他们理解','they understand',0),('bodhāmi','一·单','我理解','I understand',1),('bodhataḥ','三·双','他们俩理解','the two understand',1)],3,'梵译英1、英译梵1',5),
('smarati',[('smarati','三·单','他／她记得','s/he remembers',0),('smarāmi','一·单','我记得','I remember',0),('smaratha','二·复','你们记得','you (pl.) remember',1),('smaranti','三·复','他们记得','they remember',1)],3,'梵译英1、英译梵1',5),
('iti',[],3,'梵译英1、英译梵1',5),
('pāpa',[('pāpān','宾·复·阳','坏人；邪恶的（人）','the evil (men)',1),('pāpānām','属·复·阳','坏人们的','of the evil (men)',0),('pāpāni','主·复·中','坏的（朋友们，中性）','bad (friends, n.)',0),('pāpaḥ','主·单·阳','邪恶的（国王）','the evil (king)',1)],3,'梵译英1、英译梵1',5),
('nagara',[('nagaram','宾·单','城市（去处）','the city',0),('nagarāṇi','宾·复','城市（复）','the cities',1),('nagarasya → nagarāṇām','属 单→复（改数）','城市的 → 城市（复）的','of the city → of the cities',1)],2,'梵译英2、改数1',5),
('kim',[],3,'梵译英1',4),
('puruṣa',[('puruṣaḥ','主·单','仆人','the servant',0),('puruṣam','宾·单','仆人（宾语）','the servant (obj.)',0),('puruṣeṇa','具·单','由仆人','by the servant',0),('puruṣasya','属·单','那个人的','the man’s',0)],4,'—',4),
('deva',[('devaḥ','主·单','神','god',0),('devasya','属·单','神的','the god’s',0),('deva','呼·单','神啊','O god',1),('devāḥ','主·复','众神','the gods',1)],2,'梵译英1、英译梵1',4),
('yuddha',[('yuddhe','处·单','在战斗中','in the fight',0),('yuddhāt','从·单','从战斗中；因为战斗','from / because of the fight',0),('yuddheṣu','处·复','在（多场）战斗中','in the battles',1)],3,'梵译英1',4),
('nṛpa',[('nṛpaḥ','主·单','国王','the king',1),('nṛpāya','为·单','对国王来说','to the king',0),('nṛpam → nṛpān','宾 单→复（改数）','国王（宾语）→ 国王们（宾语）','the king → the kings (obj.)',1)],2,'英译梵1、改数1',4),
('prati',[],3,'梵译英1',4),
('paśyati',[('paśyāmi','一·单','我看见','I see',0),('paśyataḥ','三·双','他俩看见','the two see',0),('paśyatha','二·复','你们看见','you (pl.) see',0),('paśyati','三·单','他／她看见','s/he sees',1)],3,'梵译英1',4),
('viśati',[('viśāmaḥ','一·复','我们进入','we enter',0),('viśataḥ','三·双','他俩进入','the two enter',0),('viśasi','二·单','你进入','you (sg.) enter',1)],2,'英译梵1',3),
('saha',[],2,'英译梵1',3),
('hṛṣyati',[('hṛṣyanti','三·复','他们高兴','they are happy',1)],2,'英译梵1',3),
('vyāghra',[('vyāghram','宾·单','老虎（宾语）','the tiger',0),('vyāghrān','宾·复','老虎（复，宾语）','the tigers',0),('vyāghre','处·单','（扔）向老虎','at the tiger',0)],3,'—',3),
('vṛkṣa',[('vṛkṣe','处·单','在树上','in the tree',0),('vṛkṣāḥ','主·复','树（复）','the trees',0),('vṛkṣebhyaḥ','从·复','从树上（复）','from the trees',1)],2,'英译梵1',3),
('eva',[],3,'—',3),
('nayati',[('nayāmaḥ','一·复','我们带领','we lead',0),('nayāmi','一·单','我带','I lead',0),('nayati','三·单','他／她带','s/he leads',1)],2,'梵译英1',3),
('pātayati',[('pātayanti','三·复','他们使……落下','they make … fall',0),('pātayatha','二·复','你们使……落下','you (pl.) make … fall',1),('pātayati','三·单','他／她使……落下','s/he makes … fall',1)],1,'梵译英1、英译梵1',3),
('putra',[('putraḥ','主·单','儿子','the son',0),('putre','处·单','（爱）儿子','(loves) the son',0)],3,'—',3),
]
HF+=[
('siṃha',[('siṃhau','宾·双','两头狮子（宾语）','the two lions',0),('siṃhān','宾·复','狮子（复，宾语）','the lions',1)],1,'梵译英1',2),
('kṣatriya',[('kṣatriyāḥ','主·复','武士们','the warriors',0),('kṣatriyān','宾·复','武士（复，宾语）','the warriors (obj.)',1)],1,'梵译英1',2),
('vardhayati',[('vardhayanti','三·复','他们使……增长','they make … grow',0),('vardhayathaḥ','二·双','你们俩使……增长','you two make … grow',1)],1,'梵译英1',2),
('drāvayati',[('drāvayanti','三·复','他们驱赶','they chase / make … run',0),('drāvayathaḥ','二·双','你们俩驱赶','you two drive / make … run',1)],1,'梵译英1',2),
('guṇa',[('guṇān','宾·复','美德、优点（复，宾语）','the virtues, (good) qualities',1)],1,'英译梵1',2),
('kṣetra',[('kṣetram','宾·单','田地（去处）','to the field',0),('kṣetre','处·单','在田里','in the field',1)],1,'英译梵1',2),
]
HF+=[
('hārayati',[('hārayati','三·单','他让（某人）搬；让人把……搬走','s/he has … carried',0)],2,'—',2),
('harati',[('harati','三·单','他／她搬、拿','s/he carries, takes',0),('haranti','三·复','他们拿走','they take',0)],2,'—',2),
('na',[],2,'—',2),('atra',[],2,'—',2),('tu',[],1,'—',1),('vā',[],1,'—',1),('iva',[],1,'—',1),('tatra',[],1,'—',1),
]
EXTRA={'hārayati':'两种结构（附加 #6、#7，老师 12-03 课上强调）：hārayati phalāni <b>puruṣam</b> 宾格＋宾格“他让仆人搬果子”；hārayati phalāni <b>puruṣeṇa</b> 宾格＋具格“他让果子被仆人搬走”。原句 puruṣaḥ harati phalāni（附加 #5）。',
'harati':'使役 → hārayati（见上一行）'}
IND_USE={'ca':'不变形。跟在第二项（或第二个分句）的第一个词后：bālāḥ … bodhanti hṛṣyanti <b>ca</b>','api':'不变形。句首，有呼格时在呼格后：<b>api</b> kṣatriyāḥ … pātayanti；īśvarāḥ <b>api</b> …',
'iti':'不变形。放在引语最后一个词后：aśvāḥ yuddhāt hṛṣyanti <b>iti</b> śūraḥ bodhati','kim':'不变形（元音前写 kim，辅音前 kiṃ）。“为什么”在句首／呼格后；“什么”放在动词前',
'prati':'不变形。跟在宾格后：nagaraṃ <b>prati</b>“朝城市”','saha':'不变形。跟在具格后：mitreṇa <b>saha</b>“和朋友一起”','na':'不变形。紧贴动词前：bālaḥ mitrasya vacanāni <b>na</b> smarati（Ch. 6 #13）；第二个分句以 na 开头时说 <b>na ca</b>：na ca gṛhe bhavathaḥ（Ch. 7 #4）','atra':'不变形。“这里”，多在句首或分句首：devaḥ <b>atra</b> vane iti bālaḥ bodhati（Ch. 6 #8）；呼格后：bālau kim <b>atra</b> tiṣṭhathaḥ（Ch. 7 #4）','tu':'不变形。跟在分句第一个词后：dūtaḥ <b>tu</b> duḥkham eva vindati（附加 #1）','vā':'不变形。跟在最后一个选项后：śūrāṇi pāpāni <b>vā</b>（Ch. 6 #10）','iva':'不变形。跟在比较对象后，比较双方同格：bālāḥ <b>iva</b> priyāḥ（Ch. 6 #9）','tatra':'不变形。“那里”，句首：<b>tatra</b> vane putraḥ phalāni vindati（附加 #1）','eva':'不变形。跟在要强调的词后：mitrāṇi <b>eva</b> smarāmi“我只记得朋友”'}
