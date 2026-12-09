#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt."""

SENTENCE = "Five stars. The floorboards creak in exactly the right key, the cold spots are free air-conditioning, and the new family screams in harmony every night at 3 a.m. — I've haunted worse hotels for more money."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
