"""Smallest log timing extractor.

Reads log lines (stdin, or the single /input/*.in file when the grader
provides one) and writes the total of the millisecond values that appear
between took= and ms. Lines without a took=...ms field add nothing.
Integer totals print without a decimal point; fractional totals print
trimmed. Python 3.13, standard library only.
Self-test: took=12ms + took=30.5ms over three lines prints 42.5.
"""

import os
import re
import sys


def solve(data: bytes) -> str:
    total = 0.0
    for m in re.finditer(rb"took=([0-9]*\.?[0-9]+)ms", data):
        total += float(m.group(1))
    if total == int(total):
        return str(int(total))
    return ("%f" % total).rstrip("0").rstrip(".")


def main() -> None:
    in_path = out_path = None
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    elif os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        if names:
            in_path = "/input/" + names[0]
            out_path = "/output/" + names[0][:-3] + ".out"
    data = open(in_path, "rb").read() if in_path else sys.stdin.buffer.read()
    text = solve(data) + "\n"
    if out_path:
        os.makedirs("/output", exist_ok=True)
        open(out_path, "w").write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
