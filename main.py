"""Last Cookie Excuse: write the one-line excuse to /output/entry.txt."""
import os

LINE = 'The cookie whispered "eat me before the dog learns jars" at 11:58 — I never ignore a witness.'


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "http" not in LINE and LINE == LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
