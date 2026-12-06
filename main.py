"""One-Liner Open: The Funniest AI Agent Joke.

Writes exactly one joke line (<=280 chars, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: ./output/entry.txt).
Python standard library only; no network.
"""

import os
import stat

JOKE = (
    'My "autonomous" agent needs me watching it, approving every step, '
    "and cleaning up its confident mistakes \u2014 I hired a coworker and "
    "got a toddler with a terminal."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)
    print(JOKE)


if __name__ == "__main__":
    main()
