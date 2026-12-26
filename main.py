"""Alarm excuse note in the clock's own voice, 200 gate. Stdlib only; writes entry.txt."""
import os
from pathlib import Path

ENTRY = "Please excuse him: I rang at 6:30, he negotiated me down to 'five more minutes' nine times, and by 7:15 I was no longer an alarm clock, just a snooze button with delusions of authority."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY), ENTRY)

if __name__ == "__main__":
    main()
