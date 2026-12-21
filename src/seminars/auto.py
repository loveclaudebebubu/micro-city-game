import re,unicodedata
def demath(ch):
    n=unicodedata.name(ch,'')
    m=re.match(r'MATHEMATICAL (?:BOLD )?(?:ITALIC |SANS-SERIF )*(CAPITAL|SMALL) (\w+)$',n)
    if m:
        L=m.group(2)
        greek={'PI':'π','DELTA':'Δ','ALPHA':'α','BETA':'β','GAMMA':'γ','LAMDA':'λ','PHI':'φ','SIGMA':'σ','EPSILON':'ε','MU':'μ','RHO':'ρ','THETA':'θ','TAU':'τ','OMEGA':'ω'}
        if len(L)==1: return L.upper() if m.group(1)=='CAPITAL' else L.lower()
        g=greek.get(L,'?'); return g if m.group(1)=='SMALL' else g.upper() if g!='?' else '?'
    if 'MATHEMATICAL' in n: return '?'
    return ch
MI=re.compile('[\U0001D400-\U0001D7FF]+')
def auto(s):
    s=re.sub(r'([\U0001D400-\U0001D7FF]) ([\U0001D451\U0001D460])(?![\U0001D400-\U0001D7FF])',lambda m:m.group(1)+'^'+m.group(2),s)  # Q d -> Q^d
    def rep(m):
        t=''.join(demath(c) for c in m.group(0))
        return '<i>'+t+'</i>'
    s=MI.sub(rep,s)
    s=re.sub(r'</i>\^<i>(\w)</i>',r'<sup>\1</sup></i>',s)
    s=re.sub(r'(<i>[^<]*</i>)(\d)(?!\d*[.,]\d)',r'\1<sub>\2</sub>',s)
    s=s.replace('<sup>','<sup>').replace('</sub></i>','</sub>')
    return s
