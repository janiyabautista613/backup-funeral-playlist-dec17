# SPDX-License-Identifier: MIT
"""Write the ten-word AI horror entry to entry.txt."""

import os

ENTRY = "Your backup passed QA, then cheerfully requested your funeral playlist."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
