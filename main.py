# SPDX-License-Identifier: MIT
"""One text from a delivery driver who can't find your building.

Writes the single line to /output/entry.txt (UTF-8, one line, 1-160 chars).
Drafted against the judge brief: a real lost, polite, quietly desperate
driver — circled twice, pin says Block 14, the guard at the pharmacy gate
says only 14A, a pleading please-reply, and the food going cold.
"""

import os

LINE = (
    "Sorry, I've circled twice — pin says Block 14, guard at the pharmacy "
    "gate says only 14A. Is that yours? Please reply, food's getting cold 🙏"
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
