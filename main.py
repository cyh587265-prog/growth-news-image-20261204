"""Copy the Dec 4 2026 news image to the output directory."""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = None
    for cand in (os.path.join(here, "entry.png"),
                 os.path.join(os.getcwd(), "entry.png"),
                 "/bot/entry.png"):
        if os.path.isfile(cand):
            src = cand
            break
    if src is None:
        print("entry.png not found", file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
