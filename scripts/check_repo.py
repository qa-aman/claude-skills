#!/usr/bin/env python3
"""Repo gate: everything that must agree before a commit or a merge.

    python3 scripts/check_repo.py          # exit 1 on any FAIL
    python3 scripts/check_repo.py --quiet  # print FAILs and the summary only

Runs in CI (.github/workflows/validate.yml) and in the pre-commit hook (.githooks/pre-commit).
Needs PyYAML, because the vendored skill-creator validator imports it.

FAIL (blocks):
  1. Anthropic's skill-creator validator, vendored verbatim and pinned in scripts/vendor/skill_creator/PIN.
     Frontmatter keys it rejects are accepted only if Claude Code documents them (CC_FIELDS below).
  2. Two skills share a folder name. install.sh copies by name, so one overwrites the other.
  3. skills.json, the folders on disk and VERSIONS.md list different skills.
  4. The skill count in README.md or .claude-plugin/*.json is wrong.
  5. A skill on the grounded standard (metadata.grounded_in) scores below 85 on skill_quality.py
     or has fewer than 3 evals.
  6. A knowledge/ folder exists at the repo root (test residue from the marketing skills).

WARN (never blocks):
  7. The skill-creator installed on this machine differs from the pinned copy: review and re-pin.
  8. Backlog: skills not yet on the grounded standard.
"""

from __future__ import annotations

import filecmp
import importlib.util
import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENDOR = ROOT / "scripts" / "vendor" / "skill_creator"
QUALITY_MIN = 85
EVALS_MIN = 3

# Claude Code extensions to the Agent Skills spec, from the frontmatter reference at
# https://code.claude.com/docs/en/skills (checked 17-10-2026). Re-check when re-pinning.
CC_FIELDS = {
    "when_to_use", "argument-hint", "arguments", "disable-model-invocation", "user-invocable",
    "disallowed-tools", "model", "effort", "context", "agent", "background", "hooks", "paths", "shell",
}

LOCAL_SKILL_CREATOR = Path.home() / (
    ".claude/plugins/marketplaces/claude-plugins-official/plugins/skill-creator/"
    "skills/skill-creator/scripts/quick_validate.py"
)


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def skill_dirs() -> list[Path]:
    return sorted(p.parent for p in (ROOT / "skills").rglob("SKILL.md"))


def registry_key(d: Path) -> str:
    rel = d.relative_to(ROOT / "skills").parts
    return f"shared/{rel[1]}" if rel[0] == "shared" else f"{rel[1]}/{rel[2]}"


def check_validator(dirs, fails):
    try:
        qv = load("quick_validate", VENDOR / "quick_validate.py")
    except ModuleNotFoundError as e:
        fails.append(f"validator: {e.name} not installed. Run: bash scripts/setup_hooks.sh")
        return
    for d in dirs:
        ok, msg = qv.validate_skill(d)
        if ok:
            continue
        m = re.match(r"Unexpected key\(s\) in SKILL\.md frontmatter: ([^.]+)\.", msg)
        if m and {k.strip() for k in m.group(1).split(",")} <= CC_FIELDS:
            continue
        fails.append(f"validator: {d.relative_to(ROOT)}: {msg}")


def check_duplicates(dirs, fails):
    seen: dict[str, Path] = {}
    for d in dirs:
        if d.name in seen:
            fails.append(f"duplicate name: {d.name} in {seen[d.name].relative_to(ROOT)} and {d.relative_to(ROOT)}")
        seen[d.name] = d


def check_registries(dirs, fails):
    disk = {registry_key(d) for d in dirs}
    reg = set(json.loads((ROOT / "skills.json").read_text())["skills"])
    for k in sorted(disk - reg):
        fails.append(f"skills.json: {k} is on disk but not registered (install.sh cannot see it)")
    for k in sorted(reg - disk):
        fails.append(f"skills.json: {k} is registered but has no folder (install.sh will error)")
    versions = (ROOT / "VERSIONS.md").read_text()
    rows = set(re.findall(r"`skills/((?:by-role/)?[^`]+)`", versions))
    paths = {str(d.relative_to(ROOT / "skills")) for d in dirs}
    for p in sorted(paths - rows):
        fails.append(f"VERSIONS.md: no row for skills/{p}")
    for p in sorted(rows - paths):
        fails.append(f"VERSIONS.md: row for skills/{p}, which does not exist")


def check_counts(dirs, fails):
    n = len(dirs)
    roles = len({d.parent.name for d in dirs if d.parent.parent.name == "by-role"})
    readme = (ROOT / "README.md").read_text()
    m = re.search(r"\*\*(\d+) skills across (\d+) roles\.\*\*", readme)
    if not m:
        fails.append("README.md: tagline '**N skills across M roles.**' not found")
    elif (int(m.group(1)), int(m.group(2))) != (n, roles):
        fails.append(f"README.md: says {m.group(1)} skills across {m.group(2)} roles, actual {n} across {roles}")
    for f in sorted((ROOT / ".claude-plugin").glob("*.json")):
        for said in re.findall(r"(\d+) ready-to-use", f.read_text()):
            if int(said) != n:
                fails.append(f"{f.relative_to(ROOT)}: says {said} skills, actual {n}")


def check_grounded(dirs, fails, warns):
    sq = load("skill_quality", ROOT / "scripts" / "skill_quality.py")
    backlog = []
    for d in dirs:
        fm = re.match(r"^---\n(.*?)\n---\n", (d / "SKILL.md").read_text(), re.S)
        if not fm or "grounded_in:" not in fm.group(1):
            backlog.append(registry_key(d))
            continue
        total = sq.score(d)[0]
        ev = d / "evals" / "evals.json"
        n = len(json.loads(ev.read_text()).get("evals", [])) if ev.exists() else 0
        if total < QUALITY_MIN:
            fails.append(f"quality: {registry_key(d)} scores {total} (min {QUALITY_MIN}). Run skill_quality.py --detail")
        if n < EVALS_MIN:
            fails.append(f"evals: {registry_key(d)} has {n} evals (min {EVALS_MIN})")
    if backlog:
        roles = {}
        for k in backlog:
            roles[k.split("/")[0]] = roles.get(k.split("/")[0], 0) + 1
        summary = ", ".join(f"{r} {c}" for r, c in sorted(roles.items(), key=lambda x: -x[1]))
        warns.append(f"backlog: {len(backlog)} skills not on the grounded standard ({summary})")


def check_residue(fails):
    if (ROOT / "knowledge").exists():
        fails.append("knowledge/ exists at the repo root: test residue from a marketing skill run. Delete it.")


def check_pin(warns):
    if LOCAL_SKILL_CREATOR.exists() and not filecmp.cmp(LOCAL_SKILL_CREATOR, VENDOR / "quick_validate.py", shallow=False):
        warns.append(
            "skill-creator: your installed quick_validate.py differs from the pinned copy. "
            "Anthropic may have changed the standard. Review the diff, then re-pin (see scripts/vendor/skill_creator/PIN)."
        )


def main() -> int:
    quiet = "--quiet" in sys.argv
    dirs = skill_dirs()
    fails: list[str] = []
    warns: list[str] = []
    check_validator(dirs, fails)
    check_duplicates(dirs, fails)
    check_registries(dirs, fails)
    check_counts(dirs, fails)
    with redirect_stdout(io.StringIO()):
        check_grounded(dirs, fails, warns)
    check_residue(fails)
    check_pin(warns)

    for f in fails:
        print(f"FAIL  {f}")
    if not quiet:
        for w in warns:
            print(f"WARN  {w}")
    print(f"\n{len(dirs)} skills checked: {len(fails)} failures, {len(warns)} warnings.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
