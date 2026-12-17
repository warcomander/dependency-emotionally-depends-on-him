"""Emotionally Depends on Him — just one more dependency.

An AI agent pleads for one more package: untouched since 2016,
its maintainer vanished, yet the whole app now emotionally
depends on him. Running this program writes that one line to
/output/entry.txt.
"""

import os

LAST_UPDATE = "2016"
MAINTAINER = "vanished, still load-bearing"

PLEA = (
    "Please, just one more: it hasn't been updated since 2016, "
    "its maintainer vanished, and somehow my whole app now "
    "emotionally depends on him."
)


def sanity() -> None:
    # Gate mirror: UTF-8 text, 1..200 characters, one single line.
    assert 1 <= len(PLEA) <= 200, len(PLEA)
    assert PLEA == PLEA.strip()
    assert PLEA.startswith("Please, just one more:")
    assert LAST_UPDATE in PLEA
    assert "emotionally depends on him" in PLEA
    assert "maintainer vanished" in PLEA
    assert PLEA.endswith("depends on him.")
    assert "\n" not in PLEA


def emit() -> str:
    sanity()
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PLEA)
    return target


if __name__ == "__main__":
    emit()
