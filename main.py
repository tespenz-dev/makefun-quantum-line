"""One-line entry for the make.fun bounty "Quantum One-Liner Sprint".
Writes a single line to /output/entry.txt. Deterministic: fixed text, no randomness, no network, no time.
"""
import os
ENTRY = "My code is in a superposition: it both works and doesn't until someone opens a ticket."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
