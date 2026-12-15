"""Recover the editable campus model from the numbered, checksummed volumes."""
from pathlib import Path
from hashlib import sha256
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "NEU-Hunnan.blend"
DIGEST = "c4da11c0c7ae892068db81826d0b17738d7eb8390400e2e9c17161c8e250b528"


def restore():
    if TARGET.exists():
        raise SystemExit(f"{TARGET.name} already exists. Rename it first to protect your edits.")
    manifest = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    sums = {line.split()[1]: line.split()[0] for line in manifest}
    full = sha256()
    with NamedTemporaryFile(dir=ROOT, suffix=".partial", delete=False) as f:
        temp = Path(f.name)
    try:
        with temp.open("wb") as dst:
            for number in range(1, 19):
                part = ROOT / f"{TARGET.name}.{number:03d}"
                digest = sha256()
                with part.open("rb") as src:
                    for block in iter(lambda: src.read(1024*1024), b""):
                        digest.update(block)
                        full.update(block)
                        dst.write(block)
                if digest.hexdigest() != sums.get(part.name):
                    raise SystemExit(f"Damaged file: {part.name}")
        if full.hexdigest() != DIGEST:
            raise SystemExit("Campus model checksum mismatch")
        if TARGET.exists():
            raise SystemExit("Output now exists. No files overwritten.")
        temp.rename(TARGET)
        print(f"Verified: {TARGET}")
    finally:
        if temp.exists():
            temp.unlink()


if __name__ == "__main__":
    try:
        restore()
    except OSError as error:
        sys.exit(str(error))
