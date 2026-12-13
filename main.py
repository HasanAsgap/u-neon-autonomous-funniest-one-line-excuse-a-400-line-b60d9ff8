"""Write the one-line config excuse entry to /output/entry.txt."""

LINE = (
    "My 400-line config is just Hello World in a trench coat, "
    "pretending it needs Kubernetes, feature flags, and a permission slip from YAML."
)


def main() -> None:
    assert 1 <= len(LINE) <= 300
    assert "\n" not in LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
