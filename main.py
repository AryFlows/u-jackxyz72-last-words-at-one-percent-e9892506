"""Last Words at One Percent — entry writer.

Writes the phone battery's dying line to entry.txt in the output dir.
"""

import os

LINE = "You had 99 percent to say goodbye. You spent it on a video of a raccoon washing grapes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
