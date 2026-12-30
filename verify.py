from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent / "docs"
files = {}
for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
    digest, name = line.split("  ", 1)
    path = (root / name).resolve()
    if not path.is_relative_to(root.resolve()) or path in files:
        raise SystemExit(f"Invalid entry: {name}")
    files[path] = digest
if not all(root / name in files for name in ("index.html", "aquarium.html", "sources.html")):
    raise SystemExit("Incomplete manifest")
bad = [str(p) for p, h in files.items() if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != h]
if bad:
    raise SystemExit("Missing or modified files: " + ", ".join(bad))
print(f"OK: {len(files)} files")
