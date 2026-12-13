import csv,json,collections,os
import os
E=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")+"/"
gold={};acc={};cset={}
for r in csv.DictReader(open(E+'counterfactual/results_F1.csv')):
    gold[r['id']]=r['primary']; acc[r['id']]=set(r['ok'].split()); cset[r['id']]=r['set']
def steps(path):
    out={}
    for l in open(E+path):
        d=json.loads(l); rp=d.get('ranked_parts') or []
        out[d['id']]=rp
    return out
def res(path):
    return {r['id']:r['top3'].split() if r['top3'] else [] for r in csv.DictReader(open(E+path))} | {}
def res1(path):
    o={}
    for r in csv.DictReader(open(E+path)):
        t=r['top3'].split() if r['top3'] else []
        if r['top1'] and (not t or t[0]!=r['top1']): t=[r['top1']]+[x for x in t if x!=r['top1']]
        o[r['id']]=t
    return o
L={r['id']:r for r in csv.DictReader(open(E+'case_ledger.csv'))}
cfg={}
cfg['M5']={i:r['graph_top3'].split() for i,r in L.items()}
cfg['Q32B']={i:r['R_pack_top3'].split() for i,r in L.items()}
cfg['M7']=steps('R_held_qwen35/reasoner_steps_held_qwen35.jsonl')
cfg['M7+log']=steps('study_llm/D_logs/eval/reasoner_steps_held_s5_log.jsonl')
cfg['M7+hist']=steps('study_llm/E_history/eval/reasoner_steps_held_s6_mem3.jsonl')
cfg['Q27_1call']=res1('counterfactual/results_F1.csv')
cfg['Gem']=res1('gemini_lite/results_G1.csv')
cfg['Nem']=res1('nemotron_ultra/results_G1.csv')
cfg['Nem_det']=res1('nemotron_ultra/results_H1.csv')
cfg['Nem_obs']=res1('nemotron_ultra/results_H2.csv')
cfg['Gem_det']=res1('gemini_lite/results_H1.csv')
cfg['ref27']=steps('study_llm/C_repeats/eval/reasoner_steps_dev_s1_rep1.jsonl')
cfg['9B']=steps('study_llm/A_sizes/eval/reasoner_steps_dev_s2_9b.jsonl')
cfg['35B']=steps('study_llm/A_sizes/eval/reasoner_steps_dev_s2_35b.jsonl')
cfg['1call_dev']=steps('study_llm/B_prompt/eval/reasoner_steps_dev_s3_direct.jsonl')
cfg['evid']=steps('study_llm/B_prompt/eval/reasoner_steps_dev_s3_evidence.jsonl')
cfg['nopack']=steps('study_llm/B_prompt/eval/reasoner_steps_dev_s4_nopack.jsonl') if os.path.exists(E+'study_llm/B_prompt/eval/reasoner_steps_dev_s4_nopack.jsonl') else steps('study_llm/B_prompt/eval/reasoner_steps_dev_nopack_s4.jsonl')
def first(c,i):
    t=cfg[c].get(i); return t[0] if t else None
def ex(c,i): return first(c,i)==gold[i]
