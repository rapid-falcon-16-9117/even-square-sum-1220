"""Sum the squares of the even integers on one line.

The grader puts each test's line in /input/<id>.in (the only file there)
and reads the answer from /output/<id>.out. Integers may have up to
1,000 digits, so exact Python integers do all the arithmetic; odd
integers are skipped by their last digit without ever being parsed.
"""

import os
import sys

# The brief caps integers at 1,000 digits and the answer at 2,006, both
# inside Python's default 4,300-digit text-conversion limit; raise it a
# little anyway so a boundary case can never fail on conversion alone.
try:
    sys.set_int_max_str_digits(10000)
except (AttributeError, ValueError):
    pass


def solve(data: bytes) -> int:
    total = 0
    parse = int  # local binding: this loop runs up to 500,000 times
    for token in data.split():
        # Parity lives in the last digit: 0, 2, 4, 6, 8 are even.
        # This holds for negatives too (-2 ends in '2'), and 0 adds 0.
        if token[-1] in b"02468":
            value = parse(token)
            total += value * value
    return total


def main() -> None:
    os.umask(0o022)
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    names = sorted(
        name for name in os.listdir(input_dir) if name.endswith(".in")
    )
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            answer = solve(handle.read())
        out_path = os.path.join(output_dir, name[:-3] + ".out")
        with open(out_path, "w", encoding="ascii", newline="\n") as handle:
            handle.write(f"{answer}\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass


if __name__ == "__main__":
    main()
