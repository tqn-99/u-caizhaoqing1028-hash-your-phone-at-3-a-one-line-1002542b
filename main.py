"""Your Phone at 3%: one-line comedy entry.

Writes the single entry sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

ENTRY = (
    "I'm at 3%, still powering your laptop's hotspot through 214 "
    "spreadsheet rows, so I'm not dying; I'm being executed by accounting."
)


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    # Grader runs this read-only; output goes to MAKEFUN_OUTPUT_DIR.
    main()
