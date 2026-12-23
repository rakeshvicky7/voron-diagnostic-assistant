"""Where the symptom graph comes from: the unified knowledge database (data/voron_knowledge.db), built by
tools/build_unified_db.py from all project knowledge. If the database is missing, or F_KB=py is set, the original Python
files (kb_modes.py, kb_symptoms.py, kb_fixes.py) are used. Both give exactly the same structures:
    M    list of failure modes  {id, part, name, prior, s: {symptom: P}, check, src}
    S    {symptom id: (question, check type, [wordings])}
    FIX  {failure mode id: [repair steps]}
plus the extra database tables for the assistant: parts, links, params, pins, card failure modes.
"""
import os, sqlite3, pathlib
DB = pathlib.Path(__file__).resolve().parents[2] / "data" / "prusa_knowledge.db"
SOURCE = "python files"


def _from_db():
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    M = []
    for mid, part, name, prior, chk, src in con.execute("SELECT id, part, name, prior, check_text, source FROM failure_modes ORDER BY ord"):
        s = {sid: p for sid, p in con.execute("SELECT symptom, p FROM mode_symptoms WHERE mode=? ORDER BY ord", (mid,))}
        M.append({"id": mid, "part": part, "name": name, "prior": prior, "s": s, "check": chk, "src": src})
    S = {}
    for sid, question, how in con.execute("SELECT id, question, check_type FROM symptoms ORDER BY ord"):
        S[sid] = (question, how, [w for (w,) in con.execute("SELECT text FROM wordings WHERE symptom=? ORDER BY ord", (sid,))])
    FIX = {}
    for mid, t in con.execute("SELECT mode, text FROM fixes ORDER BY mode, step"): FIX.setdefault(mid, []).append(t)
    con.close()
    return M, S, FIX


def _from_py():
    try:
        from .kb_modes import M; from .kb_symptoms import S; from .kb_fixes import FIX
    except ImportError:
        from kb_modes import M; from kb_symptoms import S; from kb_fixes import FIX
    return M, S, FIX


if DB.exists() and os.environ.get("F_KB", "db") != "py":
    try: M, S, FIX = _from_db(); SOURCE = "unified database"
    except Exception as e: print("knowledge database not readable, using the Python files:", e); M, S, FIX = _from_py()
else:
    M, S, FIX = _from_py()


def query(sql, args=()):
    """Read-only query on the unified database (for the assistant: part facts, links, values)."""
    if not DB.exists(): return []
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    try: return con.execute(sql, args).fetchall()
    finally: con.close()


def part_facts(pid, max_links=8):
    """Short facts about one part from the database: name, function, links, settings."""
    r = query("SELECT name, function, subsystem FROM parts WHERE id=?", (pid,))
    if not r: return None
    name, func, sub = r[0]
    links = query("SELECT DISTINCT a, relation, b FROM links WHERE (a=? OR b=?) AND a NOT LIKE 'other:%' AND b NOT LIKE 'other:%' AND a!='frame' AND b!='frame'", (pid, pid))
    params = query("SELECT key, value FROM params WHERE part=?", (pid,))
    modes = query("SELECT name FROM failure_modes WHERE part=?", (pid,))
    return {"id": pid, "name": name, "subsystem": sub, "function": func,
            "links": [f"{a} {r} {b}" for a, r, b in links[:max_links]],
            "settings": [f"{k} = {v}" for k, v in params[:6]], "known_failures": [m for (m,) in modes]}
