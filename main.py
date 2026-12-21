"""What the Fridge Grumbles at 2 AM — make.fun entry.

The fridge is not complaining about the cold; it is guarding the
wedding-cake top tier it froze for Maya's anniversary tomorrow.
The grumble ends on the action that keeps the secret: door shut.
"""

import os
from pathlib import Path

ENTRY = (
    "Maya, I froze your wedding-cake top tier at 2 AM "
    "— anniversary tomorrow, door shut."
)

MAX_CHARS = 139
# Open one-liner band: roughly 50-70% of the cap.
MIN_BAND = 70
MAX_BAND = 97
REQUIRED_BEATS = (
    "wedding-cake top tier",
    "2 AM",
    "anniversary tomorrow",
)


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry) == 83, f"expected 83 chars, got {len(entry)}"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars over {MAX_CHARS}"
    assert MIN_BAND <= len(entry) <= MAX_BAND, (
        f"{len(entry)} chars outside {MIN_BAND}-{MAX_BAND} band"
    )
    assert entry.startswith("Maya,"), "named human must open the line"
    for beat in REQUIRED_BEATS:
        assert beat in entry, f"missing beat: {beat!r}"
    # The fridge speaks in first person and ends on its own action,
    # never on an abstract summary.
    assert " I froze " in entry, "fridge must own the freezing"
    assert entry.endswith("door shut."), "ending beat changed"
    # The complaint stays in the fridge's own voice: it froze the cake,
    # it guards the anniversary, and it closes its own door. No narrator
    # explains the joke after the final action lands.
    assert "your wedding-cake" in entry, "cake must stay Maya's"
    assert entry.count("—") == 1, "one turn, one dash"


def main() -> None:
    check(ENTRY)
    repo_entry = Path(__file__).with_name("entry.txt")
    if repo_entry.exists():
        on_disk = repo_entry.read_text(encoding="utf-8").rstrip("\n")
        assert on_disk == ENTRY, "entry.txt does not match ENTRY"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
