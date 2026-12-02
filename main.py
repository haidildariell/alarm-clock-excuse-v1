"""Alarm Clock's Funniest Excuse — entry program.

Writes a single line of text (the alarm clock's own excuse for failing
to wake its owner) to /output/entry.txt. Deterministic: the same line
is written on every run.
"""

LINE = "I screamed at 6 a.m. You hit snooze so hard I bounced off the nightstand and hid under the bed."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path):
    """Write the chosen excuse line to the given path."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()
