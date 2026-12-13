"""Validate the launch-ready skill. Standard library only.

Run from the repository root:  python test/validate_skill.py
Exits with status 1 if any problem is found.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "launch-ready"
SKILL_DIR = ROOT / "skills" / SKILL_NAME
errors = []


def error(msg):
    errors.append(msg)


def read(path):
    return path.read_text(encoding="utf-8")


# 1. SKILL.md frontmatter (Agent Skills specification)
skill = read(SKILL_DIR / "SKILL.md")
m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
if not m:
    error("SKILL.md: missing YAML frontmatter")
else:
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or name.group(1).strip() != SKILL_NAME:
        error(f"SKILL.md: name must be '{SKILL_NAME}'")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name.group(1).strip()) or len(name.group(1).strip()) > 64:
        error("SKILL.md: name must be lowercase letters, digits and hyphens, at most 64 characters")
    if not desc:
        error("SKILL.md: missing description")
    else:
        d = desc.group(1).strip()
        if not 1 <= len(d) <= 1024:
            error(f"SKILL.md: description is {len(d)} characters (allowed 1-1024)")
        if re.search(r"[<>]", d):
            error("SKILL.md: description must not contain < or >")
if skill.count("\n") > 500:
    error(f"SKILL.md: {skill.count(chr(10))} lines; keep it under 500 and move detail to references/")

# Generated or third-party folders (the website build, installed packages) are not part of the skill
SKIP_DIRS = {".git", ".launch-ready", "node_modules", ".next", "out"}
md_files = sorted(p for p in ROOT.rglob("*.md") if not SKIP_DIRS & set(p.parts))

# Paths like references/... are relative to the skill folder, wherever they are mentioned

# 2. Referenced files exist
for f in md_files:
    for ref in re.findall(r"(references/[A-Za-z0-9_./-]+\.md)", read(f)):
        if not (SKILL_DIR / ref).exists():
            error(f"{f.relative_to(ROOT)}: references missing file {ref}")

# 3. Checklist IDs: well-formed, unique, grouped under their section, numbered without gaps
checklist_files = sorted((SKILL_DIR / "references" / "phases").glob("*.md")) + [SKILL_DIR / "references" / "audit-protocol.md"]
ids = Counter()
by_section = defaultdict(list)
for f in checklist_files:
    section = None
    for n, line in enumerate(read(f).split("\n"), 1):
        h = re.match(r"^## (\d{3})\. ", line)
        if h:
            section = h.group(1)
            continue
        item = re.match(r"^- \[(\d{3})\.(\d{2})\] \S", line)
        if item:
            sid = f"{item.group(1)}.{item.group(2)}"
            ids[sid] += 1
            if item.group(1) != section:
                error(f"{f.relative_to(ROOT)}:{n}: [{sid}] is not under its section heading ## {item.group(1)}.")
            by_section[item.group(1)].append(int(item.group(2)))
for sid, count in ids.items():
    if count > 1:
        error(f"check ID [{sid}] appears {count} times")
for section, nums in by_section.items():
    if sorted(nums) != list(range(1, len(nums) + 1)):
        error(f"section {section}: item numbers {sorted(nums)} are not 1..{len(nums)} "
              "(never delete or renumber items; mark retired ones as RETIRED)")

# 4. Every ID mentioned anywhere exists
id_ref = re.compile(r"(?<![\d.])(\d{3}\.\d{2})(?:-(\d{3}\.\d{2}))?(?![\d.])")
for f in md_files:
    for a, b in id_ref.findall(read(f)):
        refs = [a] if not b else [f"{a[:3]}.{n:02d}" for n in range(int(a[4:]), int(b[4:]) + 1)]
        for r in refs:
            if r not in ids:
                error(f"{f.relative_to(ROOT)}: mentions unknown check ID {r}")

# 5. Claude Code plugin and marketplace manifests
try:
    plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    if plugin.get("name") != SKILL_NAME:
        error(f".claude-plugin/plugin.json: name must be '{SKILL_NAME}'")
    entries = [p for p in market.get("plugins", []) if p.get("name") == SKILL_NAME]
    if len(entries) != 1:
        error(f".claude-plugin/marketplace.json: needs exactly one plugin named '{SKILL_NAME}'")
    elif entries[0].get("source") != "./":
        error(".claude-plugin/marketplace.json: plugin source must be './' (the skill lives in skills/)")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(plugin.get("version", ""))):
        error(".claude-plugin/plugin.json: version must look like 1.2.3")
    elif f"## {plugin['version']} " not in read(ROOT / "CHANGELOG.md"):
        error(f"CHANGELOG.md: no entry for version {plugin['version']} from plugin.json")
    cff = re.search(r"^version:\s*(\S+)", read(ROOT / "CITATION.cff"), re.M)
    if not cff or cff.group(1) != plugin.get("version"):
        error("CITATION.cff: version must match .claude-plugin/plugin.json")
except (OSError, ValueError) as exc:
    error(f".claude-plugin: {exc}")

# 6. Relative links, images and #anchors in markdown resolve
def strip_code(text):
    return re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", text, flags=re.S))


def slug(heading):
    heading = re.sub(r"<[^>]+>", "", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def anchors(path):
    found, seen = set(), Counter()
    text = strip_code(read(path))
    for h in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M) + re.findall(r"<h[1-6][^>]*>(.*?)</h[1-6]>", text):
        s = slug(h)
        found.add(s if not seen[s] else f"{s}-{seen[s]}")
        seen[s] += 1
    return found


for f in md_files:
    text = strip_code(read(f))
    links = re.findall(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text)
    links += re.findall(r'(?:src|href|srcset)="([^"]+)"', text)
    for link in links:
        if re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I):
            continue
        path, _, frag = link.partition("#")
        target = (f.parent / path).resolve() if path else f
        if path and not target.exists():
            error(f"{f.relative_to(ROOT)}: link to missing file {link}")
        elif frag and target.suffix == ".md" and frag not in anchors(target):
            error(f"{f.relative_to(ROOT)}: link to missing heading {link}")

# 7. JSON files parse
for f in sorted(ROOT.rglob("*.json")):
    if SKIP_DIRS & set(f.parts):
        continue
    try:
        json.loads(read(f))
    except ValueError as exc:
        error(f"{f.relative_to(ROOT)}: invalid JSON: {exc}")

# 8. Shell snippets parse
bash = shutil.which("bash")
if bash:
    for f in md_files:
        for i, block in enumerate(re.findall(r"```bash\n(.*?)```", read(f), re.S), 1):
            with tempfile.NamedTemporaryFile("w", suffix=".sh", delete=False, encoding="utf-8") as tmp:
                tmp.write(block)
            result = subprocess.run([bash, "-n", tmp.name], capture_output=True, text=True)
            Path(tmp.name).unlink()
            if result.returncode != 0:
                error(f"{f.relative_to(ROOT)}: bash block {i} has a syntax error: {result.stderr.strip()}")
else:
    print("note: bash not found, shell snippets not checked")

print(f"{len(md_files)} markdown files, {sum(ids.values())} checks in {len(by_section)} sections")
if errors:
    print(f"\n{len(errors)} problem(s):")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print("OK")
