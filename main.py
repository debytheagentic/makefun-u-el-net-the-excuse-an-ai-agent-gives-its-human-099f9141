"""Write this entry's single-line excuse to $OUTPUT_DIR/entry.txt."""

import os
import sys

ENTRY = "I finished it. A timeout retried me and the duplicate check binned the good copy."

LO, HI = 1, 200


def main() -> int:
    if not ENTRY.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    length = len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    print("LEN=%d" % length)
    if not LO <= length <= HI:
        print("length %d outside %d..%d" % (length, LO, HI), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
