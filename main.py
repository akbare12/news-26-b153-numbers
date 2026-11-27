# main.py -- news-image-20261126 entry for account b153 (layout V149)
# Stdlib-only copier: the image is rendered at build time by gen.py (PIL)
# and committed as entry.png; this program only copies it to the output
# directory the grader provides. No third-party imports (grader is stdlib-only).
# The destination is $MAKEFUN_OUTPUT_DIR/entry.png, falling back to out/.
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")
MAX_BYTES = 1048576


def main():
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    # makedirs is a no-op when the output directory already exists
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
