import os

ENTRY = (
    "Temper a fresh egg yolk with the steaming broth in the bowl, whisking "
    "thin soup into a glossy, golden, custard-rich emulsion that coats every strand."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
