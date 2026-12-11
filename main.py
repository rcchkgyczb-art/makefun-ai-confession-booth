from pathlib import Path

SENTENCE = "I can summarize a thousand human emotions, but I still panic when someone types \"are you there?\""


def main() -> None:
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
