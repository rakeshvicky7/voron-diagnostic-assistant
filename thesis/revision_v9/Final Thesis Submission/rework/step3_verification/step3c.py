import sys; sys.path.insert(0,'/tmp')
import step2 as S, step3 as T
def verified(pm,ev,asked,get,pmfull):
    s=T.ask(pm,ev,asked)
    if s is None: return pm
    asked.append(s); a=get(s); b=get(s)
    if a==b: return S.update(S.update(pm,s,a),s,b)
    return pm   # conflicting readings: ignore this check
def run(nchecks,mislead):
    out=[]
    for c in S.CHK:
        truth=S.ALL[c]['primary']; text=S.detailed(c); cands=S.nem_top3(c)
        pm,ev,pmfull=S.prior_modes(text,cands,S.RANKW[:len(cands)]); asked=[]; n=[0]; ff=[mislead]
        def get(sid):
            n[0]+=1; a=T.answer(pmfull,truth,sid,ff[0]); ff[0]=False; return a
        for k in range(nchecks): pm=verified(pm,ev,asked,get,pmfull)
        out.append((c,T.leader(pm)==truth,n[0]))
    return out
for k in [1,2,3]:
    t=run(k,False); m=run(k,True)
    print(f"| {k} different check(s), each read twice; conflicting readings ignored | {sum(x[1] for x in t)}/43 | {sum(x[2] for x in t)/43:.2f} | {sum(x[1] for x in m)}/43 | {sum(x[2] for x in m)/43:.2f} |")
