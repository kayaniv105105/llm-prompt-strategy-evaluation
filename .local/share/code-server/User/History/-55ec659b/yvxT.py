
"""
Data loading and validation module for MP1 Prompt Lab.

Responsibilities:
1. Read JSONL files.
2. Validate job snippets.
3. Validate golden-set records.
4. Match records using their IDs.
"""

import json
from pathlib import Path

from src.config import JOB_SNIPPETS_FILE, GOLDEN_SET_FILE


# --------------------------------------------------
# 1. Load JSONL records
# --------------------------------------------------

def load_jsonl(file_path: Path) -> list[dict]:
    """
    Read a JSONL file and return a list of dictionaries.

    Each line in a JSONL file represents one JSON object.
    """

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}"
        )

    records = []

    with file_path.open("r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                record = json.loads(line)

            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON at line {line_number} "
                    f"in {file_path.name}: {error}"
                ) from error

            if not isinstance(record, dict):
                raise ValueError(
                    f"Expected a JSON object at line {line_number}"
                )

            records.append(record)

    return records


# --------------------------------------------------
# 2. Validate job snippets
# --------------------------------------------------

def validate_snippets(snippets: list[dict]) -> None:
    """
    Validate the structure of job snippet records.
    """

    if not snippets:
        raise ValueError("Job snippets dataset is empty.")

    seen_ids = set()

    for index, record in enumerate(snippets, start=1):

        if not record.get("id"):
            raise ValueError(
                f"Missing ID in job snippet record {index}"
            )

        if record["id"] in seen_ids:
            raise ValueError(
                f"Duplicate job snippet ID: {record['id']}"
            )

        seen_ids.add(record["id"])

        if not isinstance(record.get("snippet"), str):
            raise ValueError(
                f"Invalid snippet content for ID: {record['id']}"
            )

        if not record["snippet"].strip():
            raise ValueError(
                f"Empty snippet content for ID: {record['id']}"
            )


# --------------------------------------------------
# 3. Validate golden-set records
# --------------------------------------------------

def validate_golden_set(golden_records: list[dict]) -> None:
    """
    Validate expected extraction records.
    """

    if not golden_records:
        raise ValueError("Golden dataset is empty.")

    required_fields = {
        "id",
        "company",
        "role",
        "years_experience_required"
    }

    seen_ids = set()

    for index, record in enumerate(golden_records, start=1):

        missing_fields = required_fields - record.keys()

        if missing_fields:
            raise ValueError(
                f"Missing fields in golden record {index}: "
                f"{missing_fields}"
            )

        record_id = record["id"]

        if not isinstance(record_id, str) or not record_id.strip():
            raise ValueError(
                f"Invalid golden record ID at index {index}"
            )

        if record_id in seen_ids:
            raise ValueError(
                f"Duplicate golden record ID: {record_id}"
            )

        seen_ids.add(record_id)

        if not isinstance(record["company"], str):
            raise ValueError(
                f"Invalid company for ID: {record_id}"
            )

        if not isinstance(record["role"], str):
            raise ValueError(
                f"Invalid role for ID: {record_id}"
            )

        experience = record["years_experience_required"]

        if experience is not None:
            if type(experience) is not int or experience < 0:
                raise ValueError(
                    f"Invalid experience value for ID: {record_id}"
                )


# --------------------------------------------------
# 4. Load and validate both datasets
# --------------------------------------------------

def load_datasets() -> tuple[list[dict], dict]:
    """
    Load both datasets, validate them and match their IDs.

    Returns:
        snippets: List of job description records.
        golden: Dictionary of expected records keyed by ID.
    """

    snippets = load_jsonl(JOB_SNIPPETS_FILE)

    golden_records = load_jsonl(GOLDEN_SET_FILE)

    validate_snippets(snippets)

    validate_golden_set(golden_records)

    snippet_ids = {record["id"] for record in snippets}

    golden = {
        record["id"]: record
        for record in golden_records
    }

    golden_ids = set(golden.keys())

    if snippet_ids != golden_ids:

        missing_in_golden = snippet_ids - golden_ids

        missing_in_snippets = golden_ids - snippet_ids

        raise ValueError(
            "Dataset ID mismatch. "
            f"Missing in golden: {missing_in_golden}. "
            f"Missing in snippets: {missing_in_snippets}."
        )

    return snippets, golden
