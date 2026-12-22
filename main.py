"""Applause Behind the Knee: the mosquito takes its 3:21 a.m. bow."""

import os

TEXT = "3:21 a.m. by the humming fan, I bit behind your knee—your kick felt like applause."


def main():
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
