"""His Shadow Does the Heavy Lifting.

Entry for make.fun bounty
u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.
Writes the bundled 1024x1024 wordless illustration to
/output/entry.png (MAKEFUN_OUTPUT_DIR overrides the output
directory for local tests). No network, no dependencies,
Python 3 standard library only.
"""

import os
import shutil
import sys

TITLE = "His Shadow Does the Heavy Lifting"
SLUG = "u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f"


def source_image():
    """The illustration ships beside this program in the repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_png(path):
    """Refuse anything that is not a whole 1024x1024 PNG under 1 MiB."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("bundled image is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    if os.path.getsize(path) > 1024 * 1024:
        raise ValueError("bundled image exceeds the 1 MiB gate")


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    check_png(src)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    try:
        os.chmod(dst, 0o644)
    except PermissionError:
        pass
    print(f"{TITLE} -> {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
