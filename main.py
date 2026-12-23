import os

TEXT = (
    "3 PM race bib, mug runner: empty since 11:40, "
    "owner at mile tired, refill finish line."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    assert "3 PM" in text and "empty" in text and "refill" in text
    assert "race bib" in text and "11:40" in text and "mile tired" in text
    assert text.endswith("finish line.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
