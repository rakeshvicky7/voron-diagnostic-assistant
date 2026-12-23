"""Knowledge-gap review: the language model reads the whole knowledge pack and lists what a Voron 0.2 technician would
need for diagnosis that is MISSING from it (parts, failure modes, symptoms, connections, values).
The answers are suggestions to be checked against the documents; accepted ones go into data/knowledge_pack_additions.txt
(and later into the database). Needs Ollama (or PROVIDER=openai).
Run:  py -3.12 tools\\knowledge_gaps.py        -> eval/knowledge_gaps.md
"""
import sys, json, pathlib
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import orchestrator as O

PACK = (A / "data/knowledge_pack.txt").read_text(encoding="utf-8")
SYSTEM = PACK + """

You are a senior Voron 0.2 technician reviewing the diagnostic knowledge above. List the most important things that are
MISSING or WRONG for diagnosing real faults: missing failure modes of a part, missing symptoms of a failure mode, missing
parts or connections (for example endstops, wiring, sensors), missing correct values. Only list what is really absent above.
Return JSON {"gaps": [{"part": "...", "kind": "failure mode|symptom|part|connection|value|correction", "what": "...",
"why_it_matters": "...", "where_to_find_it": "assembly manual / printer.cfg / Klipper docs / ..."}]} with at most 25 items."""
SCHEMA = {"type": "object", "required": ["gaps"], "properties": {"gaps": {"type": "array", "maxItems": 25, "items": {"type": "object",
          "required": ["part", "kind", "what", "why_it_matters", "where_to_find_it"], "properties": {k: {"type": "string"} for k in
          ["part", "kind", "what", "why_it_matters", "where_to_find_it"]}}}}}

if __name__ == "__main__":
    r = O.ask(SYSTEM, "List the gaps now.", SCHEMA, 2500, 20480)
    gaps = r.get("gaps", [])
    L = ["# Knowledge gaps found by the language model", "", f"Model: {O.MODEL}. Suggestions only: check each against the documents before adding it.", "",
         "| # | Part | Kind | What is missing | Why it matters | Where to find it | Accept? |", "|---|---|---|---|---|---|---|"]
    for i, g in enumerate(gaps, 1):
        L.append(f"| {i} | {g.get('part','')} | {g.get('kind','')} | {g.get('what','')} | {g.get('why_it_matters','')} | {g.get('where_to_find_it','')} | |")
    (A / "eval/knowledge_gaps.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L)); print(f"\n{len(gaps)} gaps. Saved eval/knowledge_gaps.md")
