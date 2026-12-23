import sys; sys.path.insert(0,'/tmp')
import step2 as S, step3 as T
def run(rule,mislead):
    out=[]
    for c in S.CHK:
        truth=S.ALL[c]['primary']; text=S.detailed(c); cands=S.nem_top3(c)
        pm,ev,pmfull=S.prior_modes(text,cands,S.RANKW[:len(cands)]); asked=[]; n=[0]; ff=[mislead]
        def get(sid):
            n[0]+=1; a=T.answer(pmfull,truth,sid,ff[0]); ff[0]=False; return a
        s1=T.ask(pm,ev,asked); asked.append(s1); a1=get(s1)
        py=sum(v*S.E.p_sym(m,s1) for m,v in pm.items()); p_ans=py if a1 else 1-py
        if rule=='R4' or (rule=='R5' and p_ans<0.4):
            a1b=get(s1)
            if a1b==a1: final=S.update(S.update(pm,s1,a1),s1,a1b)
            else:
                s2=T.ask(pm,ev,asked); asked.append(s2); final=S.update(pm,s2,get(s2))
        else: final=S.update(pm,s1,a1)
        out.append((c,T.leader(final)==truth,n[0]))
    return out
for r,nm in [('R4','Always repeat the reading; if the two readings disagree, drop both and ask another check'),('R5','Repeat only if the answer was unexpected (p<0.4)')]:
    t=run(r,False); m=run(r,True)
    print(f"| {nm} | {sum(x[1] for x in t)}/43 | {sum(x[2] for x in t)/43:.2f} | {sum(x[1] for x in m)}/43 | {sum(x[2] for x in m)/43:.2f} |")
