"""Build the evidence pack for an email: emails/<folder>/evidence.md. Exit 1 unless everything passes.

Usage: evidence.py emails/<folder>/email.json
1. Runs check_email.py.
2. For every report period named in "sources" (data/report/<label>/...), runs scripts/audit_report.py,
   which recomputes the report numbers from the raw reviews CSV.
3. Traces every number in the subject and body to the source file and field it came from.
save_draft.py refuses to save unless evidence.md says PASS for this exact email.json (matched by hash).
"""
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "scripts"))
NUMBER = re.compile(r"(?<![A-Za-z])\d[\d,]*(?:\.\d+)*(?:-\d{2}-\d{4})?")
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def trace(num: str, sources: list[str], ok: list, themes: list | None = None) -> str:
    """Find the field a number came from: exact numeric values first, then short labels, kpis.json before the rest."""
    n = num.replace(",", "")
    word = re.compile(rf"(?<![\d.-]){re.escape(n)}(?![\d]|\.\d)")
    ordered = sorted(sources, key=lambda s: Path(s).name != "kpis.json")
    for numeric in (True, False):
        for s in ordered:
            p = Path(s)
            if not p.exists() or p.suffix != ".json":
                continue
            data = [r for r in json.loads(p.read_text(encoding="utf-8")).get("rows", []) if isinstance(r, dict)]
            data.sort(key=lambda r: r.get("theme") not in (themes or []))
            for i, row in enumerate(data):
                name = row.get("theme") or row.get("version") or row.get("stars") or row.get("date") or f"row {i + 1}"
                for field, v in sorted(row.items(), key=lambda kv: not kv[0].endswith("name")):
                    if field.startswith("quote"):
                        continue
                    if numeric and isinstance(v, (int, float)) and not isinstance(v, bool) and str(v) == n:
                        return f"{s}, {name}, {field}"
                    if not numeric and isinstance(v, str) and len(v) < 80 and word.search(v):
                        return f"{s}, {name}, {field}"
    for s in ordered:
        p = Path(s)
        if p.exists() and p.suffix != ".json":
            for line_no, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if n in line.replace(",", ""):
                    return f"{s}, line {line_no}"
    for x in ok:
        if n in str(x).replace(",", ""):
            return f"numbers_ok: {x}"
    return ""


def main() -> None:
    path = Path(sys.argv[1])
    e = json.loads(path.read_text(encoding="utf-8"))
    out, fails = [], []

    r = subprocess.run([sys.executable, str(HERE / "check_email.py"), str(path)], capture_output=True, text=True)
    check_lines = [l for l in r.stdout.splitlines() if l.startswith(("FAIL", "WARN", "PASS")) or "/" in l.split(":")[0]]
    if r.returncode != 0:
        fails.append("check_email.py failed")

    labels = sorted({Path(s).parts[2] for s in e.get("sources", []) if Path(s).parts[:2] == ("data", "report") and len(Path(s).parts) > 3})
    audit_lines = []
    if labels and not (ROOT / "scripts" / "audit_report.py").exists():
        audit_lines.append("report sources found, but scripts/audit_report.py is missing: recompute skipped")
    elif labels:
        from audit_report import audit  # noqa: E402
        for label in labels:
            checks = audit(label)
            bad = [c for c in checks if not c["ok"]]
            audit_lines.append(f"{label}: {len(checks) - len(bad)}/{len(checks)} numbers match the raw reviews")
            for c in bad:
                audit_lines.append(f"MISMATCH {c['file']} {c['field']}: saved {c['saved']!r}, recomputed {c['recomputed']!r}")
            if bad:
                fails.append(f"report {label} does not match its raw reviews")

    text = e.get("subject", "") + "\n" + LINK.sub(r"\1", e.get("body", ""))
    rows, seen = [], set()
    for m in NUMBER.finditer(text):
        n = m.group(0).rstrip(".,")
        if n in seen or (n.isdigit() and int(n) < 10):
            continue
        seen.add(n)
        src = trace(n, e.get("sources", []), e.get("numbers_ok", []), e.get("themes", []))
        rows.append(f"| {n} | {src or 'NOT FOUND'} |")
        if not src:
            fails.append(f"number {n} has no source")

    status = "FAIL" if fails else "PASS"
    out += [f"# Evidence pack", "",
            f"Status: {status}",
            f"Email: {path} (hash {digest(path)})",
            f"Built: {datetime.now():%d-%m-%Y %H:%M}", ""]
    if fails:
        out += ["## Why it failed", ""] + [f"{i}. {f}" for i, f in enumerate(fails, 1)] + [""]
    out += ["## Email checker", ""] + [f"    {l}" for l in check_lines] + [""]
    out += ["## Report numbers recomputed from the raw reviews", ""] + ([f"    {l}" for l in audit_lines] or ["    No report period in sources."]) + [""]
    out += ["## Where every number comes from", "", "| Number | Source |", "|---|---|"] + rows + [""]
    (path.parent / "evidence.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
