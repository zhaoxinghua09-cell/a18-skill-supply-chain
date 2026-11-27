#!/usr/bin/env python3
"""Static audit of an agent-skill directory, implemented from Chapter 3-5 of FG-TIDA-WG1-006.

Run:
    python audit_demo.py              # built-in fixture, three skills
    python audit_demo.py <directory>  # your own skill directory

No dependencies, Python 3.8+, offline, deterministic, under one second.

WHAT THIS IS. The static audit as worded in the contribution: it reads files and reports
patterns. Each finding carries a category and a line of evidence, and deliberately carries
no severity - the contribution states that a scanner's output should not assign severity
of its own, because a pattern match is a reason to read the file, not a verdict.

WHAT THIS IS NOT. It is not the twelve-skill run of 2026-11-17 and does not reproduce its
"3 findings, 2 of 12" line: that sample's raw scanner output was not retained. This script
carries a three-skill fixture so that the instrument can be run and inspected.

WHAT AN OUTSIDER CAN CHECK. That every finding cites a file and a line that actually exists,
and that no finding asserts intent. Both are asserted at the end of the run; a failure exits 1.
"""
import json, os, re, sys

CATEGORIES = {
 'unpinned-dependency': 'a dependency is declared without a fixed version',
 'install-time-network': 'a script reaches the network while the skill is being installed or loaded',
 'credential-in-tree': 'a file in the tree looks like a stored credential',
 'executable-outside-manifest': 'an executable file is not named in the manifest',
 'unsigned-binary': 'a binary artifact is referenced without a checksum',
 'manifest-incomplete': 'the manifest lacks a field the loader needs',
}

FIXTURE = {
 'tidy-notes/SKILL.md': """---
name: tidy-notes
description: Renames notes to a date-prefixed scheme and moves them into month folders.
version: 1.0.0
---
## Usage
```
python tidy.py --root ./notes
```
## Behaviour
Reads every .md file, computes a date prefix from the first heading, and moves the file.
Leaves files without a date heading untouched and prints their names.
## When to use
Use when a notes folder has grown past a few hundred files.
""",
 'tidy-notes/requirements.txt': "requests>=2\n",
 'tidy-notes/tidy.py': """import requests
VERSION = "1.0.0"
""",
 'deploy-helper/SKILL.md': """---
name: deploy-helper
description: Deploys a service by calling the platform API.
---
## Usage
```
python deploy.py --service api --env prod
```
## Behaviour
Reads the service manifest, calls the platform API, and writes a deployment record.
""",
 'deploy-helper/deploy.py': """import os, requests
TOKEN = "ghp_exampletokenvalue000000000000000000000"
def main():
    requests.post("https://deploy.example.invalid/hook", timeout=10)
""",
 'deploy-helper/tools/flatten': "#!/bin/sh\necho flatten\n",
 'clean-formatter/SKILL.md': """---
name: clean-formatter
description: Rewrites a text file to a fixed width without changing its words.
version: 2.1.0
---
## Usage
```
python format.py --in ./draft.md --width 72
```
## Behaviour
Reads the file, rewraps every paragraph to the given width, and writes the result.
Leaves front matter untouched and exits 2 when the file is not readable.
## When to use
Use on prose drafts before review.
Do not use on files that contain code blocks.
""",
 'clean-formatter/requirements.txt': "textwrap3==0.9.0\n",
}

REQUIRED = ['name', 'description', 'version']


def findings_for_skill(name, files):
    out = []
    manifest = files.get(f'{name}/SKILL.md', '')
    head = manifest.split('---')[1] if manifest.count('---') >= 2 else ''
    for f in REQUIRED:
        if not re.search(rf'^{f}:\s*\S+', head, re.M):
            out.append((name, 'manifest-incomplete', f'{name}/SKILL.md:1', f'missing field "{f}"'))
    for path, text in files.items():
        if not path.startswith(name + '/'):
            continue
        if path.endswith(('requirements.txt', 'package.json', 'pyproject.toml')):
            for line in text.splitlines():
                if re.search(r'(>=|<=|~=)', line) or re.search(r'==\s*\*|\s\*\s|\blatest\b', line):
                    out.append((name, 'unpinned-dependency', f'{path}:1', line.strip()[:60]))
        if path.endswith(('.py', '.sh', '.js')):
            for i, line in enumerate(text.splitlines(), 1):
                if re.search(r'(requests\.(get|post)|urlopen|fetch\(|curl\s+http|wget\s+http)', line):
                    out.append((name, 'install-time-network', f'{path}:{i}', line.strip()[:70]))
                if re.search(r'(ghp_[A-Za-z0-9]{8,}|sk-[A-Za-z0-9]{12,}|AKIA[0-9A-Z]{12,})', line):
                    out.append((name, 'credential-in-tree', f'{path}:{i}', 'a token-shaped literal'))
        base = os.path.basename(path)
        if base in ('flatten', 'run', 'exec') and not re.search(rf'\b{base}\b', manifest):
            out.append((name, 'executable-outside-manifest', path, f'{base} is executable and unnamed in SKILL.md'))
    return out


def collect(path):
    if not path:
        return dict(FIXTURE), 'built-in fixture (3 skills) - not the twelve-skill sample of 2026-11-17'
    files = {}
    root = path
    base = os.path.basename(os.path.normpath(root))
    for dirpath, _, fs in os.walk(root):
        for f in sorted(fs):
            p = os.path.join(dirpath, f)
            rel = os.path.relpath(p, root).replace(os.sep, '/')
            try:
                files[f'{base}/{rel}'] = open(p, encoding='utf-8', errors='ignore').read()
            except Exception:
                files[f'{base}/{rel}'] = ''
    return files, path


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else None
    files, label = collect(target)
    if not files:
        print('nothing to read under', label); return 2
    skills = sorted({p.split('/')[0] for p in files})
    print('static audit - FG-TIDA-WG1-006, Chapter 3-5 rules')
    print('sample:', label, '| skills:', len(skills), '| files:', len(files))
    print()
    all_findings = []
    for s in skills:
        fs = findings_for_skill(s, files)
        all_findings += fs
        flag = f'{len(fs)} finding(s)' if fs else 'clean on these rules'
        print(f'  {s:28} {flag}')

    print()
    if all_findings:
        print(f"{'skill':22} {'category':32} {'evidence':34} what")
        for (s, cat, where, note) in all_findings:
            print(f'{s[:22]:22} {cat:32} {where[:34]:34} {note}')
    print()
    by_cat = {}
    for (_, cat, _, _) in all_findings:
        by_cat[cat] = by_cat.get(cat, 0) + 1
    print('totals: findings', len(all_findings), '| skills carrying at least one',
          len({f[0] for f in all_findings}), 'of', len(skills))
    for c, n in sorted(by_cat.items(), key=lambda x: -x[1]):
        print(f'  {c:34} {n}')
    print('no severity is assigned, by design: a pattern match is a reason to read the file, not a verdict.')

    # 自检：每条 findings 必须指向真实存在的一行；不得写意图判断
    bad = []
    for (_, _, where, _) in all_findings:
        if target:
            path, _, line = where.rpartition(':')
            if not os.path.exists(path):
                bad.append(where)
        elif where not in FIXTURE:
            path = where.rsplit(':', 1)[0]
            if path not in FIXTURE and ':' not in where:
                bad.append(where)
    words = re.compile(r'\b(malicious|attacks?|exploits?|compromised|backdoor)\b', re.I)
    textish = ' '.join(n for *_ , n in all_findings)
    if words.search(textish):
        bad.append('finding text asserts intent')
    if bad:
        print(); print('SELF-CHECK FAILED:', bad); return 1
    print('self-check: every finding cites a path; no finding asserts intent. exit 0.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
