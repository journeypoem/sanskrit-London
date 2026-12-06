# -*- coding: utf-8 -*-
import html
def seg(parts):
    out=''
    for t,c in parts:
        if c=='st': out+=f'<span class="st">{t}</span>'
        elif c=='': out+=t
        else: out+=f'<span class="{c}">{t}</span>'
    return out
def F(d,i):
    """d,i: list of (text,cls). returns stacked devanagari over IAST"""
    return f'<span class="f"><span class="dv">{seg(d)}</span><span class="ia">{seg(i)}</span></span>'
def W(dev,iast):
    return f'<span class="f"><span class="dv">{dev}</span><span class="ia">{iast}</span></span>'
def WI(dev,iast):  # inline pair
    return f'<span class="dvi">{dev}</span> <span class="iai">{iast}</span>'

H=[]
A=H.append

# ---------- verbs ----------

bhu = {
 ('1','sg'):([('भ','st'),('वा','e L'),('मि','e')],[('bhav','st'),('ā','e L'),('mi','e')]),
 ('1','du'):([('भ','st'),('वा','e L'),('वः','e')],[('bhav','st'),('ā','e L'),('vaḥ','e')]),
 ('1','pl'):([('भ','st'),('वा','e L'),('मः','e')],[('bhav','st'),('ā','e L'),('maḥ','e')]),
 ('2','sg'):([('भव','st'),('सि','e')],[('bhava','st'),('si','e')]),
 ('2','du'):([('भव','st'),('थः','e')],[('bhava','st'),('thaḥ','e')]),
 ('2','pl'):([('भव','st'),('थ','e')],[('bhava','st'),('tha','e')]),
 ('3','sg'):([('भव','st'),('ति','e')],[('bhava','st'),('ti','e')]),
 ('3','du'):([('भव','st'),('तः','e')],[('bhava','st'),('taḥ','e')]),
 ('3','pl'):([('भव','st'),('न्ति','e')],[('bhava','st'),('nti','e')]),
}
pat = {
 ('1','sg'):([('पात','st'),('या','e L'),('मि','e')],[('pātay','st'),('ā','e L'),('mi','e')]),
 ('1','du'):([('पात','st'),('या','e L'),('वः','e')],[('pātay','st'),('ā','e L'),('vaḥ','e')]),
 ('1','pl'):([('पात','st'),('या','e L'),('मः','e')],[('pātay','st'),('ā','e L'),('maḥ','e')]),
 ('2','sg'):([('पातय','st'),('सि','e')],[('pātaya','st'),('si','e')]),
 ('2','du'):([('पातय','st'),('थः','e')],[('pātaya','st'),('thaḥ','e')]),
 ('2','pl'):([('पातय','st'),('थ','e')],[('pātaya','st'),('tha','e')]),
 ('3','sg'):([('पातय','st'),('ति','e')],[('pātaya','st'),('ti','e')]),
 ('3','du'):([('पातय','st'),('तः','e')],[('pātaya','st'),('taḥ','e')]),
 ('3','pl'):([('पातय','st'),('न्ति','e')],[('pātaya','st'),('nti','e')]),
}
PERS={'1':'第一人称<br><small>1st person</small>','2':'第二人称<br><small>2nd person</small>','3':'第三人称<br><small>3rd person</small>'}
NUMH='<tr><th></th><th>单数 <small>Singular</small></th><th>双数 <small>Dual</small></th><th>复数 <small>Plural</small></th></tr>'
def paradigm(p):
    r='<div class="wrap"><table class="pd">'+NUMH
    for pr in '123':
        r+=f'<tr><th class="rh">{PERS[pr]}</th>'
        for n in ['sg','du','pl']:
            d,i=p[(pr,n)]; r+=f'<td>{F(d,i)}</td>'
        r+='</tr>'
    return r+'</table></div>'

# ---------- nouns ----------
CASES=[('nom','主格','Nominative'),('acc','宾格','Accusative'),('ins','具格','Instrumental'),('dat','为格','Dative'),('abl','从格','Ablative'),('gen','属格','Genitive'),('loc','处格','Locative'),('voc','呼格','Vocative')]
deva={
 'nom':[('वः','','aḥ',''),('वौ','S','au','S'),('वाः','','āḥ','')],
 'acc':[('वम्','','am',''),('वौ','S','au','S'),('वान्','','ān','')],
 'ins':[('वेन','','ena',''),('वाभ्याम्','S','ābhyām','S'),('वैः','','aiḥ','')],
 'dat':[('वाय','','āya',''),('वाभ्याम्','S','ābhyām','S'),('वेभ्यः','S','ebhyaḥ','S')],
 'abl':[('वात्','','āt',''),('वाभ्याम्','S','ābhyām','S'),('वेभ्यः','S','ebhyaḥ','S')],
 'gen':[('वस्य','','asya',''),('वयोः','S','ayoḥ','S'),('वानाम्','','ānām','')],
 'loc':[('वे','','e',''),('वयोः','S','ayoḥ','S'),('वेषु','','eṣu','')],
 'voc':[('व','','a',''),('वौ','S','au','S'),('वाः','','āḥ','')],
}
vana={'nom':[('नम्','am'),('ने','e'),('नानि','āni')],'acc':[('नम्','am'),('ने','e'),('नानि','āni')],'voc':[('न','a'),('ने','e'),('नानि','āni')]}
def dform(ed,cd,ei,ci):
    cd=('e '+cd).strip(); ci=('e '+ci).strip()
    return F([('दे','st'),(ed,cd)],[('dev','st'),(ei,ci)])
def nform(ed,ei):
    return F([('व','st'),(ed,'e N')],[('van','st'),(ei,'e N')])
def decl():
    names={k:zh for k,zh,en in CASES}
    keys=[k for k,zh,en in CASES]
    grid={}
    for k in keys:
        for idx in range(3):
            ed,cd,ei,ci=deva[k][idx]
            cell=dform(ed,'',ei,'')
            if k in vana and vana[k][idx][1]!=ei:
                nd,ni=vana[k][idx]
                grid[k,idx]=('cdiff','<div class="cm">阳性 m. '+cell+'</div><div class="cn">中性 n. '+F([('व','st'),(nd,'e')],[('van','st'),(ni,'e')])+'</div>','')
            else:
                grid[k,idx]=('csame',cell,'阳性 = 中性')
    span={}; skip=set()
    for idx in range(3):
        r=0
        while r<len(keys):
            s=r
            while s+1<len(keys) and grid[keys[s+1],idx]==grid[keys[r],idx]: s+=1
            span[keys[r],idx]=s-r+1
            for t in range(r+1,s+1): skip.add((keys[t],idx))
            r=s+1
    out='<div class="wrap"><table class="pd">'+NUMH.replace('<th></th>','<th>格 <small>Case</small></th>')
    for ri,k in enumerate(keys):
        out+=f'<tr><th class="rh">{names[k]}<br><small>{[en for kk,zh,en in CASES if kk==k][0]}</small></th>'
        for idx in range(3):
            if (k,idx) in skip: continue
            cls,cell,lab=grid[k,idx]; n=span[k,idx]
            if n>1:
                grp=' = '.join(names[keys[t]] for t in range(ri,ri+n))
                lab=(lab+'；' if lab else '')+grp+' 同形'
            rs=f' rowspan="{n}"' if n>1 else ''
            extra=' merged' if n>1 else ''
            out+=f'<td class="{cls}{extra}"{rs}>{cell}'+(f'<span class="sep">{lab}</span>' if lab else '')+'</td>'
        out+='</tr>'
    return out+'</table></div>'


def _table(rowfn):
    r='<div class="wrap"><table class="pd">'+NUMH.replace('<th></th>','<th>格 <small>Case</small></th>')
    for k,zh,en in CASES:
        r+=f'<tr><th class="rh">{zh}<br><small>{en}</small></th>'
        for idx in range(3): r+=f'<td>{rowfn(k,idx)}</td>'
        r+='</tr>'
    return r+'</table></div>'
def decl_m():
    return _table(lambda k,idx: dform(*deva[k][idx]))
def decl_n():
    def cell(k,idx):
        if k in vana: return nform(*vana[k][idx])
        ed,cd,ei,ci=deva[k][idx]
        return F([('व','st'),('न'+ed[1:],('e '+cd).strip())],[('van','st'),(ei,('e '+ci).strip())])
    return _table(cell)

# ---------- retro list ----------
retro=[('ईश्वर','īśvara','m.',True,False),('क्षत्रिय','kṣatriya','m.',True,False),('ग्राम','grāma','m.',True,False),('नर','nara','m.',True,False),('नृप','nṛpa','m.',True,False),('पुत्र','putra','m.',True,False),('पुरुष','puruṣa','m.',True,False),('वृक्ष','vṛkṣa','m.',True,False),('व्याघ्र','vyāghra','m.',True,False),('क्षेत्र','kṣetra','n.',True,True),('गृह','gṛha','n.',True,True),('नगर','nagara','n.',True,True),('पुर','pura','n.',True,True),('मित्र','mitra','n.',True,True),('प्रिय','priya','adj.',True,True),('शूर','śūra','adj. / m.',True,True)]
def retro_rows():
    r=''
    for d,i,g,_,neu in retro:
        # devanagari: stem + े + ण ; stem+ा+णाम्; stem+ा+णि
        ins=F([(d+'े','st'),('ण','e R')],[(i[:-1]+'e','st'),('ṇ','e R'),('a','e')])
        gen=F([(d+'ा','st'),('णा','e R'),('म्','e')],[(i[:-1]+'ā','st'),('ṇ','e R'),('ām','e')])
        if neu:
            pl=F([(d+'ा','st'),('णि','e R')],[(i[:-1]+'ā','st'),('ṇ','e R'),('i','e')])
            if i in('śūra','priya'): pl+='<small class="mu">修饰中性名词时</small>'
        else: pl='—'
        r+=f'<tr><td>{W(d,i+"-")}<small class="mu">{g}</small></td><td>{ins}</td><td>{gen}</td><td>{pl}</td></tr>'
    return r
