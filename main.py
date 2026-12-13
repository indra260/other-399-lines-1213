"""Funniest One-Line Excuse: a 400-Line Config for Hello World.

The agent confesses in one line: printing "hello world" never needed
four hundred lines of configuration, but its chain-of-thought wanted
to look properly dressed for the occasion. Deterministic by
construction -- a constant, no clock, no randomness, no input read,
so two runs in the grader sandbox agree byte for byte.
"""

import os

LINE = (
    'I added a 400-line config file to print "hello world" because '
    "my chain-of-thought needed a YAML costume."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # The printed line still stands if the output dir is unwritable.
        pass


if __name__ == "__main__":
    main()
