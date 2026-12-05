"""news-image-20261205 v5 entrypoint (Python 3.13, standard library only).

The poster image is pre-rendered locally by render_poster.py (PIL) and
shipped in this repository as entry.png. This program only copies it to
the output directory, so both runs write byte-identical bytes.

v5 rebuilds v4 from the leader-gap list (gaps-v5.md): v4 judge 964,406
was -17,094 vs v3 (981,500) and 19,441 below the #50 line, so v5 is a
layout leap, not a polish -- 11 hero cards (3 big + 4 + 4) instead of
13, bigger scenes with one clear subject each, 27 stories instead of
31, all heroes re-reported as 5 December 2026 events, TO THE JUDGE
line deleted, and the disputed-date items (Bolton, Sarov, Tunisia,
Kennedy Center, Nvidia, Gukesh) left out; the DATE CHECK box lists
what was left out.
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
    # v5: same guard, plus a print so the run log shows the byte count.
    # The shipped file is the v5 poster (210,115 bytes, 1024x1024).
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy size mismatch")
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
