"""Check an email.json against the draft-email rules. Exit 1 on any failure.

Usage: check_email.py emails/<folder>/email.json
Links must be written as [words](https://...). A bare URL fails.
Writes email.txt beside it (subject + body, links as "words (url)") and runs ~/.claude/scripts/slop_check.py on it.
"""
import json
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from voice import CONTRACTION, PLACES, load_voice, sign_off_pattern, voice_file  # noqa: E402

SKILL = Path(__file__).resolve().parent.parent
SLOP = Path.home() / ".claude" / "scripts" / "slop_check.py"
AUDIENCES = {p.stem for p in (SKILL / "references" / "audiences").glob("*.md")}
GOALS = {p.stem for p in (SKILL / "references" / "goals").glob("*.md")}
MULTI_QUESTION_GOALS = {"negotiate", "bad-news", "sell"}
GREETING = re.compile(r"^(hi|hello|hey|dear|good (morning|afternoon|evening))\b", re.I)
NUMBER = re.compile(r"(?<![A-Za-z])\d[\d,]*(?:\.\d+)*(?:-\d{2}-\d{4})?")
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
EMAIL = re.compile(r"^[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+$")


def word_limit(audience: str) -> int:
    m = re.search(r"Word limit: (\d+)", (SKILL / "references" / "audiences" / f"{audience}.md").read_text())
    return int(m.group(1))


def sentences(text: str) -> list[str]:
    flat = re.sub(r"\s+", " ", text).strip()
    return [s for s in re.split(r"(?<=[.?!:])\s+(?=[A-Z0-9])", flat) if s]


QUOTE = re.compile(r"[\"“]([^\"”]{20,})[\"”]")
CALENDAR = Path("config/calendar.json")
DMY = "%d-%m-%Y"


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip().strip(".,!?").lower()


def check_quotes(body: str, e: dict) -> list[str]:
    """Every quoted user line must come from a theme in a complaints/praise source, and that theme must be declared."""
    by_theme = {}
    for s in e.get("sources", []):
        p = Path(s)
        if p.name in ("complaints.json", "praise.json") and p.exists():
            for r in json.loads(p.read_text(encoding="utf-8"))["rows"]:
                by_theme[r["theme"]] = norm(r.get("quote", ""))
    declared = e.get("themes", [])
    out = [f"themes lists {t!r}, which is not a theme in the sources" for t in declared if by_theme and t not in by_theme]
    for m in QUOTE.finditer(body):
        q = norm(m.group(1))
        hit = [t for t, full in by_theme.items() if full and q in full]
        short = m.group(1)[:50]
        if not hit:
            out.append(f'quote "{short}..." is not in any complaints/praise source: copy quotes from the report')
        elif not declared:
            out.append(f'quote "{short}..." is from theme {hit[0]!r}: add "themes" to email.json listing the themes this email covers')
        elif not set(hit) & set(declared):
            out.append(f'quote "{short}..." is from theme {hit[0]!r}, but this email covers {declared}: use a quote from its own theme')
    return out


def check_deadlines(body: str) -> list[str]:
    """A deadline must not be past or inside a quiet period from config/calendar.json."""
    today = date.today()
    found = []
    monday_next = today + timedelta(days=7 - today.weekday())
    for pat, d in [(r"\bend of next week\b", monday_next + timedelta(days=4)),
                   (r"\bend of (the|this) week\b", today + timedelta(days=(4 - today.weekday()) % 7)),
                   (r"\bby next week\b", monday_next)]:
        if re.search(pat, body, re.I):
            found.append((re.search(pat, body, re.I).group(0), d))
    for m in re.finditer(r"\b(?:by|before|until)\s+(\d{2}-\d{2}-\d{4})\b", body, re.I):
        found.append((m.group(0), datetime.strptime(m.group(1), DMY).date()))
    quiet = []
    if CALENDAR.exists():
        for q in json.loads(CALENDAR.read_text(encoding="utf-8")).get("quiet_periods", []):
            quiet.append((datetime.strptime(q["from"], DMY).date(), datetime.strptime(q["to"], DMY).date(), q.get("why", "")))
    out = []
    for phrase, d in found:
        if d < today:
            out.append(f'deadline "{phrase}" ({d:%d-%m-%Y}) is already past')
        for a, b, why in quiet:
            if a <= d <= b:
                out.append(f'deadline "{phrase}" lands on {d:%d-%m-%Y}, inside {a:%d-%m-%Y} to {b:%d-%m-%Y} ({why}): '
                           f'use a fixed date from {b + timedelta(days=1):%d-%m-%Y} or later')
    return out


def older_drafts(path: Path, aud: str) -> list[str]:
    """Warn when an earlier Gmail draft for the same team (folder name after the date) already exists."""
    def team(folder: Path) -> str:
        return re.sub(r"^\d{2}-\d{2}-\d{4}-", "", folder.name).split("-")[0]
    here = path.parent.resolve()
    out = []
    for other in sorted(here.parent.glob("*/gmail_draft.json")):
        f = other.parent
        if f == here or team(f) != team(here):
            continue
        try:
            draft = json.loads(other.read_text(encoding="utf-8")).get("draft_id")
        except (OSError, json.JSONDecodeError):
            continue
        out.append(f"an earlier {team(here)} draft is still saved: {f.name} ({draft}). Name it in the hand-over so the user can delete it in Gmail.")
    return out


def main() -> None:
    path = Path(sys.argv[1])
    e = json.loads(path.read_text(encoding="utf-8"))
    fails, warns = [], []
    voice = load_voice()
    closing = sign_off_pattern(voice)
    if not voice_file():
        warns.append(f"no voice file, using the default voice. Offer once to build {PLACES[1]} (SKILL.md step 1), ignore this if the user declined")

    aud, goal = e.get("audience"), e.get("goal")
    if aud not in AUDIENCES:
        sys.exit(f"audience must be one of {sorted(AUDIENCES)}")
    if goal not in GOALS:
        sys.exit(f"goal must be one of {sorted(GOALS)}")
    subject, body, ask = e.get("subject", "").strip(), e.get("body", "").strip(), e.get("ask", "").strip()

    for a in e.get("to", []) + e.get("cc", []):
        if not EMAIL.match(a):
            fails.append(f"not an email address: {a!r}")

    for a in e.get("attachments", []):
        if not Path(a).expanduser().is_file():
            fails.append(f"attachment not found: {a}")
    if re.search(r"\battach(ed|ing|ment)\b", body, re.I) and not e.get("attachments"):
        warns.append("the body mentions an attachment, but attachments is empty")

    if not subject:
        fails.append("subject is empty")
    elif len(subject) > 70:
        fails.append(f"subject is {len(subject)} characters, limit 70")

    lines = body.splitlines()
    personal = e.get("voice") == "personal"
    if not personal and not closing.search(body):
        want = voice["name"] or "the sender name"
        fails.append(f"body must end with the user's closing ({voice['sign_off']}), then {want} on its own line")
    core_lines = lines[1:] if lines and GREETING.match(lines[0].strip()) else lines
    core = "\n".join(core_lines)
    core = closing.sub("", core)
    core = LINK.sub(r"\1", core)
    words = len(re.findall(r"\S+", core))
    limit = word_limit(aud)
    if words > limit:
        fails.append(f"body is {words} words, limit for {aud} is {limit}")

    if ask:
        flat_body = re.sub(r"\s+", " ", body)
        if re.sub(r"\s+", " ", ask) not in flat_body:
            fails.append("ask is not in the body word for word")
        else:
            first_two = " ".join(sentences(core)[:2])
            if re.sub(r"\s+", " ", ask)[:60] not in first_two:
                fails.append("ask is not in the first 2 sentences after the greeting")
    elif goal != "inform":
        fails.append(f"goal {goal} needs an ask")

    bare = re.findall(r"https?://\S+", LINK.sub(" ", body))
    if bare:
        fails.append("bare link, write it as [words](url) so it shows as a hyperlink: " + ", ".join(bare))

    q = body.count("?")
    if q > (3 if goal in MULTI_QUESTION_GOALS else 1):
        fails.append(f"{q} question marks: keep one ask per email")

    text = subject + "\n" + body
    style = [("contractions", "contraction", CONTRACTION), ("dashes", "em or en dash", re.compile(r"[—–]")),
             ("semicolons", "semicolon", re.compile(r";"))]
    for name, pat in [(label, rx) for key, label, rx in style if voice[key] == "no"] + [
                      ("ISO date", re.compile(r"\b\d{4}-\d{2}-\d{2}\b")),
                      ("US date", re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b"))]:
        hits = [m.group(0) for m in pat.finditer(text)]
        if hits:
            fails.append(f"{name}: {', '.join(sorted(set(hits)))}")

    src_text = ""
    for s in e.get("sources", []):
        p = Path(s)
        if not p.exists():
            fails.append(f"source not found: {s}")
        else:
            src_text += p.read_text(encoding="utf-8", errors="ignore")
    src_norm = src_text.replace(",", "")
    ok = " ".join(str(x) for x in e.get("numbers_ok", [])).replace(",", "")
    unsourced = []
    for m in NUMBER.finditer(re.sub(r"https?://\S+", " ", text)):
        n = m.group(0).rstrip(".,").replace(",", "")
        if not n or (n.isdigit() and int(n) < 10):
            continue
        if n not in src_norm and n not in ok:
            unsourced.append(m.group(0).rstrip(".,"))
    if unsourced:
        fails.append("numbers not in any source or numbers_ok: " + ", ".join(sorted(set(unsourced))))

    fails += check_quotes(body, e)
    fails += check_deadlines(body)
    warns += older_drafts(path, aud)

    txt = path.parent / "email.txt"
    txt.write_text(f"Subject: {subject}\n\n{LINK.sub(r'\1 (\2)', body)}\n", encoding="utf-8")
    if SLOP.exists():
        r = subprocess.run([sys.executable, str(SLOP), str(txt)], capture_output=True, text=True)
        if r.returncode != 0:
            fails.append("slop_check failed:\n" + r.stdout.strip())
        elif "warn" in r.stdout.lower():
            warns.append(r.stdout.strip())
    else:
        warns.append(f"{SLOP} not found, style check skipped")

    print(f"{aud} / {goal}: subject {len(subject)} chars, body {words}/{limit} words, {q} question mark(s)")
    for w in warns:
        print("WARN", w)
    if fails:
        for f in fails:
            print("FAIL", f)
        sys.exit(1)
    print(f"PASS, wrote {txt}")


if __name__ == "__main__":
    main()
