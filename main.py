#!/usr/bin/env python3
"""Text From Dad: the reply a dad fires back at his kid.

Two dad reflexes collide in one message. First the flashlight duty
every kid gets drafted into, complete with the instant correction
that the light is pointed wrong. Then, without pausing, the
thermostat investigation, because a dad can sense a changed setting
from two rooms away. The bluntness is the humor: no greeting, no
context, just orders and an accusation.
"""

import os
from pathlib import Path

LINE = (
    "Come hold this flashlight. No, not like that. "
    "And who touched the thermostat?"
)


def check(line: str) -> None:
    """Hold the line to the gate: one line, 1 to 160 characters."""
    assert 1 <= len(line) <= 160, len(line)
    assert line.strip() == line and "\n" not in line
    assert "flashlight" in line and "thermostat" in line
    assert line.endswith("?")  # the accusation lands last
    assert "not like that" in line  # the correction every kid hears


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
