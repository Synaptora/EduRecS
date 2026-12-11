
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
    """Validate course records and educational resources."""

    if not path.is_file():
        print(f"Dataset file not found: {path}")
        return

    total_records = 0
    parsed_records = 0
    object_records = 0

    errors = Counter()
    warnings = Counter()

    course_ids = set()

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            total_records += 1

            try:
                course = json.loads(line)

            except json.JSONDecodeError:
                errors["invalid_json"] += 1
                continue

            parsed_records += 1

            if not isinstance(course, dict):
                errors["invalid_record_type"] += 1
                continue

            object_records += 1

            for field, expected_type in REQUIRED_FIELDS.items():

                if field not in course:
                    errors[f"missing_{field}"] += 1
                    continue

                if not isinstance(course[field], expected_type):
                    errors[f"invalid_type_{field}"] += 1

            course_id = course.get("id")

            if isinstance(course_id, str):

                if not course_id.strip():
                    errors["empty_course_id"] += 1

                elif course_id in course_ids:
                    errors["duplicate_id"] += 1

                else:
                    course_ids.add(course_id)

            name = course.get("name")

            if isinstance(name, str) and not name.strip():
                errors["empty_name"] += 1

            fields = course.get("field")

            if isinstance(fields, list):

                if not fields:
                    warnings["empty_field"] += 1

                for field in fields:
                    if not isinstance(field, str) or not field.strip():
                        errors["invalid_field_item"] += 1

            for field in ("about", "prerequisites"):

                value = course.get(field)

                if value is not None and not isinstance(value, str):
                    errors[f"invalid_type_{field}"] += 1

                elif field == "about" and (
                    value is None or not value.strip()
                ):
                    warnings["empty_about"] += 1

            resources = course.get("resource")

            if isinstance(resources, list):

                if not resources:
                    warnings["empty_resource_list"] += 1

                for resource in resources:

                    if not isinstance(resource, dict):
                        errors["invalid_resource_structure"] += 1
                        continue

                    resource_titles = resource.get("titles")
                    resource_id = resource.get("resource_id")
                    resource_chapter = resource.get("chapter")

                    if resource_titles is None:
                        warnings["missing_resource_titles"] += 1

                    elif not isinstance(resource_titles, list):
                        errors["invalid_type_resource_titles"] += 1

                    elif not resource_titles:
                        warnings["empty_resource_titles"] += 1

                    else:
                        for title in resource_titles:
                            if title is not None and not isinstance(title, str):
                                errors["invalid_resource_title_item"] += 1

                    if not isinstance(resource_id, str) or not resource_id.strip():
                        warnings["missing_or_invalid_resource_id"] += 1

                    if not isinstance(resource_chapter, str) or not resource_chapter.strip():
                        warnings["missing_or_invalid_resource_chapter"] += 1

    print("\n========== VALIDATION REPORT ==========")

    print("Total non-empty lines:", total_records)
    print("Parsed JSON records:", parsed_records)
    print("Object records:", object_records)
    print("Unique course IDs:", len(course_ids))

    print("\n========== ERRORS ==========")
    print("Total errors:", sum(errors.values()))

    if errors:
        for error, count in errors.most_common():
            print(f"{error}: {count}")
    else:
        print("No errors found")

    print("\n========== WARNINGS ==========")
    print("Total warnings:", sum(warnings.values()))

    if warnings:
        for warning, count in warnings.most_common():
            print(f"{warning}: {count}")
    else:
        print("No warnings found")


if __name__ == "__main__":
    validate_courses(DATA_PATH)
