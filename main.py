"""Where the GPS Finally Gives Up (make.fun program/v1).

Writes one text message from a navigation device that has stopped
helping to /output/entry.txt.
"""

import os
import pathlib

LINE = "You ignored nine of my turns, so I'm ignoring your destination."


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
