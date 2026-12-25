#!/usr/bin/env python3
"""Empty mug refill text entry for make.fun (stdlib only)."""
import os
import pathlib

TEXT = "3:02 PM. I'm empty, and your 4 PM self is already drafting 'per my last email.' Refill me now — it's cheaper than therapy."
LIMIT = 158


def main() -> None:
    assert len(TEXT) < 159, f"{len(TEXT)} chars is not under 159"
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
