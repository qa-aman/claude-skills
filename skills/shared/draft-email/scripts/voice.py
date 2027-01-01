"""The user's own email voice: find it, read its checks, or measure it from emails they really wrote.

Usage:
  voice.py show                         print which voice file is used and its checks
  voice.py learn [--max 100]             read the last sent emails through Composio (read only) and print the measured voice
  voice.py learn --from-file FILE       same, from emails pasted into FILE, separated by a line with ---
  add --stats-only to print the numbers without any email text

Voice file, first match wins: config/voice.md (this project), then ~/.claude/draft-email/voice.md (every project).
Both sit outside the skill, so an update never overwrites them. Nothing from the emails is saved to disk here.
"""
import argparse
import html
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from statistics import median

HOME_DIR = Path.home() / ".claude" / "draft-email"   # settings and emails for every project
PLACES = [Path("config/voice.md"), HOME_DIR / "voice.md"]
DEFAULTS = {"contractions": "no", "dashes": "no", "semicolons": "no", "sign_off": "Best,", "name": ""}
CONTRACTION = re.compile(r"\b\w+(n['’]t|['’](re|ve|ll|m|d))\b|\b(it|that|what|there|here|let|he|she|who|where)['’]s\b", re.I)
GREETING = re.compile(r"^(hi|hello|hey|dear|good (morning|afternoon|evening))\b.{0,40}$", re.I)
CUT = re.compile(r"^\s*(On .{5,200}wrote:|-{2,}\s*(Original|Forwarded) message|_{8,}|From: .+|-- ?$)", re.I)
AUTO = re.compile(r"^(accepted|declined|tentative|invitation|updated invitation|canceled event|automatic reply|out of office)\b", re.I)


def config_file() -> Path:
    """This project's config, else the one for every project."""
    here = Path("config/email.json")
    return here if here.exists() else HOME_DIR / "email.json"


def voice_file() -> Path | None:
    return next((p for p in PLACES if p.exists()), None)


def load_voice() -> dict:
    """Checks from the block between the first two --- lines. Missing keys keep the default."""
    v, path = dict(DEFAULTS), voice_file()
    if path:
        block = re.match(r"\s*---\n(.*?)\n---", path.read_text(encoding="utf-8"), re.S)
        if not block:
            sys.exit(f"{path} has no checks block. Copy the top of references/voice-template.md.")
        for line in block.group(1).splitlines():
            key, _, value = line.partition(":")
            if key.strip() in v:
                v[key.strip()] = value.strip()
        for key in ("contractions", "dashes", "semicolons"):
            if v[key] not in ("yes", "no"):
                sys.exit(f"{path}: {key} must be yes or no, found {v[key]!r}")
    return v


def sign_off_pattern(v: dict) -> re.Pattern:
    """The closing the email must end with. Several are split by |, and "none" means the name alone."""
    name = re.escape(v["name"]) if v["name"] else r"[^\n]+"
    options = [s.strip() for s in v["sign_off"].split("|")]
    close = "|".join("" if s.lower() == "none" else re.escape(s) + r"\s*\n\s*" for s in options)
    return re.compile(rf"\n\s*(?:{close}){name}\s*$")


def own_words(text: str) -> str:
    """Drop the quoted thread and signature, so other people's words never shape the voice."""
    kept = []
    if re.search(r"<(div|p|br)\b", text, re.I):
        text = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>|</(p|div|li)>", "\n", text, flags=re.I)))
    flat = re.sub(r"(?m)^(On [^\n]{5,200})\n([^\n]{0,120}wrote:)", r"\1 \2", text.replace("\r", ""))
    for line in flat.splitlines():
        if CUT.match(line):
            break
        if not line.lstrip().startswith(">"):
            kept.append(line.rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(kept)).strip()


def drop_automated(mails: list[str]) -> list[str]:
    """Drop alerts and reports sent from the user's address: half or more of their lines repeat in 2 other emails."""
    def lines(t: str) -> set[str]:
        clean = (re.sub(r"https?://\S+|\d+", "#", l).strip().lower() for l in t.splitlines())
        return {l for l in clean if len(l.split()) >= 3}
    sets = [lines(t) for t in mails]
    seen = Counter(l for s in sets for l in s)
    return [t for t, s in zip(mails, sets) if s and sum(seen[l] >= 3 for l in s) * 2 < len(s)]


def drafted_here() -> set[str]:
    """Subjects this skill drafted. Learning from them would teach the voice its own output."""
    out = set()
    for root in (Path("emails"), HOME_DIR / "emails"):
        for p in root.glob("*/email.json"):
            out.add(json.loads(p.read_text(encoding="utf-8")).get("subject", "").strip().lower())
    return out


def fetch_sent(limit: int) -> list[str]:
    cfg_path = config_file()
    if not cfg_path.exists():
        sys.exit(f"No config/email.json here and no {HOME_DIR / 'email.json'}. Set it up, or use --from-file with 5 or more pasted emails.")
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    args = {"query": "in:sent -in:chats -to:me", "max_results": limit, "verbose": True}
    run = subprocess.run(["composio", "execute", "GMAIL_FETCH_EMAILS", "--account", cfg["gmail_connection"], "-d", json.dumps(args)],
                         capture_output=True, text=True, timeout=180)
    start = run.stdout.find("{")
    if run.returncode != 0 or start < 0:
        sys.exit(f"Could not read sent mail:\n{run.stderr or run.stdout}")
    res = json.loads(run.stdout[start:])
    if res.get("storedInFile"):
        saved = Path(res["outputFilePath"])
        res = json.loads(saved.read_text(encoding="utf-8"))
        saved.unlink()
    if res.get("successful") is False:
        sys.exit(f"Could not read sent mail: {res.get('error')}")
    skip, out = drafted_here(), []
    for m in (res.get("data") or res).get("messages", []):
        subject = (m.get("subject") or "").strip()
        if cfg["gmail_account"].lower() not in (m.get("sender") or "").lower():
            continue
        if AUTO.match(subject) or re.sub(r"^(re|fwd?):\s*", "", subject.lower()) in skip:
            continue
        out.append(m.get("messageText") or "")
    return out


def measure(mails: list[str]) -> dict:
    n = len(mails)
    greet, close, per_sentence, words = Counter(), Counter(), [], []
    for t in mails:
        lines = [l.strip() for l in t.splitlines() if l.strip()]
        if GREETING.match(lines[0]):
            greet[lines[0].split()[0].strip(",").capitalize()] += 1
        else:
            greet["(none)"] += 1
        tail = [l for l in lines[-3:] if len(l.split()) <= 4 and "http" not in l and re.search(r"[A-Za-z]", l)]
        close[" / ".join(tail[-2:]) or "(none)"] += 1
        words.append(len(t.split()))
        per_sentence += [len(s.split()) for s in re.split(r"(?<=[.?!])\s+|\n+", t) if len(s.split()) > 2]
    share = lambda pat: sum(bool(re.search(pat, t)) for t in mails)
    return {"emails": n, "words_per_email_median": median(words), "words_per_sentence_median": median(per_sentence or [0]),
            "greetings": dict(greet.most_common(5)), "closings": dict(close.most_common(5)),
            "emails_with_contractions": sum(bool(CONTRACTION.search(t)) for t in mails),
            "emails_with_dashes": share("[—–]"), "emails_with_semicolons": share(";"),
            "emails_with_exclamation": share("!"), "emails_with_ellipsis": share(r"\.\.|…"),
            "emails_with_numbered_list": share(r"(?m)^\s*\d+[.)]\s"), "emails_with_bullets": share(r"(?m)^\s*[-*•]\s")}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["show", "learn"])
    p.add_argument("--max", type=int, default=100)
    p.add_argument("--from-file")
    p.add_argument("--stats-only", action="store_true")
    a = p.parse_args()
    if a.cmd == "show":
        print(f"voice file: {voice_file() or 'none, default voice'}")
        print(json.dumps(load_voice(), indent=1))
        return
    raw = re.split(r"(?m)^---\s*$", Path(a.from_file).read_text(encoding="utf-8")) if a.from_file else fetch_sent(a.max)
    written = [t for t in map(own_words, raw) if len(t.split()) >= 15]
    mails = drop_automated(written)
    print(f"{len(raw)} emails read, {len(raw) - len(written)} too short, {len(written) - len(mails)} look automated, {len(mails)} used")
    if len(mails) < 5:
        sys.exit(f"Only {len(mails)} usable emails (15 words or more, own words only). Need 5: raise --max or paste some with --from-file.")
    print(json.dumps(measure(mails), indent=1, ensure_ascii=False))
    if not a.stats_only:
        for i, t in enumerate(mails[:12], 1):
            print(f"\n===== sample {i} =====\n{t[:1500]}")


if __name__ == "__main__":
    main()
