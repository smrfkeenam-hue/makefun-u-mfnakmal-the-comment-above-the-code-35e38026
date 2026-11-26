"""Entry for make.fun: The Comment Above the Code.

Writes one funny, painfully honest line, as if it were the comment a
developer left above fragile production code, to /output/entry.txt.
"""

import os

ENTRY = "This function works because of a bug in the compiler. If the compiler is ever fixed, we are all unemployed."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
