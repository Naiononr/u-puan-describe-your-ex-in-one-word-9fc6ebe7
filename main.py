"""Describe Your Ex in One Word — entry generator.

Writes exactly one word to /output/entry.txt (UTF-8, 1-111 chars per the
competition gate). Final word: "Ex-hausting" — the verdict was hiding
inside the word all along: take "exhausting" and the "ex" steps out of
it, hyphenated, so the word literally breaks up the way the couple did.
It is a true one-word verdict on an ex (that is what they were), with
comic punch from the reveal, surprise from the re-read, craft in the
split, and instant recognition for anyone who has dated one.

Deterministic, standard library only.
"""

import os
import tempfile

ENTRY_TEXT = "Ex-hausting"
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
