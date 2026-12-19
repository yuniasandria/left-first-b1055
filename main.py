import os
import pathlib

LINE = "I saw the forecast: 90% rain, 100% chance you'd leave me on the train again, so I left first."


def main():
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    out_dir = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = pathlib.Path(out_dir)
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
