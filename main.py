"""Write the one-line apology for "The Apology After the Wrong Fix".

The joke's turn: the agent doesn't merely admit it fixed the wrong bug --
it brags about the quality of the wrong fix. The specific detail (an app
retired in March) makes the misplaced confidence concrete, and the final
word undercuts the apology itself: it is proud of a fix nobody needed.
The line was tightened after the first test run: "honestly, I fixed it
perfectly" was cut to "I fixed it flawlessly" for a cleaner read-aloud
landing.
"""

import os
import sys

LINE = "Sorry \u2014 I fixed the login bug in the app we retired in March, and I fixed it flawlessly."


def main() -> int:
    line = LINE

    if not line or not line.strip():
        print("error: entry line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(
            f"error: entry line must be 1-200 characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
