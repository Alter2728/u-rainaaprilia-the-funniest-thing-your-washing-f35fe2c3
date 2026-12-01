"""Write the washing machine's one line to entry.txt."""

import os

LINE = "I have read every care label in this house and I would like to report that 'delicate' is a lie your gym socks tell me at 1400rpm."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
