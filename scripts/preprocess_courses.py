
import json
import unicodedata
from pathlib import Path


INPUT_PATH = Path(
    "data/raw/mooccubex/entities/course.json"
)

OUTPUT_PATH = Path(
    "data/processed/courses.jsonl"
)


def normalize_text(value: str) -> str:
    """Normalize textual metadata."""

    if not isinstance(value, str):
        return ""

    value = unicodedata.normalize("NFKC", value)
    value = value.lower()

    return " ".join(value.split())


def preprocess_courses(input_path: Path, output_path: Path):
    """Prepare course metadata for content-based filtering."""

    if not input_path.is_file():
        raise FileNotFoundError(input_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    processed_count = 0
    skipped_count = 0
    course_ids = set()

    with (
        input_path.open("r", encoding="utf-8") as source,
        output_path.open("w", encoding="utf-8") as target
    ):

        for line in source:

            if not line.strip():
                continue

            try:
                course = json.loads(line)

            except json.JSONDecodeError:
                skipped_count += 1
                continue

            if not isinstance(course, dict):
                skipped_count += 1
                continue

            course_id = course.get("id")
            name = course.get("name")

            if not isinstance(course_id, str) or not course_id.strip():
                skipped_count += 1
                continue

            if not isinstance(name, str) or not name.strip():
                skipped_count += 1
                continue

            if course_id in course_ids:
                skipped_count += 1
                continue

            course_ids.add(course_id)

            about = normalize_text(course.get("about"))

            raw_fields = course.get("field")

            if not isinstance(raw_fields, list):
                raw_fields = []

            fields = [
                normalize_text(field)
                for field in raw_fields
                if isinstance(field, str) and field.strip()
            ]

            fields = list(dict.fromkeys(fields))

            text = " ".join(
                part for part in [
                    normalize_text(name),
                    about,
                    " ".join(fields)
                ]
                if part
            )

            processed_course = {
                "course_id": course_id,
                "name": name.strip(),
                "about": about,
                "fields": fields,
                "text": text
            }

            target.write(
                json.dumps(
                    processed_course,
                    ensure_ascii=False
                ) + "\n"
            )

            processed_count += 1

    print("\nPREPROCESSING REPORT")
    print("Processed courses:", processed_count)
    print("Skipped courses:", skipped_count)
    print("Output file:", output_path)


if __name__ == "__main__":
    preprocess_courses(INPUT_PATH, OUTPUT_PATH)
