
import json

from scripts.preprocess_courses import (
    normalize_text,
    preprocess_courses
)


def test_normalize_text():
    result = normalize_text("  HELLO   WORLD  ")

    assert result == "hello world"


def test_normalize_chinese_text():
    result = normalize_text("  中国 语言文学  ")

    assert result == "中国 语言文学"


def test_normalize_unicode():
    result = normalize_text("ＡＢＣ")

    assert result == "abc"


def test_normalize_non_string():
    assert normalize_text(None) == ""
    assert normalize_text(123) == ""


def test_preprocess_missing_description(tmp_path):
    input_path = tmp_path / "input.jsonl"
    output_path = tmp_path / "output.jsonl"

    course = {
        "id": "C_123",
        "name": "Linear Algebra",
        "about": None,
        "field": []
    }

    input_path.write_text(
        json.dumps(course) + "\n",
        encoding="utf-8"
    )

    preprocess_courses(input_path, output_path)

    result = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert result["course_id"] == "C_123"
    assert result["about"] == ""
    assert result["fields"] == []
    assert result["text"] == "linear algebra"


def test_preprocess_empty_fields(tmp_path):
    input_path = tmp_path / "input.jsonl"
    output_path = tmp_path / "output.jsonl"

    course = {
        "id": "C_124",
        "name": "Mathematics",
        "about": "Basic course",
        "field": []
    }

    input_path.write_text(
        json.dumps(course) + "\n",
        encoding="utf-8"
    )

    preprocess_courses(input_path, output_path)

    result = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert result["fields"] == []
    assert "mathematics" in result["text"]


def test_duplicate_course_ids_are_skipped(tmp_path):
    input_path = tmp_path / "input.jsonl"
    output_path = tmp_path / "output.jsonl"

    courses = [
        {
            "id": "C_123",
            "name": "Mathematics",
            "about": "",
            "field": []
        },
        {
            "id": "C_123",
            "name": "Advanced Mathematics",
            "about": "",
            "field": []
        }
    ]

    input_path.write_text(
        "\n".join(json.dumps(course) for course in courses)
        + "\n",
        encoding="utf-8"
    )

    preprocess_courses(input_path, output_path)

    results = [
        json.loads(line)
        for line in output_path.read_text(
            encoding="utf-8"
        ).splitlines()
    ]

    assert len(results) == 1
    assert results[0]["course_id"] == "C_123"
    assert results[0]["name"] == "Mathematics"


def test_invalid_json_is_skipped(tmp_path):
    input_path = tmp_path / "input.jsonl"
    output_path = tmp_path / "output.jsonl"

    input_path.write_text(
        '{"id": "C_123", "name": "Math"}\n'
        'INVALID JSON\n',
        encoding="utf-8"
    )

    preprocess_courses(input_path, output_path)

    results = [
        json.loads(line)
        for line in output_path.read_text(
            encoding="utf-8"
        ).splitlines()
    ]

    assert len(results) == 1
    assert results[0]["course_id"] == "C_123"


def test_missing_course_id_is_skipped(tmp_path):
    input_path = tmp_path / "input.jsonl"
    output_path = tmp_path / "output.jsonl"

    course = {
        "name": "Mathematics",
        "about": "",
        "field": []
    }

    input_path.write_text(
        json.dumps(course) + "\n",
        encoding="utf-8"
    )

    preprocess_courses(input_path, output_path)

    assert output_path.read_text(encoding="utf-8") == ""


def test_missing_name_is_skipped(tmp_path):
    input_path = tmp_path / "input.jsonl"
    output_path = tmp_path / "output.jsonl"

    course = {
        "id": "C_123",
        "about": "",
        "field": []
    }

    input_path.write_text(
        json.dumps(course) + "\n",
        encoding="utf-8"
    )

    preprocess_courses(input_path, output_path)

    assert output_path.read_text(encoding="utf-8") == ""


def test_output_contains_required_fields(tmp_path):
    input_path = tmp_path / "input.jsonl"
    output_path = tmp_path / "output.jsonl"

    course = {
        "id": "C_123",
        "name": "Physics",
        "about": "Introduction",
        "field": ["Science"]
    }

    input_path.write_text(
        json.dumps(course) + "\n",
        encoding="utf-8"
    )

    preprocess_courses(input_path, output_path)

    result = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert set(result.keys()) == {
        "course_id",
        "name",
        "about",
        "fields",
        "text"
    }


def test_missing_input_file_raises_error(tmp_path):
    input_path = tmp_path / "missing.jsonl"
    output_path = tmp_path / "output.jsonl"

    try:
        preprocess_courses(input_path, output_path)
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Expected FileNotFoundError")
