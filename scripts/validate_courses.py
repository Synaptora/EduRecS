
import json
from pathlib import Path
from collections import Counter


DATA_PATH = Path(
    "data/raw/mooccubex/entities/course.json"
)

REQUIRED_FIELDS = {
    "id": str,
    "name": str,
    "field": list,
    "resource": list,
}


def validate_courses(path: Path):
    if not path.exists():
        print("Dataset file not found!")
        return

    total_records = 0
    errors = Counter()
    warnings = Counter()
    course_ids = set()

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                course = json.loads(line)
            except json.JSONDecodeError:
                errors["invalid_json"] += 1
                continue

            total_records += 1

            if not isinstance(course, dict):
                errors["invalid_record_type"] += 1
                continue

            for field, expected_type in REQUIRED_FIELDS.items():

                if field not in course:
                    errors[f"missing_{field}"] += 1
                    continue

                if not isinstance(course[field], expected_type):
                    errors[f"invalid_type_{field}"] += 1

            course_id = course.get("id")

            if isinstance(course_id, str):
                if course_id in course_ids:
                    errors["duplicate_id"] += 1
                else:
                    course_ids.add(course_id)

            name = course.get("name")

            if isinstance(name, str) and not name.strip():
                errors["empty_name"] += 1

            about = course.get("about")

            if about is None or (
                isinstance(about, str) and not about.strip()
            ):
                warnings["empty_about"] += 1

            resources = course.get("resource")

            if isinstance(resources, list):
                for resource in resources:

                    if not isinstance(resource, dict):
                        errors["invalid_resource_structure"] += 1
                        continue

                    resource_id = resource.get("resource_id")

                    if not isinstance(resource_id, str) or not resource_id.strip():
                        warnings["missing_resource_id"] += 1

    print("\n========== VALIDATION REPORT ==========")
    print("Total records:", total_records)
    print("Unique course IDs:", len(course_ids))

    print("\nERRORS:")
    if errors:
        for error, count in errors.items():
            print(f"{error}: {count}")
    else:
        print("No errors found")

    print("\nWARNINGS:")
    if warnings:
        for warning, count in warnings.items():
            print(f"{warning}: {count}")
    else:
        print("No warnings found")


if __name__ == "__main__":
    validate_courses(DATA_PATH)
