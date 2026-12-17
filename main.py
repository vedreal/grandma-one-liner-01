"""Grandma's Funniest One-Liner: write the entry line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Honey, I told three church widows you're single. "
    "Expect casseroles and proposals. You're welcome. Love, Grandma"
)


def write_entry(path=Path("/output/entry.txt")):
    # Gate self-check: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
