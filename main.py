"""The Honest Excuse.

Prints the line and writes it to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = "Sorry it's late — I spent Monday polishing the parts you can see and only met the actual problem on Thursday."


def main() -> None:
    print(LINE)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
