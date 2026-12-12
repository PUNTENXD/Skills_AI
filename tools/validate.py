"""Validate the deliberately narrow, dependency-free Skills_AI authoring profile."""
from pathlib import Path
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
FRONT = re.compile(r'---\nname: ([a-z0-9-]+)\ndescription: >-\n((?:  [^\n]+\n)+)metadata:\n  version: "([0-9]+\.[0-9]+\.[0-9]+)"\n---\n')
REF = re.compile(r'`((?:references|assets)/[^`]+)`')
EXTENSIONS = {'.md', '.txt', '.csv', '.json'}
SECRET = re.compile(r'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|\b(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_\-]{20,}')
MAX_FILE = 1024 * 1024
MAX_TOTAL = 5 * MAX_FILE
MAX_FILES = 50
REQUIRED = {'agentic-architect','agentic-builder','agentic-safety-auditor','context-analyst','harvard-academic-writer','harvard-citation-auditor'}


def skill_files(folder):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError('skill must be a real directory')
    result = []
    for path in sorted(folder.rglob('*')):
        rel = path.relative_to(folder)
        if path.is_symlink() or any(part.startswith('.') or part == '__pycache__' for part in rel.parts):
            raise ValueError(f'unsafe path: {rel}')
        if not all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', part) for part in rel.parts):
            raise ValueError(f'nonportable path: {rel}')
        if path.is_dir():
            if rel.parts[0] not in {'assets','references'}:
                raise ValueError(f'unsupported directory: {rel}')
            continue
        if not path.is_file() or path.suffix not in EXTENSIONS or (rel.name == 'SKILL.md' and len(rel.parts) != 1):
            raise ValueError(f'unsupported file: {rel}')
        if len(rel.parts) == 1 and rel.name != 'SKILL.md':
            raise ValueError(f'unexpected root file: {rel}')
        if path.stat().st_size > MAX_FILE:
            raise ValueError(f'file too large: {rel}')
        content = path.read_text(encoding='utf-8')
        if '\x00' in content or SECRET.search(content):
            raise ValueError(f'potential secret or binary: {rel}')
        result.append(path)
    if len(result) > MAX_FILES or sum(p.stat().st_size for p in result) > MAX_TOTAL:
        raise ValueError('skill exceeds conservative package limits')
    if folder / 'SKILL.md' not in result:
        raise ValueError('missing SKILL.md')
    return result


def validate_skill(folder):
    files = skill_files(folder)
    text = (folder / 'SKILL.md').read_text(encoding='utf-8')
    match = FRONT.match(text)
    if not match:
        raise ValueError('invalid frontmatter for repository profile')
    name, description, version = match.groups()
    if name != folder.name or not NAME.fullmatch(name) or len(name) > 64:
        raise ValueError('invalid name or folder mismatch')
    if not 1 <= len(' '.join(description.split())) <= 1024:
        raise ValueError('invalid description length')
    body = text[match.end():]
    if not body.strip() or len(body.splitlines()) > 500 or len(body) > 30000:
        raise ValueError('empty or oversized body')
    known = {p.relative_to(folder).as_posix() for p in files}
    for ref in REF.findall(body):
        if ref not in known:
            raise ValueError(f'missing or unsafe local reference: {ref}')
    return version, files


def validate_docx(path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_TOTAL:
        raise ValueError('invalid template path or size')
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or sum(i.file_size for i in z.infolist()) > 20 * MAX_FILE:
            raise ValueError('duplicate or oversized DOCX parts')
        for n in names:
            if n.startswith('/') or '\\' in n or '..' in n.split('/') or 'vbaProject' in n or '/embeddings/' in n:
                raise ValueError('unsafe DOCX part')
            if n.endswith(('.xml','.rels')):
                node = ET.fromstring(z.read(n))
                if n.endswith('.rels') and any(e.get('TargetMode') == 'External' for e in node):
                    raise ValueError('external DOCX relationship')
        if not {'[Content_Types].xml','_rels/.rels','word/document.xml','word/styles.xml'} <= set(names) or z.testzip():
            raise ValueError('invalid DOCX container')


def main(root=ROOT):
    errors = []
    skills = root / 'skills'
    if skills.is_symlink() or not skills.is_dir():
        print('FAIL: skills must be a real directory')
        return 1
    folders = sorted(skills.iterdir())
    for name in sorted(REQUIRED - {f.name for f in folders}):
        errors.append(f'missing required skill: {name}')
    for folder in folders:
        try:
            version, files = validate_skill(folder)
            print(f'{folder.name}: {version}, {len(files)} files')
        except (ValueError, OSError, UnicodeError) as exc:
            errors.append(f'{folder.name}: {exc}')
    if (root / 'templates').is_symlink():
        print('FAIL: templates must not be a symlink')
        return 1
    for name in ('makalah','journal','report'):
        try:
            validate_docx(root / 'templates' / (name + '.docx'))
        except (ValueError, OSError, zipfile.BadZipFile, ET.ParseError, RuntimeError) as exc:
            errors.append(f'{name}.docx: {exc}')
    for error in errors:
        print('FAIL:', error)
    print(f'{len(folders)} skills checked; {len(errors)} structural errors')
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
