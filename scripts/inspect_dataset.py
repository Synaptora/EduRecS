
import json
from pathlib import Path


DATA_PATH = Path(
    "data/raw/mooccubex/entities/course.json"
)


def inspect_dataset(path: Path):
    """Inspect a JSONL dataset file."""

    print(f"File: {path}")

    if not path.exists():
        print("Dataset file not found!")
        return

    size_mb = path.stat().st_size / 1024**2
    print(f"File size: {size_mb:.2f} MiB")

    total_records = 0

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                record = json.loads(line)
                total_records += 1

                # Display the first record
                if total_records == 1:
                    print("\nFirst record:")
                    print(
                        json.dumps(
                            record,
                            ensure_ascii=False,
                            indent=2
                        )
                    )

                    print("\nRecord fields:")
                    print(list(record.keys()))

            except json.JSONDecodeError as error:
                print(
                    f"Invalid JSON at line "
                    f"{line_number}: {error}"
                )
                return


    print("\nDATASET SUMMARY")
    print(f"Total valid records: {total_records}")


if __name__ == "__main__":
    inspect_dataset(DATA_PATH)
