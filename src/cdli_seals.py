"""Extract cuneiform seal legends (@seal sections) from the CDLI ATF dump as sign sequences.
Sign tokenisation: ATF words split on '-', '.', '+', ':' ; determinatives {x} kept as separate signs;
damage/edit marks (#,?,!,*,[],<>,halfbrackets) stripped; lines with breaks ([...], x, ...) flagged.
Output: JSON list of {id, lang, seal_index, signs(list), damaged(bool)}"""
import re,json,sys
src=sys.argv[1]; out=[]
cur=None; lang=''; inseal=False; seal=None
def flush():
    global seal
    if seal and seal['signs']: out.append(seal)
    seal=None
import sys as _s; _s.path.insert(0,'src')
from cdli_seals_tok import toks
for raw in open(src,errors='ignore'):
    l=raw.rstrip('\n')
    if l.startswith('&P'):
        flush(); cur=l.split()[0][1:]; lang=''; inseal=False; continue
    if l.startswith('#atf: lang'): lang=l.split()[-1]; continue
    if l.startswith('@'):
        if l.startswith('@seal'):
            flush(); inseal=True; seal=dict(id=cur,lang=lang,seal=l.strip(),signs=[],damaged=False,lines=0)
        elif l.startswith(('@object','@tablet','@envelope','@bulla','@obverse','@reverse','@edge','@left','@right','@top','@bottom','@surface','@fragment')):
            flush(); inseal=False
        continue
    if inseal and seal is not None and re.match(r"^\d+'?\.",l):
        s,d=toks(l); seal['signs']+=s; seal['damaged']|=d; seal['lines']+=1
    elif inseal and l.startswith('$'): 
        if 'broken' in l or 'illegible' in l: seal['damaged']=True
flush()
json.dump(out,open(sys.argv[2],'w'))
import collections,statistics as st
und=[o for o in out if not o['damaged']]
print('seal legends',len(out),'undamaged',len(und))
print('langs',collections.Counter(o['lang'] for o in und).most_common(8))
L=[len(o['signs']) for o in und]; print('len mean',st.mean(L),'median',st.median(L))
u=set(' '.join(o['signs']) for o in und); print('distinct legends',len(u))
print(und[0]); print(und[100]['signs'])
