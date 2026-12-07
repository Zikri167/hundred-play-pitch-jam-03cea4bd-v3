#!/usr/bin/env python3
"""Lane Four — a four-line pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt (UTF-8). If /output cannot be
created or written, falls back to ./entry.txt. The pitch is also
printed to stdout so a plain local run shows exactly what was written.
"""
import os

PITCH = (
    "Name: Lane Four\n"
    "Hook: You lifeguard one pool lane where kids build fake-drowning stages from floats, and each stage left standing teaches a better trick.\n"
    "Core loop: Scan the lane, blow the whistle, dive in, and haul the kid out before the 20-second timer empties; drag the floats back, then log it: real, fake, or not sure.\n"
    "Why replay: The lane remembers: stages dismantled stay gone, stages left get rebuilt taller, and a trick that fooled you Monday is rehearsed by three kids Wednesday, across seven kids, six stage tricks and four pool moods (168 shifts, daily seed); on shift 100 the champion faker sinks for real inside a stage built from your leftovers, and your logbook alone proves it."
)


def main():
    text = PITCH + "\n"
    written = None
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        written = "/output/entry.txt"
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        written = "entry.txt"
    print(text, end="")
    print(f"[written to {written}]")


if __name__ == "__main__":
    main()
