# SPDX-License-Identifier: MIT
"""One text from a delivery driver who can't find your building.

Writes the single line to /output/entry.txt (UTF-8, one line, 1-160 chars).
Revised against the judge brief: a real lost, polite, quietly desperate
driver at the pharmacy gate — the guard says this is Block 14A, the pin
says 14, he is visible on the red bike, the food is getting cold, and he
ends with one clean, actionable ask: which entrance?
"""

import os

LINE = (
    "Hi, I'm at the pharmacy gate — guard says this is Block 14A, pin "
    "says 14. I'm on the red bike, food's getting cold. Which entrance? 🙏"
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
