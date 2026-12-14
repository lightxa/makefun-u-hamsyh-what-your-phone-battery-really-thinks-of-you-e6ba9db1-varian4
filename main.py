"""What your phone battery really thinks of you, in one line.

The battery is a deadpan witness: it spent almost all its charge
watching strangers restock perfect fridges, while its owner's real
fridge tells the truth about their life choices.
"""

import os

ENTRY = (
    "I'm at 3% after 97% spent on strangers restocking fridges; "
    "your real fridge has ketchup and consequences."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1 to 200 characters"
    assert len(text.split()) <= 25, "entry must be 25 words or fewer"
    assert "\n" not in text, "entry must be one line"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
