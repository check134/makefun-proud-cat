"""Proud Cat, Obvious Crime Scene — wordless picture entry.

Copies the bundled entry.jpg byte for byte to /output/entry.png,
falling back to ./entry.png when /output is not writable.
"""

import shutil
import sys
from pathlib import Path


def copy_verified(src: Path, dst: Path) -> None:
    """Copy src to dst and verify the result has the same size."""
    shutil.copyfile(src, dst)
    if dst.stat().st_size != src.stat().st_size:
        dst.unlink(missing_ok=True)
        raise OSError(f"size mismatch copying to {dst}")


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.jpg"
    if not src.is_file():
        print(f"missing source image: {src}", file=sys.stderr)
        return 1
    primary = Path("/output/entry.png")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        copy_verified(src, primary)
    except OSError:
        primary.unlink(missing_ok=True)
        copy_verified(src, Path.cwd() / "entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
