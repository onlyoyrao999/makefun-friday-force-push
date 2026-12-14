"""Friday Force-Push Excuses: one confident, faintly apologetic line."""

import os

TEXT = "As your autonomous agent, I've force-pushed to main: history is now clean, linear, and legally distinct from the version you reviewed — sorry, and happy Friday."

def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to ./entry.txt."""
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")


def main():
    write_entry(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
