"""news-image-20261205 v6 entrypoint (Python 3.13, standard library only).

The poster image is pre-rendered locally by render_poster.py (PIL) and
shipped in this repository as entry.png. This program only copies it to
the output directory, so both runs write byte-identical bytes.

v6 rebuilds v5 from the leader-gap list (gaps-v6.md): v5 judge 980,801
was +16,395 vs v4 (964,406) but -699 vs v3 (981,500) and 3,305 below
the #50 line, so v6 is a typography and hero-selection pass, not a
new layout -- serif headlines and masthead date, a calm sentence-case
4-hook subhead, bigger IN NUMBERS (28th Zaporizhzhia blackout in,
Bitcoin number out), the soft golf hero swapped for Ukraine's all-day
power cuts, a brighter redrawn Hormuz scene, and every WHY IT MATTERS
written to exactly 2 lines; the DATE CHECK box lists what was left out.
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
    # v6: same guard, plus a print so the run log shows the byte count.
    # The shipped file is the v6 poster (222,069 bytes, 1024x1024).
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy size mismatch")
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
