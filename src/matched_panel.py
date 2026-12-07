"""Length-matched comparison panel.
For each Indus edition E (deduplicated texts, lengths l_1..l_n) and each reference corpus C:
  B pseudo-corpora, each with exactly n texts; text i is a random contiguous window of length l_i taken from a
  random text of C with length >= l_i ('window' matching) -- or a whole text of length exactly l_i when one exists
  ('exact' matching, falling back to window).  Measures computed on each pseudo-corpus -> reference distribution.
Every pseudo-corpus is deduplicated like the Indus corpora. Indus variability: 80% subsamples without replacement."""
import json,random,sys,math,collections,statistics as st
sys.path.insert(0,'src'); from measures import measures,lee_class
B=int(sys.argv[1]) if len(sys.argv)>1 else 300
MODE=sys.argv[2] if len(sys.argv)>2 else 'window'
EDS=['indus_KP1979','indus_IM77','indus_ICIT']
CATEGORY={'cuneiform_seals_sux':'writing','cuneiform_seals_akk':'writing','cuneiform_lines_sux':'writing','cuneiform_lines_akk':'writing',
 'linearB_lines':'writing','chinese_tang_clauses':'writing','proto_cuneiform_lines':'proto-writing (administrative)',
 'chess_openings':'nonlinguistic','music_bars_nottingham':'nonlinguistic'}
REFS=list(CATEGORY)
load=lambda n: json.load(open(f'data/texts/{n}.json'))['texts']
KEYS=['Cr','Ur','F2','Hcond','NdNu','SdTd','rep_ratio','rep_per_token']
def summ(vals):
    v=sorted(x for x in vals if not (isinstance(x,float) and math.isnan(x)))
    if not v: return None
    return dict(median=v[len(v)//2],lo=v[int(0.025*len(v))],hi=v[int(0.975*len(v))-1 if len(v)>1 else 0])
random.seed(20261207); out={}
for E in EDS:
    T=load(E); Ls=[len(t) for t in T]
    pt=measures(T)
    sub=[measures(random.sample(T,int(0.8*len(T)))) for _ in range(B)]   # 80% subsamples without replacement
    out[E]=dict(point=pt,lee_class=lee_class(pt),subsample80={k:summ([m[k] for m in sub]) for k in KEYS},refs={})
    print(f'\n== {E}: n={len(T)} Cr={pt["Cr"]:.2f} Ur={pt["Ur"]:.2f} rep_ratio={pt["rep_ratio"]:.3f} ({pt["rep_r"]}/{pt["rep_R"]}) -> {lee_class(pt)}')
    for C in REFS:
        RT=load(C); byL=collections.defaultdict(list)
        for t in RT: byL[len(t)].append(t)
        maxL=max(len(t) for t in RT); longer={l:[t for t in RT if len(t)>=l] for l in set(Ls)}
        sims=[]; n_exact=[0]; n_total=[0]
        for b in range(B):
            pc=[]; seen=set(); avail={l:random.sample(v,len(v)) for l,v in byL.items()} if MODE=='exact' else {}
            for l in Ls:
                got=None
                if MODE=='exact':
                    while avail.get(l):
                        c=avail[l].pop()
                        if ' '.join(c) not in seen: got=c; break
                    if got is not None: n_exact[0]+=1
                tries=0
                while got is None and tries<50 and longer[l]:
                    t=random.choice(longer[l]); s0=random.randrange(len(t)-l+1); c=t[s0:s0+l]; tries+=1
                    if ' '.join(c) not in seen: got=c
                if got is None: continue
                seen.add(' '.join(got)); pc.append(got)
            n_total[0]+=len(pc)
            sims.append(measures(pc))
        cls=collections.Counter(lee_class(m) for m in sims)
        S={k:summ([m[k] for m in sims]) for k in KEYS}
        frac_cr=sum(m['Cr']<4.89 for m in sims)/len(sims)
        frac_rep=sum((m['rep_ratio']>0.10) for m in sims if not math.isnan(m['rep_ratio']))/len(sims)
        # where does Indus fall within this reference's matched distribution (two-sided percentile)
        pct={k:(lambda vv: sum(x<=pt[k] for x in vv)/len(vv) if vv else None)([m[k] for m in sims if not math.isnan(m[k])]) for k in KEYS}
        out[E]['refs'][C]=dict(frac_texts_exact_length=n_exact[0]/max(1,n_total[0]),mean_texts=n_total[0]/B,category=CATEGORY[C],summary=S,lee_classes=dict(cls),frac_Cr_below_4_89=frac_cr,frac_rep_ratio_above_0_10=frac_rep,indus_percentile=pct)
        print(f'  {C:22s} [{CATEGORY[C][:5]}] Cr {S["Cr"]["median"]:.2f} [{S["Cr"]["lo"]:.2f},{S["Cr"]["hi"]:.2f}]  P(Cr<4.89)={frac_cr:.2f}  Ur {S["Ur"]["median"]:.2f}  rep_ratio {S["rep_ratio"]["median"] if S["rep_ratio"] else float("nan"):.3f}  P(rep>0.10)={frac_rep:.2f}  rep/token {S["rep_per_token"]["median"]:.4f}  cls={dict(cls)}',flush=True)
json.dump(out,open(f'results/matched_panel_{MODE}.json','w'),indent=1)
