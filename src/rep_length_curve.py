"""Sanity/length check for the repetition ratio and Cr: compute them on windows of length L taken from LONG
continuous linguistic texts (English words & letters from Gutenberg, Chinese whole poems, Linear B whole tablets,
Sumerian seal legends concatenated per tablet is not continuous -> use CDLI Ur III full tablets? skipped), for L = 2..100.
Number of windows chosen so total tokens ~ 9000 (Indus-size corpus)."""
import json,random,re,glob,sys,math
sys.path.insert(0,'src'); from measures import measures
random.seed(1)
# English: words and letters from local Gutenberg corpus of the cold-ciphers project (fetched there)
eng=open('data/raw/other/english_pg1232.txt',errors='ignore').read()
ew=re.findall(r"[a-z]+",eng.lower()); el=[c for c in re.sub('[^a-z]','',eng.lower())]
zh=[]
for f in sorted(glob.glob('data/raw/other/tang_*.json')):
    for p in json.load(open(f)):
        s=[c for c in ''.join(p['paragraphs']) if '一'<=c<='鿿']
        if len(s)>=100: zh.append(s)
lbt=[]
txt=open('data/raw/other/linearb.js').read()
for m in re.finditer(r'"transcription": "((?:[^"\\]|\\.)*)"',txt):
    t=json.loads('"'+m.group(1)+'"'); s=[ch for ch in t if ord(ch)>=0x10000]
    if len(s)>=40 and '[' not in t: lbt.append(s)
srcs={'english_words':[ew],'english_letters':[el],'chinese_poems':zh,'linearB_tablets':lbt}
res={}
for name,S in srcs.items():
    res[name]={}
    for L in (2,3,4,5,6,8,10,15,20,30,50,100):
        pool=[t for t in S if len(t)>=L]
        if not pool: continue
        n=max(20,9000//L); vals=[]
        for rep in range(20):
            pc=[]
            for _ in range(n):
                t=random.choice(pool); s=random.randrange(len(t)-L+1); pc.append(t[s:s+L])
            m=measures(pc); vals.append((m['rep_ratio'],m['Cr']))
        rr=sorted(v[0] for v in vals if not math.isnan(v[0])); cr=sorted(v[1] for v in vals)
        res[name][L]=dict(rep_ratio_median=rr[len(rr)//2] if rr else None,Cr_median=cr[len(cr)//2])
    print(name,' '.join(f"L{L}:{v['rep_ratio_median']:.3f}/{v['Cr_median']:.1f}" for L,v in res[name].items() if v['rep_ratio_median'] is not None))
json.dump(res,open('results/rep_length_curve.json','w'),indent=1)
