"""Real klippy.log test (protocol: eval/real_logs/protocol.md).

python tools/real_log_test.py          -> runs the locked cases, writes eval/real_logs/results.md and results.csv
Symptom graph only (thesis default), no language model.
"""
import os, sys, re, json, csv, hashlib, pathlib, math
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E
from twin.sim_log import read_log

D = A / "eval" / "real_logs"
KL = [re.compile(rx) for rx, _ in E.KLIPPER]


def real_to_reader(text, curves=False):
    """Format change only: real klippy.log -> the line format read_log() reads. No rule changes."""
    out, in_cfg = [], False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("===== Config file") : in_cfg = True; continue
        if in_cfg:
            if s.startswith("====="): in_cfg = False
            continue
        low = s.lower()
        m = re.match(r"(transition to shutdown state:|mcu '[^']*' shutdown:)\s*(.*)", low)
        if m:
            if "command request" not in m.group(2): out.append("!! " + m.group(2))
            continue
        if s.startswith("!! "): out.append(s); continue
        if s.startswith("Stats "):
            t = re.search(r"extruder: target=\S+ temp=(\S+)", s)
            if curves and t: out.append("Stats: extruder: temp=" + t.group(1))
            continue
        if s.startswith(("Received ", "Sent ", "webhooks:", "Args:", "Git ", "Untracked", "Modified", "Branch", "Remote", "Tracked URL")): continue
        if any(rx.search(low) for rx in KL): out.append("!! " + s)
    return "\n".join(dict.fromkeys(out))          # same message repeated -> once


def run(text, extra=None):
    ses = E.Session(text)
    for s, c in (extra or {}).items():
        if s not in ses.ev: ses.ev[s] = c
    return list(ses.state()[1])[:3]


def rank(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)


def mcnemar(b, c):
    n = b + c
    if n == 0: return 1.0
    k = min(b, c); p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def newcombe(a, b, c, d):
    """Paired difference (with - without) of proportions, Newcombe method 10. a=both right, b=only with, c=only without, d=neither."""
    n = a + b + c + d; z = 1.959964
    def wilson(x, n):
        p = x / n; den = 1 + z * z / n; ctr = (p + z * z / (2 * n)) / den; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
        return ctr - h, ctr + h
    p1, p2 = (a + b) / n, (a + c) / n; l1, u1 = wilson(a + b, n); l2, u2 = wilson(a + c, n)
    A_ = (a + b) * (c + d) * (a + c) * (b + d)
    phi = 0 if A_ == 0 else (a * d - b * c) / math.sqrt(A_)
    dd = p1 - p2
    lo = dd - math.sqrt(max(0, (p1 - l1) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2) + (u2 - p2) ** 2))
    hi = dd + math.sqrt(max(0, (u1 - p1) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2) + (p2 - l2) ** 2))
    return dd, lo, hi


if __name__ == "__main__":
    raw = (D / "cases.json").read_bytes()
    lock = (D / "cases.lock").read_text().split()[0]
    assert hashlib.sha256(raw).hexdigest() == lock, "cases.json changed after locking"
    cases = json.loads(raw)
    rows = []
    for c in cases:
        log = (D / "logs" / c["log_file"]).read_text(encoding="utf-8", errors="replace")
        ok = set(c["accepted"]); prim = {c["primary"]}
        text_ev = E.link(c["first_message"])
        r = {"id": c["id"], "primary": c["primary"]}
        r["without"] = run(c["first_message"])
        for tag, curves in (("with", False), ("with_curves", True)):
            ev = read_log(real_to_reader(log, curves))
            r[tag] = run(c["first_message"], ev)
            if tag == "with":
                r["log_symptoms"] = " ".join(f"{s}:{v:+.2f}" for s, v in ev.items())
                r["new_pos"] = " ".join(s for s, v in ev.items() if v > 0 and s not in text_ev)
        for tag in ("without", "with", "with_curves"):
            r[tag + "_len"] = rank(r[tag], ok); r[tag + "_str"] = rank(r[tag], prim)
        rows.append(r)

    n = len(rows); L = ["# Real klippy.log test: results", "", f"Cases: {n} (locked, sha256 {lock[:12]}). Symptom graph only. Protocol: protocol.md.", ""]
    L += ["| Condition | First (lenient) | Top 3 (lenient) | First (strict) |", "|---|---|---|---|"]
    for tag, name in (("without", "First message alone"), ("with", "+ real log (messages, primary)"), ("with_curves", "+ real log (with temperature curves, secondary)")):
        f = sum(r[tag + "_len"] == 1 for r in rows); t = sum((r[tag + "_len"] or 9) <= 3 for r in rows); s = sum(r[tag + "_str"] == 1 for r in rows)
        L.append(f"| {name} | {f}/{n} | {t}/{n} | {s}/{n} |")
    L.append("")
    for tag, name in (("with", "primary"), ("with_curves", "secondary")):
        for sc in ("len", "str"):
            a = sum(r["with_" if False else tag + "_" + sc] == 1 and r["without_" + sc] == 1 for r in rows)
            b = sum(r[tag + "_" + sc] == 1 and r["without_" + sc] != 1 for r in rows)
            c_ = sum(r[tag + "_" + sc] != 1 and r["without_" + sc] == 1 for r in rows)
            d = n - a - b - c_
            dd, lo, hi = newcombe(a, b, c_, d)
            L.append(f"- {name}, {'lenient' if sc == 'len' else 'strict'} first place: log fixes {b}, log breaks {c_}; "
                     f"exact McNemar p = {mcnemar(b, c_):.3f}; difference {dd*100:+.1f} pts (95 % CI {lo*100:+.1f} to {hi*100:+.1f}).")
    gave = sum(1 for r in rows if any(float(x.split(":")[1]) > 0 for x in r["log_symptoms"].split()))
    new = sum(1 for r in rows if r["new_pos"])
    L += ["", f"Logs that gave at least one positive symptom: {gave}/{n}. Logs that added a positive symptom the first message did not already give: {new}/{n}.", ""]
    L += ["| Case | Primary | Without (rank) | With log (rank) | New symptoms from log |", "|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['id']} | {r['primary']} | {' '.join(r['without'])} ({r['without_len']}) | {' '.join(r['with'])} ({r['with_len']}) | {r['new_pos'] or '-'} |")
    (D / "results.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    with open(D / "results.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader()
        for r in rows: w.writerow({k: (" ".join(v) if isinstance(v, list) else v) for k, v in r.items()})
    print("\n".join(L))
