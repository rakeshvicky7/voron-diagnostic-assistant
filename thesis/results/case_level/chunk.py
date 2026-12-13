import json,re,math,pathlib,collections,sys
sys.path.insert(0,'/tmp/ca')
from kw import KW
from load import gold,acc
R=pathlib.Path("/sessions/keen-pensive-goldberg/mnt/rag dataset/corpus")
import logging; logging.getLogger("pypdf").setLevel(logging.ERROR)
from pypdf import PdfReader
TOK=re.compile(r"[a-z0-9_]+")
def toks(t): return TOK.findall(t.lower())
class BM25:
    def __init__(s,docs,k1=1.5,b=0.75):
        s.t=[toks(d) for d in docs]; s.k1,s.b=k1,b; s.avg=sum(map(len,s.t))/len(s.t)
        df=collections.Counter(w for t in s.t for w in set(t)); N=len(docs)
        s.idf={w:math.log(1+(N-n+0.5)/(n+0.5)) for w,n in df.items()}; s.tf=[collections.Counter(t) for t in s.t]
    def top(s,q,k):
        qs=set(toks(q)); sc=[]
        for j,(tf,t) in enumerate(zip(s.tf,s.t)):
            v=0
            for w in qs:
                if w in tf: f=tf[w]; v+=s.idf[w]*f*(s.k1+1)/(f+s.k1*(1-s.b+s.b*len(t)/s.avg))
            sc.append(v)
        return sorted(range(len(sc)),key=lambda j:-sc[j])[:k]
pages=[re.sub(r"\s+"," ",p.extract_text() or "").replace("WWW.VORONDESIGN.COM","") for p in PdfReader(str(R/"02_assembly_manual/VORON_V0.2r1_Assembly_Manual.pdf")).pages]
def split_md(text):
    parts,title,buf=[],"",[]
    for line in text.splitlines():
        if re.match(r"^#{1,4} ",line):
            if buf: parts.append((title," ".join(buf)))
            title,buf=line.lstrip("# ").strip(),[]
        elif line.strip() and not line.startswith(("---","layout:","title:","parent:","nav_order")): buf.append(line.strip())
    if buf: parts.append((title," ".join(buf)))
    return parts
sections=[("",p) for p in pages]
for f in sorted((R/"01_machine_docs").rglob("*.md")): sections+=split_md(f.read_text(encoding="utf-8",errors="ignore"))
def build(maxw,ov,respect=True):
    out=[]
    if not respect:
        words=" ".join(t+" "+b for t,b in sections).split(); secs=[("",words)]
    else: secs=[(t,b.split()) for t,b in sections]
    for t,w in secs:
        if len(w)<=maxw: wins=[w]
        else:
            wins=[];step=maxw-ov
            for i in range(0,len(w),step):
                wins.append(w[i:i+maxw])
                if i+maxw>=len(w): break
        for x in wins:
            if len(x)>=8: out.append((t+": " if t else "")+" ".join(x))
    return out
text=json.load(open('/tmp/ca/text.json'))['text']
S1=[i for i in gold if i[0] in 'CR' and i[1:].isdigit() and int(i[1:])<=30]
def hit(passages,parts):
    t=" ".join(passages).lower()
    return any(k in t for p in parts for k in KW[p])
print('Study1 cases',len(S1))
for maxw,ov,resp in [(60,10,True),(120,20,True),(220,40,True),(400,70,True),(800,140,True),(220,40,False)]:
    ch=build(maxw,ov,resp); bm=BM25(ch)
    for k in (5,):
        budget=6000
        hg=ha=0;chars=0
        for i in S1:
            idx=bm.top(text[i],k); ps=[ch[j] for j in idx]
            # apply 6000-char budget
            s="";keep=[]
            for p in ps:
                if len(s)+len(p)>budget: break
                s+=p;keep.append(p)
            chars+=len(s)
            hg+=hit(keep,[gold[i]]); ha+=hit(keep,list(acc[i]))
        print(f"chunk {maxw}/{ov} {'sections' if resp else 'no-sections'}: {len(ch)} passages | top5 within 6000 chars mentions confirmed part {hg}/{len(S1)} | any accepted part {ha}/{len(S1)} | avg chars {chars//len(S1)}")

print('--- precision and link to M2 outcome ---')
import ast
E="/sessions/keen-pensive-goldberg/mnt/rag dataset/agent/eval/"
rows=[json.loads(l) for l in open(E+'results_raw.jsonl')]
def preds(arm):
    o={}
    for r in rows:
        if r['arm']==arm:
            p=r['pred']; p=ast.literal_eval(p) if isinstance(p,str) and p.startswith('[') else (p if isinstance(p,list) else [])
            o[r['case']]=p
    return o
M2=preds('B'); M1=preds('A'); M3=preds('C')
print('M1/M2/M3 exact top3 (check vs thesis 20/23/33):',sum(gold[i] in M1[i][:3] for i in S1),sum(gold[i] in M2[i][:3] for i in S1),sum(gold[i] in M3[i][:3] for i in S1))
for maxw,ov in [(120,20),(220,40),(400,70)]:
    ch=build(maxw,ov); bm=BM25(ch); r1=0;prec=0;hitset=[]
    for i in S1:
        idx=bm.top(text[i],5); ps=[ch[j] for j in idx]
        r1+=hit(ps[:1],[gold[i]]); prec+=sum(hit([p],[gold[i]]) for p in ps)/5
        if hit(ps,[gold[i]]): hitset.append(i)
    print(f"{maxw}: rank-1 passage mentions part {r1}/58 | mean share of top5 mentioning part {prec/58:.2f}")
    if maxw==220:
        h=hitset; n=[i for i in S1 if i not in h]
        print('  M2 exact top3 when retrieved text mentions confirmed part:',sum(gold[i] in M2[i][:3] for i in h),'/',len(h),'| when not:',sum(gold[i] in M2[i][:3] for i in n),'/',len(n))
        print('  M1 (no docs) on same split:',sum(gold[i] in M1[i][:3] for i in h),'/',len(h),'|',sum(gold[i] in M1[i][:3] for i in n),'/',len(n))
