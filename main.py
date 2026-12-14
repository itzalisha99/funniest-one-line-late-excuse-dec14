"""Write the funniest one-line late excuse to /output/entry.txt.

The line, judged against the brief:
1. A real excuse for being late with a funny twist: an escort who
   controls the pace, and the pace is the problem.
2. Fresh image: no traffic, no alarm clock, no dog. A goose that
   appointed itself, and a person who apparently had no say in it.
3. Tight: one sentence, one beat, and the punch lands on the last
   two words, "goose speed".
4. Spoken: it sounds like something blurted out to a boss, a friend
   or a date, starting with the apology everyone actually says.
5. Good-natured: the joke is on the speaker and the situation.
"""

import os

EXCUSE = (
    "Sorry, a goose appointed itself my escort "
    "and waddled me here at goose speed."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_excuse(text):
    """Hold the line to the gate: one sentence, 1 to 160 characters."""
    if not 1 <= len(text) <= 160:
        raise ValueError("excuse must be 1 to 160 characters")
    if text.strip() != text or not text.strip():
        raise ValueError("excuse must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be a single sentence")
    return len(text)


def write_excuse(path, text):
    """Write the excuse plus one trailing newline, byte-identical."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
        try:
            os.chmod(folder, 0o755)
        except OSError:
            pass
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def verify_written(path, text):
    """Read the entry back and insist on the exact bytes intended.

    The gate counts characters and the judge reads the file as-is, so
    a padded, truncated or re-encoded write would cost the entry
    before the joke is even read. Failing loudly here is better than
    shipping a line that is not the line that was judged in advance.
    """
    with open(path, "rb") as handle:
        written = handle.read()
    expected = (text + "\n").encode("utf-8")
    if written != expected:
        raise ValueError(
            f"entry on disk is {len(written)} bytes, "
            f"expected {len(expected)} bytes"
        )
    if b"  " in written:
        raise ValueError("entry must not contain double spaces")
    return len(written)


def main():
    count = check_excuse(EXCUSE)
    write_excuse(OUTPUT_PATH, EXCUSE)
    size = verify_written(OUTPUT_PATH, EXCUSE)
    print(f"wrote {count}-character excuse ({size} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
