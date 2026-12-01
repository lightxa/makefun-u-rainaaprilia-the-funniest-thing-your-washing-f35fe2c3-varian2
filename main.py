"""The funniest thing a washing machine would say.

Writes one short first-person line from the machine to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The line is a fixed, deterministic string: no randomness, no network,
no input. Stdlib only.
"""

import os

# --- The entry, in two beats -------------------------------------------
# Beat 1, the hostage: the machine holds the owner's favourite hoodie
# and one red sock inside the drum.
HOSTAGE = "I have your favourite hoodie and one red sock."
# Beat 2, the demand: say "please" before the rinse, or everything
# in the drum comes out pink.
DEMAND = "Say please, or everything in this drum comes out pink."

# The entry: the machine as a hostage negotiator. Every prop (hoodie,
# red sock, drum, pink rinse) lives inside the machine, the voice is
# menacing and smug from the first word, and the turn lands in the
# second sentence. Deliberately different from variant 1's
# sock-elopement wedding: different grievance, different structure,
# different image.
ENTRY = HOSTAGE + " " + DEMAND


def build_entry() -> str:
    """Return the entry line, assembled from its two beats.

    The assembled line is the judged entry, word for word:
    the hostage beat, one space, then the demand beat.
    """
    return ENTRY


def validate_entry(text: str) -> None:
    """Check *text* against the competition gate.

    The gate needs UTF-8 text of 1 to 280 characters that is not
    only white space. Anything else is refused before writing.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")


def write_entry(path: str, text: str) -> None:
    """Write *text* to *path* as UTF-8, with no trailing newline."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    """Validate the entry, then write it to <output dir>/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    validate_entry(text)
    write_entry(path, text)


if __name__ == "__main__":
    main()
