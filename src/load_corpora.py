"""Build comparable text corpora (list of texts, each a list of sign tokens) with uniform filters:
 - unit = one line/legend; texts containing damage/breaks are excluded; empty texts dropped;
 - exact duplicate texts removed (keep first) -> also written WITH duplicates for sensitivity.
Indus editions are read from the raw files fetched by fetch_data.sh (not redistributed)."""
import csv,json,re,collections,os
R='data/raw'; OUT='data/texts'
def save(name,texts,meta):
    dd=[];seen=set()
    for t in texts:
        k=' '.join(t)
        if k in seen: continue
        seen.add(k); dd.append(t)
    json.dump(dict(name=name,meta=meta,texts=dd,n_with_duplicates=len(texts)),open(f'{OUT}/{name}.json','w'))
    L=[len(t) for t in dd]
    print(f'{name:22s} texts {len(dd):6d} (dup-incl {len(texts):6d}) tokens {sum(L):7d} types {len(set(x for t in dd for x in t)):5d} meanlen {sum(L)/max(1,len(L)):.2f}')
# ---- Indus: Koskenniemi-Parpola 1979 (rank numbers; reading order R->L stored first-read first)
AUX={'395','396','397','398','399','400','401'}
kp=[]
for r in csv.DictReader(open(f'{R}/corpus_inscriptions.tsv'),delimiter='\t'):
    for seg in r['text'].split('/'):
        s=[x.rstrip('*') for x in seg.split()]
        if not s: continue
        if any(x in AUX for x in s): continue   # damaged / auxiliary / uninscribed
        kp.append(s)
save('indus_KP1979',kp,dict(source='Koskenniemi & Parpola 1979, digitized by K. Koskenniemi (github.com/koskenni/indus)',unit='line/side segment'))
# ---- Indus: ICIT (Wells/Fuls numbering), text like +740-055-806+ ; [ ] = broken edge; 000 = damage; / = line
ic=[]
for r in csv.DictReader(open(f'{R}/icit_inscriptions.csv')):
    t=r['text'].strip()
    if not t or '[' in t or ']' in t: continue
    for seg in t.split('/'):
        s=[x for x in re.split(r'[-+]',seg) if x.strip()]
        if not s or '000' in s: continue
        ic.append(s)
save('indus_ICIT',ic,dict(source='ICIT (Wells & Fuls) export, github.com/yajnadevam/lipi',unit='line'))
# ---- Indus: Mahadevan IM77 ; sign 0 = break
im=[]
for r in csv.DictReader(open(f'{R}/im77_corpus_lines.csv')):
    s=r['signs_clean'].split()
    if not s or '0' in s: continue
    im.append(s)
save('indus_IM77',im,dict(source='Mahadevan 1977 via indusscript.in export (github.com/paragorth/Indus- @d62ec82)',unit='line'))
# ---- Cuneiform seal legends (CDLI, CC0)
cd=json.load(open('data/cdli_seals.json'))
for lang,name in (('sux','cuneiform_seals_sux'),('akk','cuneiform_seals_akk')):
    save(name,[[x for x in o['signs'] if x] for o in cd if not o['damaged'] and o['lang']==lang],dict(source='CDLI ATF dump 2022.08 (CC0), @seal sections',unit='seal legend'))
# ---- Linear B (lines), Unicode signs incl. logograms and numerals; exclude damaged
lb=[]
txt=open(f'{R}/other/linearb.js').read()
for m in re.finditer(r'"transcription": "((?:[^"\\]|\\.)*)"',txt):
    t=json.loads('"'+m.group(1)+'"')
    for line in t.split('\n'):
        if '[' in line or ']' in line or not line.strip(): continue
        s=[ch for ch in line if not ch.isspace() and ord(ch)>=0x10000]
        if s: lb.append(s)
save('linearB_lines',lb,dict(source='LinearBInscriptions.js, github.com/mwenge/linearb.xyz',unit='tablet line'))
# ---- Chinese Tang verse clauses (characters)
zh=[]
for f in sorted(os.listdir(f'{R}/other')):
    if f.startswith('tang_'):
        for p in json.load(open(f'{R}/other/'+f)):
            for para in p['paragraphs']:
                for cl in re.split(r'[，。？！；、]',para):
                    cl=cl.strip()
                    if cl and not re.search(r'[□（）()\[\]]',cl): zh.append(list(cl))
save('chinese_tang_clauses',zh,dict(source='chinese-poetry (MIT), Quan Tangshi files 0-5000',unit='verse clause'))
# ---- Chess openings (nonlinguistic): SAN move tokens without move numbers
ch=[]
for f in sorted(os.listdir(f'{R}/other')):
    if f.startswith('chess_'):
        for r in csv.DictReader(open(f'{R}/other/'+f),delimiter='\t'):
            mv=[x for x in r['pgn'].split() if not re.match(r'^\d+\.$',x)]
            ch.append([('w:' if i%2==0 else 'b:')+x for i,x in enumerate(mv)])
save('chess_openings',ch,dict(source='lichess-org/chess-openings (CC0)',unit='opening line'))
# ---- Folk-tune melodies (nonlinguistic): Nottingham Music Database (jukedeck cleaned ABC, GPL; fetched not redistributed)
# text = one bar of melody; token = pitch with octave marks and accidental (durations and chords dropped)
mu=[]
for f in sorted(os.listdir(f'{R}/other/nottingham')):
    body=False
    for line in open(f'{R}/other/nottingham/'+f,errors='ignore'):
        line=line.strip()
        if line.startswith('X:'): body=False; continue
        if line.startswith('K:'): body=True; continue
        if not body or not line or re.match(r'^[A-Za-z]:',line): continue
        line=re.sub(r'"[^"]*"','',line)      # chord symbols
        for bar in re.split(r'\|+|:\||\|:|::',line):
            notes=re.findall(r"[\^_=]?[A-Ga-g][,']*",bar)
            if notes: mu.append(notes)
save('music_bars_nottingham',mu,dict(source='Nottingham Music Database via jukedeck/nottingham-dataset (GPL-3.0), fetched',unit='melody bar'))
# ---- Ordinary cuneiform tablet lines (CDLI, CC0) and Proto-Elamite lines (undeciphered; reported separately)
cl=json.load(open('data/cdli_lines.json'))
for lang,name in (('sux','cuneiform_lines_sux'),('akk','cuneiform_lines_akk'),('qpc','proto_cuneiform_lines')):
    if lang in cl: save(name,cl[lang],dict(source='CDLI ATF dump 2022.08 (CC0), tablet lines',unit='tablet line'))
