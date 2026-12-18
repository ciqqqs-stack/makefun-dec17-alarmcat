"""Emit the alarm-clock-versus-cat image for the make.fun bounty.

The illustration ships beside this script as entry.png; running the
script copies it into MAKEFUN_OUTPUT_DIR (default /output) so the
platform gate collects exactly the submitted artwork.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    """Copy the bundled entry.png into the configured output folder."""
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"bundled alarm-cat artwork missing: {source}")
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    # Gate: whole PNG, at most 1 MiB (1,048,576 bytes), 1024x1024.
    if not 0 < size <= 1024 * 1024:
        raise ValueError(f"entry.png must be at most 1 MiB, got {size}")
    print(f"wrote {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
