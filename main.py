# Writes the last slice's one-line lament to entry.txt, refusing if it ever grows past 140 characters.
import os
import sys

LINE = "My brothers left warm to applause; I got the lid shut over me, and the fridge light only comes on for someone hunting anything but me."

MAX_CHARS = 140


def main():
    length = len(LINE)
    print(f"Line length: {length} characters")
    if length > MAX_CHARS:
        print(
            f"Refusing to write: line is {length} characters, "
            f"over the {MAX_CHARS}-character limit.",
            file=sys.stderr,
        )
        sys.exit(1)
    if not LINE.strip():
        print("Refusing to write: line is empty or only spaces.", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
