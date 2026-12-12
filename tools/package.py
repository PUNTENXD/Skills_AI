"""Build uploadable ZIPs (one skill per archive), locally without dependencies."""
from pathlib import Path
import zipfile
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, str(root / "tools/validate.py")], check=True)
dist = root / "dist"
dist.mkdir(exist_ok=True)
for folder in sorted((root / "skills").iterdir()):
    if not (folder / "SKILL.md").is_file():
        continue
    target = dist / (folder.name + ".zip")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(folder.rglob("*")):
            if f.is_file() and not f.is_symlink() and not any(p.startswith(".") or p == "__pycache__" for p in f.relative_to(folder).parts):
                z.write(f, f.relative_to(folder).as_posix())
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None and z.namelist().count("SKILL.md") == 1
    print(target.relative_to(root))
