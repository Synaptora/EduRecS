
import json
from pathlib import Path
from collections import Counter
from statistics import median


DATA_PATH = Path(
    "data/raw/mooccubex/entities/course.json"
)

COURSE_FIELDS = (
    "id",
    "name",
    "field",
    "prerequisites",
    "about",
    "resource"
)


def is_missing(value):
    """Check whether a value is missing or empty."""

    return (
        value is None
        or (isinstance(value, str) and not value.strip())
        or (isinstance(value, list) and not value)
    )


def percentage(count: int, total: int) -> float:
    """Calculate percentage safely."""

    return count / total * 100 if total else 0.0


def analyze_courses(path: Path):
    """Analyze course metadata and educational resources."""

    if not path.is_file():
        print(f"Dataset file not found: {path}")
        return

    total_courses = 0
    skipped_records = 0

    course_ids = set()
    unique_resource_ids = set()

    fields_counter = Counter()
    resource_types = Counter()
    missing_values = Counter()

    resource_counts = []
    courses_with_fields = 0

    with path.open("r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                course = json.loads(line)

            except json.JSONDecodeError as error:
                print(f"Invalid JSON at line {line_number}: {error}")
                skipped_records += 1
                continue

            if not isinstance(course, dict):
                skipped_records += 1
                continue

            total_courses += 1

            course_id = course.get("id")

            if isinstance(course_id, str) and course_id.strip():
                course_ids.add(course_id)

            for field in COURSE_FIELDS:
                if is_missing(course.get(field)):
                    missing_values[field] += 1

            fields = course.get("field")

            if isinstance(fields, list):

                unique_fields = {
                    field.strip()
                    for field in fields
                    if isinstance(field, str) and field.strip()
                }

                if unique_fields:
                    courses_with_fields += 1

                fields_counter.update(unique_fields)

            resources = course.get("resource")

            if isinstance(resources, list):

                resource_counts.append(len(resources))

                for resource in resources:

                    if not isinstance(resource, dict):
                        continue

                    resource_id = resource.get("resource_id")

                    if isinstance(resource_id, str) and resource_id.strip():

                        unique_resource_ids.add(resource_id)

                        prefix, separator, suffix = resource_id.partition("_")

                        if separator and prefix.strip() and suffix.strip():
                            resource_types[prefix] += 1
                        else:
                            resource_types["unknown"] += 1

    print("\nCOURSE DATASET ANALYSIS")

    print("Course records:", total_courses)
    print("Unique course IDs:", len(course_ids))
    print("Skipped records:", skipped_records)

    print("\nMISSING OR EMPTY VALUES")

    for field in COURSE_FIELDS:

        count = missing_values[field]

        print(
            f"{field}: {count} "
            f"({percentage(count, total_courses):.2f}%)"
        )

    print("\nTOP 10 COURSE FIELDS")

    print("Unique fields:", len(fields_counter))
    print("Records with at least one field:", courses_with_fields)

    for field, count in sorted(
        fields_counter.items(),
        key=lambda item: (-item[1], item[0])
    )[:10]:

        print(
            f"{field}: {count} "
            f"({percentage(count, total_courses):.2f}%)"
        )

    print("\nRESOURCE PREFIXES")

    classified_count = sum(resource_types.values())

    for prefix, count in resource_types.most_common():

        print(
            f"{prefix}: {count} "
            f"({percentage(count, classified_count):.2f}%)"
        )

    print("\nRESOURCE STATISTICS")

    print("Records with resource lists:", len(resource_counts))

    print(
        "Records without resource lists:",
        total_courses - len(resource_counts)
    )

    print("Unique resource IDs:", len(unique_resource_ids))

    if resource_counts:

        print("Total resource list entries:", sum(resource_counts))
        print("Entries with non-empty string IDs:", classified_count)

        print(
            "Entries without non-empty string IDs:",
            sum(resource_counts) - classified_count
        )

        print(
            f"Average per course with a resource list: "
            f"{sum(resource_counts) / len(resource_counts):.2f}"
        )

        print("Median per course:", median(resource_counts))
        print("Maximum per course:", max(resource_counts))
        print("Minimum per course:", min(resource_counts))

        print(
            "Records with empty resource lists:",
            resource_counts.count(0)
        )

    else:
        print("No resource lists available for analysis.")


if __name__ == "__main__":
    analyze_courses(DATA_PATH)
