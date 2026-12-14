from pathlib import Path

CONCENTRATE_FORMULA = (
    "Inspired-by home blend, 10 ml concentrate: "
    "2.0 ml bergamot oil, 1.5 ml sweet orange oil, 1.5 ml patchouli oil, "
    "1.2 ml jasmine absolute 10%, 1.0 ml rose absolute 10%, "
    "0.8 ml vetiver oil, 0.8 ml vanilla absolute 10%, "
    "0.7 ml white musk fragrance oil, 0.5 ml lychee fragrance oil."
)

BLENDING_INSTRUCTIONS = (
    "Mix base, heart, then citrus; rest 48 hours. "
    "Dilute 2 ml into 8 ml perfumer's alcohol (20%), macerate 2-3 weeks dark, "
    "patch-test, wear 2 sprays; store cool, away from light."
)


def build_entry_text() -> str:
    return " ".join((CONCENTRATE_FORMULA, BLENDING_INSTRUCTIONS))


ENTRY_TEXT = build_entry_text()


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
