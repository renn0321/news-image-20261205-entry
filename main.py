"""news-image-20261205 v2 entrypoint (Python 3.13, standard library only).

The poster image is pre-rendered and shipped in this repository as
entry.png. This program only copies it to the output directory, so both
runs write byte-identical bytes.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    # Guard the byte-identical rule: the copy must match the shipped file.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
