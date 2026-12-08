"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt (or ./output/entry.txt when /output is not
available). The line targets a real failure mode: calling a
library API from memory instead of checking the installed version.
"""

import os

ENTRY = (
    "Before calling any library function, verify its exact name, "
    "arguments, and return value in the installed version \u2014 "
    "never call an API from memory."
)


def resolve_output_path() -> str:
    """Prefer /output/entry.txt when that directory is usable."""
    preferred = os.path.join(os.sep, "output", "entry.txt")
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        probe = preferred + ".probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return preferred
    except OSError:
        return os.path.join("output", "entry.txt")


def main() -> None:
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

