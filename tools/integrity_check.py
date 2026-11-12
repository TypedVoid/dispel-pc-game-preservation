"""Repo consistency checker — run after every writing session (target: PROBLEMS: 0).

Checks: source-tag <-> footer-def <-> sources.md anchor discipline, relative-link
resolution, P-code cross-check against private/contacts.md, a privacy-token leak
sweep over public files, and duplicate timeline dates.
"""
import os, re, sys, collections

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
# repo root = parent of tools/ — derived, so renaming the workspace can't break it
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems = []
warns = []

# 1) collect anchors from sources.md
src_path = os.path.join(ROOT, 'research', 'sources.md')
src = open(src_path, encoding='utf-8').read()
anchors = set(m.group(1).strip() for m in re.finditer(r'^####\s+(.+?)\s*$', src, re.M))
anchor_slugs = set(a.lower() for a in anchors)

ALLOWED_BARE = {'TODO', 'NOTE', 'U', 'C', 'X', 'OK'}
TAG_RE = re.compile(r'\[([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)*)\]')
DEF_RE = re.compile(r'^\[([A-Za-z0-9-]+)\]:\s*(\S+)\s*$', re.M)

md_files = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    # TEMP/ is the git-ignored scratch folder (raw agent dumps etc.) — never part of the public repo
    dirnames[:] = [d for d in dirnames if d not in ('.git', 'private', 'node_modules', 'output', 'TEMP')]
    for fn in filenames:
        if fn.endswith('.md'):
            md_files.append(os.path.join(dirpath, fn))

for path in sorted(md_files):
    rel = os.path.relpath(path, ROOT)
    text = open(path, encoding='utf-8').read()
    # strip fenced code blocks for tag analysis
    stripped = re.sub(r'```.*?```', '', text, flags=re.S)
    stripped_defs = DEF_RE.findall(text)
    defs = {}
    for k, v in stripped_defs:
        defs[k.upper()] = v
    # tag uses (outside defs, outside inline code)
    no_defs = DEF_RE.sub('', stripped)
    no_inline = re.sub(r'`[^`]*`', '', no_defs)
    used = set(t for t in TAG_RE.findall(no_inline) if t not in ALLOWED_BARE)
    # markdown link labels like [text](url) are excluded automatically since TAG_RE needs uppercase pattern; but [KGMA](...) style links exist? treat [X]( as link not tag:
    used = set(t for t in used if not re.search(r'\[' + re.escape(t) + r'\]\(', no_inline))

    if rel.replace('\\', '/') == 'research/sources.md':
        continue  # registry itself: skip tag/def discipline

    for t in sorted(used):
        if t not in defs:
            problems.append('%s: tag [%s] used but no footer def' % (rel, t))
    for d, target in sorted(defs.items()):
        # resolve target
        tgt = target.split('#')[0]
        frag = target.split('#')[1] if '#' in target else None
        if tgt:
            tpath = os.path.normpath(os.path.join(os.path.dirname(path), tgt))
            if not os.path.exists(tpath):
                problems.append('%s: def [%s] -> missing file %s' % (rel, d, target))
                continue
        if frag and (tgt.endswith('sources.md')):
            if frag not in anchor_slugs:
                problems.append('%s: def [%s] -> missing anchor #%s in sources.md' % (rel, d, frag))
        if d not in used and d not in ALLOWED_BARE:
            warns.append('%s: def [%s] unused' % (rel, d))

    # relative links check
    for m in re.finditer(r'\]\((?!https?://|mailto:|#)([^)#\s]+)(#[^)\s]*)?\)', stripped):
        target = m.group(1)
        if target.endswith('/issues'):
            continue  # intentional GitHub-web links, valid after publication
        tpath = os.path.normpath(os.path.join(os.path.dirname(path), target))
        if not os.path.exists(tpath):
            problems.append('%s: broken rel-link %s' % (rel, target))

# 2) P-code cross-check
priv_contacts = os.path.join(ROOT, 'private', 'contacts.md')
pcodes_defined = set()
if os.path.exists(priv_contacts):
    ptext = open(priv_contacts, encoding='utf-8').read()
    pcodes_defined = set(re.findall(r'\bP(\d+)\b', ptext))
for path in sorted(md_files):
    rel = os.path.relpath(path, ROOT)
    text = open(path, encoding='utf-8').read()
    for m in re.finditer(r'private\s+\*{0,2}P(\d+)\*{0,2}', text):
        if m.group(1) not in pcodes_defined:
            problems.append('%s: P-code P%s referenced but not in private/contacts.md' % (rel, m.group(1)))

# 3) privacy leak sweep (public files only)
# Generic patterns live here; the person-specific handles/names must NOT be written
# into this public file (that would leak exactly what the rule protects) — they are
# read from private/privacy-tokens.txt (git-ignored, one token per line, '#' = comment).
LEAK_PATTERNS = [r'hanmail', r'@naver', r'@gmail', r'@e2soft\.com', r'\bICQ\b']
tokens_file = os.path.join(ROOT, 'private', 'privacy-tokens.txt')
if os.path.exists(tokens_file):
    for line in open(tokens_file, encoding='utf-8'):
        line = line.split('#')[0].strip()
        if line:
            LEAK_PATTERNS.append(re.escape(line))
else:
    warns.append('private/privacy-tokens.txt missing — only generic privacy patterns checked')
LEAK = re.compile('|'.join(LEAK_PATTERNS), re.I)
scan_files = md_files + [os.path.join(ROOT, 'tools', f)
                         for f in os.listdir(os.path.join(ROOT, 'tools'))
                         if f.endswith('.py')]
for path in sorted(set(scan_files)):
    if os.path.abspath(path) == os.path.abspath(__file__):
        continue  # this file holds the generic patterns by design
    rel = os.path.relpath(path, ROOT)
    text = open(path, encoding='utf-8', errors='replace').read()
    # defeat literal-splitting: "a" + "b" and 'a' + 'b' are joined before matching,
    # so a token cannot be hidden by concatenating it out of pieces
    text = re.sub(r'''["']\s*\+\s*["']''', '', text)
    for m in LEAK.finditer(text):
        problems.append('%s: PRIVACY token "%s"' % (rel, m.group(0)))

# 4) timeline duplicate dates
tl = os.path.join(ROOT, 'docs', 'timeline.md')
if os.path.exists(tl):
    rows = re.findall(r'^\|\s*\*{0,2}([^|*]+?)\*{0,2}\s*\|', open(tl, encoding='utf-8').read(), re.M)
    cnt = collections.Counter(r.strip() for r in rows if re.match(r'^\d{4}', r.strip()))
    for k, v in cnt.items():
        if v > 1:
            warns.append('timeline.md: date "%s" appears %d times (check intended)' % (k, v))

print('PROBLEMS: %d' % len(problems))
for p in problems:
    print('  !!', p)
print('WARNINGS: %d' % len(warns))
for w in warns[:40]:
    print('  ..', w)
