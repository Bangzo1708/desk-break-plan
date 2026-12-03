#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entrypoint.

Writes the chosen seven-day desk-break plan to /output/entry.txt.
Fully deterministic: the plan is hardcoded, no randomness, no clock,
no network, stdlib only.
"""

import os

ENTRY = """7-Day Desk-Break Plan: 5 minutes or less a day, at your desk, no equipment. Move slowly; stop any move that hurts; never bounce or force it.

Day 1, 10:00 - Neck and shoulders: chin tucks 8 x 5 sec; shoulder rolls 10 each way; ear to shoulder 20 sec each side.
Day 2, 11:00 - Eyes: look 20 feet away for 20 sec, 3 times; blink slowly 10 times; palms over closed eyes 30 sec.
Day 3, 10:30 - Upper back: slow seated cat-cow, 8 gentle rounds; hands on chair, open chest 20 sec x2; squeeze shoulder blades 10 x 5 sec.
Day 4, 15:00 - Posture: sit tall, feet flat, chin level; stand and sit slowly 5 times; small arm circles 10 each way.
Day 5, 11:00 - Hands and wrists: wrist circles 10 each way; spread fingers wide 10 times; gentle prayer stretch 15 sec x2.
Day 6, 14:00 - Legs: ankle circles 10 each way; slow seated march 20 steps; squeeze glutes 10 x 5 sec.
Day 7, 10:00 - Full reset: breathe in 4, out 6, 5 times; repeat a stretch from Days 1-3; look far away 20 sec; sit tall, relax shoulders."""


def main() -> None:
    # Self-check the gate before writing: 1-1000 chars, not only whitespace,
    # and all seven days present, so a bad edit fails loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-1000")
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    for day in range(1, 8):
        if f"Day {day}," not in ENTRY:
            raise ValueError(f"entry is missing Day {day}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
