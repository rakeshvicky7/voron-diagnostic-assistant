import json, sys, pathlib
p = pathlib.Path(__file__).parent / "draft.json"
d = json.loads(p.read_text()) if p.exists() else {"cases": [], "screened": []}
kind = sys.argv[1]; rec = json.loads(sys.stdin.read())
d[kind].append(rec); p.write_text(json.dumps(d, indent=1, ensure_ascii=False)); print(kind, len(d[kind]))
