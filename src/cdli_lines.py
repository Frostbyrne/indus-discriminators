"""Extract ordinary (non-seal) tablet lines from the CDLI ATF dump as sign sequences, by #atf lang.
Same tokenisation as cdli_seals.py. Damaged lines dropped. Output data/cdli_lines.json {lang:[signs...]} (capped)."""
import re,json,sys,random,collections
sys.path.insert(0,'src')
from cdli_seals_tok import toks
random.seed(5); out=collections.defaultdict(list); lang=''; inseal=False
for raw in open(sys.argv[1],errors='ignore'):
    l=raw.rstrip('\n')
    if l.startswith('&P'): lang=''; inseal=False; continue
    if l.startswith('#atf: lang'): lang=l.split()[-1]; continue
    if l.startswith('@'): inseal=l.startswith('@seal'); continue
    if inseal or not re.match(r"^\d+'?\.",l): continue
    s,d=toks(l)
    if not d and s: out[lang].append(s)   # numerals kept as signs
res={k:(v if len(v)<=40000 else random.sample(v,40000)) for k,v in out.items() if k in ('sux','akk','qpc')}
json.dump(res,open(sys.argv[2],'w')); print({k:len(v) for k,v in out.items() if len(v)>1000})
