"""Write the sha256 of the files that define the experiment into the protocol, right before the held-out run.
Usage (from kit/):  python lock_protocol.py --fmea fmea_prusa --prusa ../prusa
It fills the 'Locked files' table of ../prusa/protocol.md and prints the hashes. Run 'held' only after this.
"""
import argparse, hashlib, os, datetime
ap = argparse.ArgumentParser(); ap.add_argument("--fmea", default="fmea_prusa"); ap.add_argument("--prusa", default="../prusa"); A = ap.parse_args()
H = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
files = {"cases.json": os.path.join(A.prusa, "cases.json"),
         "shortlists.json": os.path.join(A.prusa, "llm_out", "shortlists.json"),
         f"{A.fmea}/kb_modes.py": os.path.join(A.fmea, "kb_modes.py"),
         f"{A.fmea}/kb_symptoms.py": os.path.join(A.fmea, "kb_symptoms.py"),
         f"{A.fmea}/engine.py": os.path.join(A.fmea, "engine.py"),
         "checkloop.py": "checkloop.py",
         "results/design.json": os.path.join(A.prusa, "results", "design.json"),
         "pack.txt": os.path.join(A.prusa, "pack.txt")}
rows = []
for name, f in files.items():
    if not os.path.exists(f): raise SystemExit(f"missing {f}: run the LLM step and 'checkloop.py dev' first")
    rows.append(f"| {name} | {H(f)} |"); print(rows[-1])
p = os.path.join(A.prusa, "protocol.md"); t = open(p, encoding="utf-8").read()
head, _, _ = t.partition("## Locked files (sha256)")
t = head + "## Locked files (sha256)\n| File | sha256 |\n|---|---|\n" + "\n".join(rows) + f"\n\nLocked on {datetime.date.today()} (before the held-out run).\n"
open(p, "w", encoding="utf-8").write(t); print("protocol locked:", p)
