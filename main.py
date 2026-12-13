import os

LINE = "My AI coworker finished my week's work in 4 seconds, then asked if I wanted it to sound more human."


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
