import json,itertools
from collections import Counter,defaultdict
from math import comb
D=json.load(open('/tmp/all_cfg.json'))
held=[c for c,d in D.items() if d['set'].startswith('test_') and d['set']!='test_A']; dev=[c for c in D if c not in held]
LLM=['M7','Q27','Gem','Nem']; ALL=['M5']+LLM
def mcnemar(b,c):
    n=b+c
    if n==0: return 1.0
    k=min(b,c); p=sum(comb(n,i) for i in range(0,k+1))/2**n*2; return min(1,p)
def borda(c,keys,w=None,depth=3):
    s=defaultdict(float)
    for k in keys:
        for r,p in enumerate(D[c][k][:depth]): s[p]+= (w or {}).get(k,1)*(depth-r)
    return sorted(s,key=lambda p:(-s[p], [D[c][k][:1]==[p] for k in ['Gem']] and -int(D[c]['Gem'][:1]==[p])))
def vote(c,keys,tie='Gem'):
    firsts=[D[c][k][0] for k in keys if D[c][k]]
    cnt=Counter(firsts); top=max(cnt.values()); cand=[p for p in cnt if cnt[p]==top]
    if len(cand)==1: return [cand[0]]
    for t in [tie]+keys:
        if D[c][t] and D[c][t][0] in cand: return [D[c][t][0]]
    return [cand[0]]
def named_rule(c,llm='Gem'):
    nm=set(D[c]['named']); m5=D[c]['M5'][0][0] if isinstance(D[c]['M5'][0],list) else D[c]['M5'][0]
    if nm and m5 in nm: return [m5]
    return D[c][llm][:1]
def fusion(c,llm='Gem',alpha=0.5):
    p=dict((x[0],x[1]) for x in json.load(open('/tmp/m5_all.json'))[c]['m5'])
    s=defaultdict(float)
    for x,v in p.items(): s[x]+=alpha*v
    for r,x in enumerate(D[c][llm][:3]): s[x]+=(1-alpha)*[1,0.5,0.25][r]
    return sorted(s,key=lambda x:-s[x])
RULES={
 'Gemini alone':lambda c:D[c]['Gem'][:1],
 'Nemotron alone':lambda c:D[c]['Nem'][:1],
 'Vote 5 configs (tie: Gemini)':lambda c:vote(c,ALL),
 'Vote 4 LLMs (tie: Gemini)':lambda c:vote(c,LLM),
 'Borda top-3, 5 configs':lambda c:borda(c,ALL),
 'Borda top-3, 4 LLMs':lambda c:borda(c,LLM),
 'Named-part rule: M5 if it ranks a named part first, else Gemini':named_rule,
 'Named-part rule with Nemotron':lambda c:named_rule(c,'Nem'),
 'Fusion M5 prob + Gemini rank (a=0.5)':lambda c:fusion(c,'Gem',0.5),
 'Fusion M5 prob + Gemini rank (a=0.3)':lambda c:fusion(c,'Gem',0.3),
 'Fusion M5 prob + Nemotron rank (a=0.5)':lambda c:fusion(c,'Nem',0.5),
 'Fusion M5 prob + Nemotron rank (a=0.3)':lambda c:fusion(c,'Nem',0.3),
}
D2=json.load(open('/tmp/m5_all.json'))
for c in D: D[c]['M5']=[p for p,_ in D2[c]['m5']]
def ev(rule,S):
    e=sum(1 for c in S if rule(c)[:1]==[D[c]['primary']]); return e
if __name__=='__main__':
    base=RULES['Gemini alone']
    print(f"{'rule':66s} dev/43  held/101  vs Gemini held (b/c, p)")
    for n,r in RULES.items():
        b=sum(1 for c in held if r(c)[:1]==[D[c]['primary']] and base(c)[:1]!=[D[c]['primary']])
        cc=sum(1 for c in held if r(c)[:1]!=[D[c]['primary']] and base(c)[:1]==[D[c]['primary']])
        print(f"{n:66s} {ev(r,dev):5d}   {ev(r,held):5d}    {b}/{cc} p={mcnemar(b,cc):.3f}")
