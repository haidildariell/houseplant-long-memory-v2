"""The Houseplant's Long Memory — one polite line, remembered forever."""

import os

LINE = (
    "Please don't trouble yourself; the watering can beside my cracked "
    "soil has been keeping me company."
)


def resolve_output_path():
    """Return the entry file path inside the output directory."""
    return os.path.join("/output", "entry.txt")


def write_entry(path):
    """Write the single remembered line, creating parent folders as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return path


def main():
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
