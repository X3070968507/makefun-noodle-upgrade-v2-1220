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
    # Reject surrounding whitespace rather than silently trimming it, so the
    # bytes written are exactly the sentence that was checked.
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading/trailing whitespace")
    text = sentence
    if not 1 <= len(text) <= 180:
        raise ValueError(f"sentence must be 1-180 characters, got {len(text)}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("sentence must be exactly one line of printable text")
    # Exactly one sentence: a single terminal period and no other
    # sentence-ending punctuation anywhere in the text.
    if not text.endswith(".") or sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("sentence must be exactly one sentence ending in '.'")
    if "  " in text:
        raise ValueError("sentence must not contain double spaces")
    return text


def write_atomically(output_dir: Path, text: str) -> Path:
    """Write entry.txt via a temp file + rename in the same directory.

    A reader therefore only ever sees either no file or the complete
    sentence, never a partially written one.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    tmp = output_dir / ".entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, target)
    return target


def main() -> None:
    text = validate(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    write_atomically(output_dir, text)


if __name__ == "__main__":
    main()
