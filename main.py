"""Write the one-text entry to /output/entry.txt (offline)."""
# The mug keeps receipts; the program just delivers the threat on time.
import os

ENTRY = "Refill me by 3:10 or I tell Priya whose drool made the 2:47 keyboard shine. I kept the ring stain. I keep receipts."


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
