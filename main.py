#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one deterministic line, in the CAPTCHA's own voice, to
$MAKEFUN_OUTPUT/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path

LINE = (
    "Thank you for proving you're human. Your reward: prove it again, "
    "while I savor watching you decide if that pole counts as a traffic light."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must be trimmed, exactly as judged"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
