"""Discrimination measures from the writing-vs-nonlinguistic literature.
Lee, Jonathan & Ziman 2010 (Proc R Soc A 466:2545): F1, F2 (Shannon di-gram entropy = H(bigram)-H(unigram), plug-in),
  Nu = #distinct unigrams, Nd = #distinct di-grams, Td = #di-gram tokens, Sd = #di-gram types occurring once,
  Cr = Nd/Nu + 7*Sd/Td  (cutoff 4.89: below = 'repetitive' incl. heraldic/code),  Ur = F2 / log2(Nd/Nu)
  (Ur cutoffs 1.09 letters/syllables, 1.37 syllables/words).  Di-grams counted within texts only.
Sproat 2014 repetition ratio (our operational reconstruction): over all texts, R = #tokens equal to an
  earlier token of the same text; r = #tokens equal to the immediately preceding token; ratio r/R
  (reported boundary 0.10; Indus value 0.575 per arXiv:2608.02999)."""
import math
from collections import Counter
def measures(texts):
    u=Counter(); d=Counter(); first=Counter()
    R=0; r=0
    for t in texts:
        u.update(t)
        for a,b in zip(t,t[1:]): d[(a,b)]+=1; first[a]+=1
        seen=set(); prev=None
        for x in t:
            if x in seen: R+=1
            if x==prev: r+=1
            seen.add(x); prev=x
    N=sum(u.values()); Td=sum(d.values())
    H1=-sum(v/N*math.log2(v/N) for v in u.values())
    H2=-sum(v/Td*math.log2(v/Td) for v in d.values()) if Td else 0.0
    F2=H2-H1
    Hf=-sum(v/Td*math.log2(v/Td) for v in first.values()) if Td else 0.0
    Hcond=H2-Hf   # proper H(next | previous) over within-text bigrams
    Nu=len(u); Nd=len(d); Sd=sum(1 for v in d.values() if v==1)
    ratio=Nd/Nu if Nu else float('nan')
    Cr=ratio+7*(Sd/Td) if Td else float('nan')
    Ur=F2/math.log2(ratio) if ratio>1 else float('nan')
    return dict(Hcond=Hcond,N=N,Nu=Nu,Nd=Nd,Td=Td,Sd=Sd,F1=H1,F2=F2,NdNu=ratio,SdTd=Sd/Td if Td else float('nan'),Cr=Cr,Ur=Ur,
                rep_R=R,rep_r=r,rep_ratio=(r/R if R else float('nan')),rep_per_token=R/N)
def lee_class(m):
    if math.isnan(m['Cr']): return 'undefined'
    if m['Cr']<4.89: return 'repetitive/nonlinguistic (Cr<4.89)'
    if math.isnan(m['Ur']): return 'undefined'
    return 'words' if m['Ur']>=1.37 else ('syllables' if m['Ur']>=1.09 else 'letters')
