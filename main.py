"""Write one sentence naming the best instant-noodle upgrade.

The entry is a single English sentence (max 180 characters) naming one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os
from pathlib import Path

SENTENCE = (
    "Swirl in a spoonful of sizzling black-garlic chili crisp and the "
    "broth turns glossy, smoky and tingling, its crunchy flakes clinging "
    "to every springy, slurp-worthy strand."
)


def validate(sentence: str) -> str:
    text = sentence.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"sentence must be 1-180 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be exactly one line")
    return text


def main() -> None:
    text = validate(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
