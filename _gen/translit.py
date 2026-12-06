V={'a':('अ',''),'ā':('आ','ा'),'i':('इ','ि'),'ī':('ई','ी'),'u':('उ','ु'),'ū':('ऊ','ू'),'ṛ':('ऋ','ृ'),'ṝ':('ॠ','ॄ'),'e':('ए','े'),'ai':('ऐ','ै'),'o':('ओ','ो'),'au':('औ','ौ')}
C={'kh':'ख','gh':'घ','ch':'छ','jh':'झ','ṭh':'ठ','ḍh':'ढ','th':'थ','dh':'ध','ph':'फ','bh':'भ','k':'क','g':'ग','ṅ':'ङ','c':'च','j':'ज','ñ':'ञ','ṭ':'ट','ḍ':'ड','ṇ':'ण','t':'त','d':'द','n':'न','p':'प','b':'ब','m':'म','y':'य','r':'र','l':'ल','v':'व','ś':'श','ṣ':'ष','s':'स','h':'ह'}
def dev(w):
    out='';i=0;pend=False
    while i<len(w):
        two=w[i:i+2]
        if two in C or w[i] in C:
            k=two if two in C else w[i]
            if pend: out+='्'
            out+=C[k];pend=True;i+=len(k);continue
        k=two if two in ('ai','au') else w[i]
        if k in V:
            out+= V[k][1] if pend else V[k][0];pend=False;i+=len(k);continue
        if w[i]=='ṃ':
            if pend: out+='्'
            out+='ं';pend=False;i+=1;continue
        if w[i]=='ḥ':
            if pend: out+='्'
            out+='ः';pend=False;i+=1;continue
        if pend: out+='्';pend=False
        out+=w[i];i+=1
    if pend: out+='्'
    return out
def sent(s):
    return ' '.join(dev(x) for x in s.split())+' ।'
if __name__=='__main__':
    for t in ['īśvarasya gṛhaṃ viśāmaḥ','bālau aśvābhyāṃ saha vanaṃ viśataḥ','īśvara kim icchasi','śūrau yuddhāt mitraṃ bharataḥ','īśvarāḥ pāpānāṃ narāṇām aśvān haranti gṛhāṇi ca lumpanti','vṛkṣe eva phalāni paśyāmi','api kṣatriyāḥ pāpān yuddhe pātayanti','śūraḥ aśvaḥ vyāghrāt naraṃ rakṣati','bālau kim atra tiṣṭhathaḥ na ca gṛhe bhavathaḥ','nṛpāya janāḥ bālāḥ iva priyāḥ','siṃhau','hṛṣyanti']:
        print(sent(t))
