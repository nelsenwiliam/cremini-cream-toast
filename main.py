import os

LINE = (
    "Cremini mushrooms, heavy cream, sourdough: dry-sear undisturbed till "
    "deep-gold and crisp-edged, reduce cream to glossy silk around them, "
    "pile onto hot toast."
)


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE and "\n" not in written
    print(LINE)


if __name__ == "__main__":
    main()
