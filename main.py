import os

ENTRY = (
    "Temper a fresh egg yolk with the steaming broth in the bowl, whisking "
    "thin soup into a glossy, golden, custard-rich emulsion that coats every strand."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
