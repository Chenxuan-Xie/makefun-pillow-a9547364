"""Your Pillow Texts You at Midnight - one-line entry (max 140 chars)."""
import os

ENTRY = (
    "I hid the cool side on purpose: keep texting your ex at midnight "
    "and tomorrow you sleep on the warm, drooled-on side."
)
LIMIT = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert ENTRY.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)


# Entry point: write the pillow's text exactly as judged.
if __name__ == "__main__":
    main()
