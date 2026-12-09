"""The One-Sentence Debugging Rule entry.

Writes one debugging rule to /output/entry.txt.
The rule targets a specific trap: a green signal that was never
capable of going red, because an error was swallowed or a stale
build reported success for work that never ran. The move is a
negative control -- break one input on purpose and watch the
check fail -- which a developer or coding agent can apply the
same day, and the opening phrase is meant to be recalled
mid-debug: trust no green you cannot turn red.
"""

import os

ENTRY = (
    "Trust no green you cannot turn red: break one input on purpose "
    "and watch the check fail, because swallowed errors and stale "
    "builds report success for work that never ran."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate before anything is written.

    The gate accepts UTF-8 text of 1 to 200 characters, not only
    white space. The brief also asks for a single sentence, so
    reject newlines and any sentence terminator before the final
    full stop; a rule that fails here must never reach the judge.
    """
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    body = entry[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError("entry must be a single sentence")
    # Round-trip through UTF-8 so an unencodable character fails
    # here, on our machine, instead of in the grader's sandbox.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip as UTF-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")
    print(ENTRY)


if __name__ == "__main__":
    main()
