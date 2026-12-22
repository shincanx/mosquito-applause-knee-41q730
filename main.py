"""Applause Behind the Knee: the mosquito takes its bow."""

import os
from pathlib import Path

MOSQUITO_LINE = (
    "3:21 a.m. by the humming fan, I bit behind your knee"
    "—your kick felt like applause."
)
FALLBACK_DIR = "/output"


def output_directory():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_DIR))


def main():
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(MOSQUITO_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
