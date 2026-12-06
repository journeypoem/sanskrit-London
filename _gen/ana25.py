# -*- coding: utf-8 -*-
from build import W,WI

def ana(T):
    A=[]
    def parse_tbl(rows):
        return T('','',['词 Word','分析 Analysis','功能 Function'],rows)
    A.append('<details><summary>逐词分析 '+WI('बालौ किं नगराणि वर्धयथः सिंहान् च नगराणि प्रति द्रावयथः','bālau kiṃ nagarāṇi vardhayathaḥ siṃhān ca nagarāṇi prati drāvayathaḥ')+'</summary>'+
     parse_tbl([[W('बालौ','bālau'),'-au：主、宾、呼格双数；动词为第二人称双数 → <b>呼格</b>','称呼：两个孩子啊'],
      [W('किं','kiṃ'),'不变词','why?（老师也接受作一般疑问标记）'],
      [W('नगराणि','nagarāṇi'),'中性宾格复数（卷舌化）','vardhayathaḥ 的宾语'],
      [W('वर्धयथः','vardhayathaḥ'),'vardhaya- + -thaḥ（第二人称双数）','你们俩使……增长'],
      [W('सिंहान्','siṃhān'),'阳性宾格复数','drāvayathaḥ 的宾语'],
      [W('नगराणि प्रति','nagarāṇi prati'),'宾格 + prati','朝向城市'],
      [W('द्रावयथः','drāvayathaḥ'),'drāvaya- + -thaḥ','你们俩驱赶……']])+
     '<p>老师译文：<i>Children (du.), why are you (du.) making the cities grow and chasing the lions towards the cities?</i></p></details>')
    A.append('<details><summary>逐词分析 '+WI('ईश्वराः अपि पापान् क्षत्रियान् युद्धेषु पातयथ मित्राणि च स्मरथ','īśvarāḥ api pāpān kṣatriyān yuddheṣu pātayatha mitrāṇi ca smaratha')+'</summary>'+
     parse_tbl([[W('ईश्वराः','īśvarāḥ'),'-āḥ：主格或呼格复数；动词为第二人称复数 → <b>呼格</b>','称呼：主人们啊'],
      [W('अपि','api'),'不变词','一般疑问'],
      [W('पापान् क्षत्रियान्','pāpān kṣatriyān'),'形容词 + 名词，阳性宾格复数（性、数、格一致）','pātayatha 的宾语'],
      [W('युद्धेषु','yuddheṣu'),'处格复数','在战斗中'],
      [W('पातयथ','pātayatha'),'pātaya- + -tha（第二人称复数）','你们使……倒下'],
      [W('मित्राणि','mitrāṇi'),'中性宾格复数（卷舌化）','smaratha 的宾语'],
      [W('स्मरथ','smaratha'),'smara- + -tha','你们记得']])+
     '<p>老师译文：<i>Masters, do you bring down the evil warriors in the fights and remember [your] friends?</i></p></details>')
    
    return A
