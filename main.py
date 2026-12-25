import os

LINE = (
    "Simmer 1L water 15 min with ginger, garlic, shiitake and kombu, "
    "whisk in 3 tbsp miso, 1 tbsp soy and sesame oil, boil ramen 2 min, "
    "top with jammy egg, scallions, corn and a frozen chili-crisp cube."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
