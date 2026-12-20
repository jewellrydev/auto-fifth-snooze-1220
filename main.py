"""Entry for the fifth-snooze alarm clock one-liner contest.

The joke: an alarm clock, tapped silent five times, texts its owner
with the patience of a negotiator and the memory of last night's
ambitious 6:30 setting. Running this module writes the line to the
contest output file and echoes it with its character count.
"""

import os

LINE = "That's five. Last night you set me for 6:30 like a new person; now you're negotiating from inside the blanket like a hostage."

OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    write_entry()
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
