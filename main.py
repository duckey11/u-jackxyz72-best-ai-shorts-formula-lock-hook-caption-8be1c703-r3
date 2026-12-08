#!/usr/bin/env python3
"""make.fun entry builder: writes the AI Shorts formula entry to /output/entry.txt."""

import os

ENTRY = (
    "03:30 -$47 red.AI sold as I slept.05:00 back? "
    "linecaps top3rd,bold white/black stroke;$ green/red,times yellow:eyes chase $,times anchor. "
    "0-2 loss;3-7 sold;8-14 buy 02:00;15-20 sell RE1 Panic;21-26 RE2 back!;27-30 +$loop. "
    "Claude;Bella.35;CapCut42;0.8s;9:16. "
    "DayN:+$X;same red,1s."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
