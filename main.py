"""Write the contest entry to an output file."""

import sys
from pathlib import Path


ENTRY = (
    "5 stars. Every morning he leaves one sock by the door and I eat it by noon. "
    "Six years, no complaint filed. Either he is generous or he owns four hundred socks."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 199:
        raise SystemExit("Entry must contain 1–199 characters.")
    if "\n" in text or "\r" in text:
        raise SystemExit("Entry must be a single line.")
    if not text.strip():
        raise SystemExit("Entry must not be blank.")


def main() -> None:
    validate(ENTRY)
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
