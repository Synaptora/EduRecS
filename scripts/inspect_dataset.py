
import json
from pathlib import Path

DATA_PATH = Path(
    "data/raw/mooccubex/entities/course.json"
)


def inspect_dataset(path: Path):
    print(f"File: {path}")

    if not path.exists():
        print("Dataset file not found!")
        return

    print(f"File size: {path.stat().st_size / 1024**2:.2f} MB")

    with path.open("r", encoding="utf-8") as file:
        first_char = ""

        while char := file.read(1):
            if not char.isspace():
                first_char = char
                break

        file.seek(0)

        print(f"First non-whitespace character: {first_char!r}")

        if first_char in ("[", "{"):
            data = json.load(file)

            print(f"Python type: {type(data).__name__}")

            if isinstance(data, list):
                print(f"Number of records: {len(data)}")

                if data:
                    print("\nFirst record:")
                    print(json.dumps(
                        data[0],
                        ensure_ascii=False,
                        indent=2
                    ))

            elif isinstance(data, dict):
                print(f"Top-level keys: {list(data.keys())}")

                print("\nFirst part of data:")
                print(json.dumps(
                    data,
                    ensure_ascii=False,
                    indent=2
                )[:3000])

        else:
            print("Unknown format. Inspecting first lines:")

            for _ in range(5):
                print(file.readline().rstrip())


if __name__ == "__main__":
    inspect_dataset(DATA_PATH)
