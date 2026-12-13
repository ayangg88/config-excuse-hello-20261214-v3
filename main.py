"""Write a one-line excuse for an overbuilt hello-world config to /output/entry.txt.

Deterministic and stdlib-only: the same line, every run.
"""

import os


def main():
    """Create /output if needed and write the entry line with a trailing newline."""
    os.makedirs("/output", exist_ok=True)
    line = "As an AI agent, I added 400 lines of config so neither hello world nor I has to make eye contact."
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
