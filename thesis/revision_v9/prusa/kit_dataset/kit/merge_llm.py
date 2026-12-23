"""Put the LLM's final top 3 (baseline) into cases.json.  Usage: python merge_llm.py cases.json llm_out/llm_top3.json"""
import sys, json
c = json.load(open(sys.argv[1], encoding="utf-8")); t = json.load(open(sys.argv[2], encoding="utf-8"))
for k, v in t.items():
    if k in c: c[k]["llm_top3"] = v
json.dump(c, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"merged {len(t)} cases into {sys.argv[1]}")
