"""make.fun entry: Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about a phone dying at 1% battery to /output/entry.txt.
"""

import os

ENTRY = "At 1% my phone typed its own eulogy, sent half a goodbye text, and died like it had somewhere better to be."

LIMIT = 140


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
