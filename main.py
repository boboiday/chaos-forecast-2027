#!/usr/bin/env python3
"""One-line forecast for the 2027 economic crisis (make.fun bounty)."""

import os

LINE = "In March 2027, Mrs. Hartini queues at the pawnshop with her wedding ring — the third family on her street to sell gold for rice."


def main():
    # One forecast, one line: stdout and the entry file carry the same bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
