#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

The program writes one short text: a day-by-day seven-day desk-break
plan for office workers, one routine per day of five minutes or less,
no equipment, covering stretches, eye rest, posture work and a
breathing reset.
"""

TEXT = (
    "Seven-day desk-break plan: 5 min a day, no equipment.\n"
    "Day 1, 10:30 - Eyes: look 20 ft away 20s, blink x10. "
    "Neck: turn left, hold 10s; right, hold 10s. Breathe 4s in, 6s out, x5.\n"
    "Day 2, 11:00 - Shoulders: roll back x10, squeeze blades, hold 5s, x5. "
    "Stand, arms overhead 10s. Breathe 4s in, 6s out, x5.\n"
    "Day 3, 15:00 - Back: sit tall, twist gently left, hold 10s; right, hold 10s. "
    "Hands on knees, round upper back 5s, x3. Breathe 4s in, 6s out, x5.\n"
    "Day 4, 10:30 - Posture: chin tucks x10 (pull chin back, hold 3s). "
    "Shoulder rolls forward x10. Stand, march in place 30s. Breathe 4s in, 6s out, x5.\n"
    "Day 5, 11:00 - Hands: arm out, palm down, pull fingers back, hold 10s each side. "
    "Shake hands 10s. Breathe 4s in, 6s out, x5.\n"
    "Day 6, 15:00 - Legs: stand, slow calf raises x10. Seated, straighten one leg, "
    "hold 5s, x5 each side. Ankle circles x10/foot. Breathe 4s in, 6s out, x5.\n"
    "Day 7, 10:30 - Full reset: redo one favourite move from each day, "
    "then eyes: 20 ft, 20s. Breathe 4s in, 6s out, x5."
)


def main() -> None:
    text = TEXT
    assert isinstance(text, str)
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back check: what landed on disk must be exactly the planned text.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "entry.txt on disk differs from the planned text"


if __name__ == "__main__":
    main()
