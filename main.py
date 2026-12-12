"""One loading screen tip for surviving everyday adult life.

The program writes a single sentence to /output/entry.txt, where the
competition gate reads it (1 to 160 characters, at most 25 words).
"""

import os

TIP = (
    "Tip: Calls with your mother have no skip button; "
    "mash 'mm-hm' to advance the dialogue."
)


def main() -> None:
    # Stay inside the gate: one sentence, <= 25 words, <= 160 characters.
    assert len(TIP) <= 160
    assert len(TIP.split()) <= 25
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
