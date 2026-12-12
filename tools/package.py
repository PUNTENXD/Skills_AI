"""Create deterministic, text-only native skill ZIPs; DOCX templates stay separate."""
from pathlib import Path
import hashlib
import json
import os
import tempfile
import zipfile
from validate import ROOT, main as validate, validate_skill


def pack(folder, target):
    version, files = validate_skill(folder)
    fd, name = tempfile.mkstemp(dir=target.parent, prefix='.pack-')
    os.close(fd)
    temp = Path(name)
    try:
        with zipfile.ZipFile(temp, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for path in files:
                entry = zipfile.ZipInfo(path.relative_to(folder).as_posix(), (1980,1,1,0,0,0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                z.writestr(entry, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        with zipfile.ZipFile(temp) as z:
            if z.testzip() or z.namelist().count('SKILL.md') != 1:
                raise ValueError('invalid output archive')
        digest = hashlib.sha256(temp.read_bytes()).hexdigest()
        os.replace(temp, target)
        return {'file': target.name, 'version': version, 'sha256': digest, 'bytes': target.stat().st_size}
    finally:
        temp.unlink(missing_ok=True)


def main(root=ROOT):
    if validate(root):
        return 1
    dist = root / 'dist'
    if dist.is_symlink():
        raise ValueError('dist must not be a symlink')
    dist.mkdir(exist_ok=True)
    folders = sorted((root / 'skills').iterdir())
    expected = {folder.name + '.zip' for folder in folders}
    stale = sorted(p.name for p in dist.glob('*.zip') if p.name not in expected)
    if stale:
        print('FAIL: move stale archives out of dist before packaging: ' + ', '.join(stale))
        return 1
    records = []
    for folder in folders:
        record = pack(folder, dist / (folder.name + '.zip'))
        records.append(record)
        print(record['file'], record['sha256'])
    fd, name = tempfile.mkstemp(dir=dist, prefix='.manifest-')
    with os.fdopen(fd, 'w', encoding='utf-8') as out:
        json.dump(records, out, indent=2, sort_keys=True)
        out.write('\n')
    os.replace(name, dist / 'manifest.json')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
