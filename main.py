"""Describe Your Ex in One Word — entry generator.

Writes exactly one word to /output/entry.txt (UTF-8, 1-111 chars per the
competition gate). Draft word: a plain, universally recognised verdict
on an ex — the relationship as pure emotional labour.

Deterministic, standard library only.
"""

import os
import tempfile

ENTRY_TEXT = "Exhausting"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
