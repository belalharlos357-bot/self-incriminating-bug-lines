"""Self-Incriminating Bug Lines: write the one-line entry to /output/entry.txt."""

import os

ENTRY = "Email app sent my boss a message calling him a bald goblin while I was sleep-typing at 3 AM"


def main() -> None:
    # 参赛要求：单行、1-200 字符、UTF-8 非空白，写出前先自检。
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # 只写一行正文加结尾换行，不带多余空白。
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY.strip() + "\n")


if __name__ == "__main__":
    main()
