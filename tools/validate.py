"""Read-only structural checks for this library; no network, no third-party modules."""
from pathlib import Path
import re, sys, zipfile
root = Path(__file__).resolve().parents[1]
errors = []
folders = sorted((root / 'skills').iterdir())
for folder in folders:
    f = folder / 'SKILL.md'
    if not f.is_file(): errors.append(f'{folder.name}: missing SKILL.md'); continue
    s = f.read_text(encoding='utf-8')
    m = re.match(r'---\nname: ([a-z0-9-]+)\ndescription: >-\n  ([^\n]+)\nmetadata:\n  version: "1.0.0"\n---\n', s)
    if not m: errors.append(f'{f}: invalid package frontmatter'); continue
    name, desc = m.groups()
    if name != folder.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64: errors.append(f'{f}: invalid name')
    if not 1 <= len(desc) <= 1024: errors.append(f'{f}: invalid description')
    if len(s.splitlines()) > 500: errors.append(f'{f}: exceeds recommended body length')
    for rel in re.findall(r'`((?:references|assets)/[^`]+)`', s):
        if not (folder / rel).is_file(): errors.append(f'{f}: missing {rel}')
    for doc in folder.rglob('*.docx'):
        with zipfile.ZipFile(doc) as z:
            if z.testzip() or 'word/document.xml' not in z.namelist(): errors.append(f'{doc}: invalid DOCX')
    print(f'{name}: checked')
if len(folders) != 6: errors.append('expected six skill folders')
for err in errors: print('FAIL:', err)
print(f'{len(folders)} skills checked; {len(errors)} structural errors')
sys.exit(bool(errors))
