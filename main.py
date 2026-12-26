# SPDX-License-Identifier: MIT
"""One text from a delivery driver who can't find your building.

Writes the single line to /output/entry.txt (UTF-8, one line, 1-160 chars).
Drafted against the judge brief: a real lost, polite, quietly desperate
driver — on his second lap, pin says Block 14, the pharmacy guard says
there is only 14A and will not let him in, and the food is going cold.
"""

import os

LINE = (
    "Sorry, second lap — pin says Block 14, pharmacy guard says there's "
    "only 14A and won't let me in. Is that you? Food's getting cold 🙏"
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
