#!/usr/bin/env python3
"""Entry for make.fun "Friday 5 PM Hotfix".

Writes one line, at most 100 characters: the git commit message
for a Friday 5 PM production hotfix, to /output/entry.txt.
"""

import os

COMMIT = "hotfix: revert Friday deploy, checkout is back"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(COMMIT)


if __name__ == "__main__":
    main()
