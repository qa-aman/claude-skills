"""Save a checked email.json as a Gmail draft. Never sends.

Usage: save_draft.py emails/<folder>/email.json [--dry-run] [--update]
The body is sent as HTML: paragraphs, numbered lists, and [words](url) as real hyperlinks.
--update rewrites the draft already saved for this folder (same draft id) instead of refusing.
Reads config/email.json: {"gmail_account": "...", "gmail_connection": "<composio word_id>"}.
Refuses unless evidence.md (from evidence.py) says PASS for this exact email.json.
Checks Composio is on the org named in "composio_org" (if set) and that the connection's mailbox is gmail_account,
refuses if gmail_draft.json already exists in the folder, then calls GMAIL_CREATE_EMAIL_DRAFT.
"""
import argparse
import hashlib
import html
import re
import json
import subprocess
import sys
from pathlib import Path



def composio(args: list[str]) -> dict:
    out = subprocess.run(["composio", *args], capture_output=True, text=True, timeout=120)
    text = out.stdout.strip()
    start = text.find("{")
    if out.returncode != 0 or start < 0:
        sys.exit(f"composio {' '.join(args[:2])} failed:\n{out.stderr or out.stdout}")
    return json.loads(text[start:])


LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
NUM = re.compile(r"^\d+\.\s+")


def to_html(body: str) -> str:
    def inline(t: str) -> str:
        out, pos = [], 0
        for m in LINK.finditer(t):
            out.append(html.escape(t[pos:m.start()]))
            out.append(f'<a href="{html.escape(m.group(2), quote=True)}">{html.escape(m.group(1))}</a>')
            pos = m.end()
        out.append(html.escape(t[pos:]))
        return "".join(out)

    parts = []
    for block in re.split(r"\n\s*\n", body.strip()):
        lines = block.splitlines()
        items = [l for l in lines if NUM.match(l)]
        if items:
            head = [l for l in lines if not NUM.match(l)]
            if head:
                parts.append("<p>" + "<br>".join(inline(l) for l in head) + "</p>")
            parts.append("<ol>" + "".join(f"<li>{inline(NUM.sub('', l))}</li>" for l in items) + "</ol>")
        else:
            parts.append("<p>" + "<br>".join(inline(l) for l in lines) + "</p>")
    return "\n".join(parts)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("email_json")
    p.add_argument("--dry-run", action="store_true", help="run every check, create nothing")
    p.add_argument("--update", action="store_true", help="rewrite the existing draft for this folder")
    args = p.parse_args()

    path = Path(args.email_json)
    folder = path.parent
    existing = json.loads((folder / "gmail_draft.json").read_text()) if (folder / "gmail_draft.json").exists() else None
    if existing and not args.update:
        sys.exit(f"A Gmail draft already exists for {folder}: {(folder / 'gmail_draft.json').read_text()}")
    if not (folder / "email.txt").exists():
        sys.exit("Run check_email.py first.")
    ev = folder / "evidence.md"
    want = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
    ev_text = ev.read_text(encoding="utf-8") if ev.exists() else ""
    if "Status: PASS" not in ev_text or f"(hash {want})" not in ev_text:
        sys.exit("No passing evidence pack for this exact email.json. Run "
                 f".claude/skills/draft-email/scripts/evidence.py {path} and fix what it reports.")
    e = json.loads(path.read_text(encoding="utf-8"))
    cfg = json.loads(Path("config/email.json").read_text(encoding="utf-8"))
    account, conn = cfg["gmail_account"], cfg["gmail_connection"]

    org = cfg.get("composio_org")
    if org:
        who = composio(["whoami"])
        if who.get("current_org_name") != org:
            sys.exit(f"Composio is on {who.get('current_org_name')}, not {org}. Switch first.")
    prof = composio(["execute", "GMAIL_GET_PROFILE", "--account", conn, "-d", "{}"])
    mailbox = (prof.get("data") or {}).get("emailAddress")
    if mailbox != account:
        sys.exit(f"Connection {conn} is {mailbox}, not {account}. Fix config/email.json.")

    to, cc = e.get("to", []), e.get("cc", [])
    payload = {"subject": e["subject"], "body": to_html(e["body"]), "is_html": True}
    if to:
        payload["recipient_email"] = to[0]
        if to[1:]:
            payload["extra_recipients"] = to[1:]
    if cc:
        payload["cc"] = cc
    if args.dry_run:
        print(f"Dry run OK: would draft in {account}, to {to or 'nobody yet'}, cc {cc or 'nobody'}.")
        return

    if existing:
        payload["draft_id"] = existing["draft_id"]
        res = composio(["execute", "GMAIL_UPDATE_DRAFT", "--account", conn, "-d", json.dumps(payload)])
    else:
        res = composio(["execute", "GMAIL_CREATE_EMAIL_DRAFT", "--account", conn, "-d", json.dumps(payload)])
    if not res.get("successful"):
        sys.exit(f"Draft not created: {res.get('error')}")
    d = res["data"]
    d.setdefault("id", existing["draft_id"] if existing else None)
    (folder / "gmail_draft.json").write_text(json.dumps({"account": account, "draft_id": d["id"], "url": d.get("display_url")}, indent=1))
    print(f"Draft saved in {account}: {d.get('display_url')}")


if __name__ == "__main__":
    main()
