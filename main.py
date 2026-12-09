"""make.fun entry: Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices -- to /output/entry.txt.
"""

import os

ENTRY = "He sold his best years to a job, his money to rent, his evenings to a woman who stole my chair \u2014 and still asks why my review of his life is a single slow blink."

LIMIT = 199


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
