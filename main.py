"""make.fun The Pillow's Alibi entry: writes /output/entry.txt."""

import os
from pathlib import Path

SAYING = (
    'I heard the alarm. I also heard you say "five more minutes." '
    "Unlike the alarm, I listen to you."
)


def target_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not chosen:
        chosen = "/output" if Path("/output").is_dir() else str(Path(__file__).with_name("output"))
    return Path(chosen)


def render() -> str:
    """Return the exact UTF-8 text the grader expects."""
    return SAYING + "\n"


if __name__ == "__main__":
    out = target_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(render(), encoding="utf-8", newline="\n")
