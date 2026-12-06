#!/usr/bin/env python3
"""Entry program for "Your Alarm Clock's Resignation Letter, In One Line"
(make.fun competition u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2).

Writes the alarm clock's one-line resignation (133 characters, limit 199)
to /output/entry.txt.
Run: python3 main.py
"""

import os

LINE = "Effective immediately, I resign: after 214 snoozes, I am handing my duties to the neighbour's rooster, who at least gets listened to."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
