import re
def toks(line):
    line=re.sub(r'^\S+\.\s*','',line)  # line number
    dam = bool(re.search(r'\[\.\.\.\]|\.\.\.|\bx\b|\[x',line))
    line=re.sub(r'[#?!*\[\]<>⸢⸣˹˺]','',line)
    signs=[]
    for w in line.split():
        if w in ('$',): continue
        w=w.replace('_','')                      # logogram markers
        comp=re.findall(r'\|[^|]+\|',w)          # compound signs |A.AN| kept as one sign
        for i,c in enumerate(comp): w=w.replace(c,f'-@{i}@-')
        w=re.sub(r'\{([^}]*)\}',r'-\1-',w)
        for s in re.split(r'[-.+:]',w):
            s=s.strip()
            m=re.fullmatch(r'@(\d+)@',s)
            if m: s=comp[int(m.group(1))]
            if s and s not in ('x','...'): signs.append(s.lower())
    return signs,dam
