
import json
import re

from pydantic import ValidationError

from src.schemas import JobExtraction


def parse_extraction(raw_response: str | None) -> tuple[dict | None, str | None]:
    """
    Parse and validate an LLM response using the JobExtraction schema.

    Returns:
        (parsed dictionary, None) on success.
        (None, error message) on failure.
    """

    if not raw_response:
        return None, "Empty model response"

    try:
        cleaned_response = raw_response.strip()

        # Handle responses wrapped in Markdown JSON code fences.
        cleaned_response = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            cleaned_response,
            flags=re.IGNORECASE,
        ).strip()

        response_data = json.loads(cleaned_response)

        # Validate the parsed JSON using Pydantic.
        extraction = JobExtraction.model_validate(response_data)

        return extraction.model_dump(), None

    except (json.JSONDecodeError, ValidationError, TypeError) as error:
        return None, str(error)



def normalize_company_name(value: str) -> str:
    """
    Normalize company names for comparison.

    Handles:
    - Leading and trailing whitespace
    - Different letter casing
    - Multiple spaces
    - Harmless trailing punctuation
    """

    normalized_value = normalize_text(value)

    # Remove punctuation only from the end of the company name.
    normalized_value = re.sub(r"[.,;:]+$", "", normalized_value)

    return normalized_value.strip()


def normalize_text(value: str) -> str:
    """Normalize text before comparing string fields."""

    return " ".join(value.strip().casefold().split())


def evaluate_result(
    llm_result: dict,
    golden_record: dict,
) -> dict:
    """
    Validate one LLM result and compare it against the golden record.

    Accuracy is the number of matching fields (0 to 3).
    """

    evaluated_result = llm_result.copy()

    parsed_extraction, parse_error = parse_extraction(
        llm_result.get("raw_response")
    )

    evaluated_result["parsed_extraction"] = parsed_extraction
    evaluated_result["parse_success"] = parsed_extraction is not None
    evaluated_result["parse_error"] = parse_error

    if parsed_extraction is None:
        evaluated_result["field_matches"] = {
            "company": False,
            "role": False,
            "years_experience_required": False,
        }
        evaluated_result["accuracy"] = 0
        return evaluated_result

    # Compare company and role case-insensitively.
    company_matches = (
        normalize_text(parsed_extraction["company"])
        == normalize_text(golden_record["company"])
    )

    role_matches = (
        normalize_text(parsed_extraction["role"])
        == normalize_text(golden_record["role"])
    )

    # Experience must match the expected integer or None.
    experience_matches = (
        parsed_extraction["years_experience_required"]
        == golden_record["years_experience_required"]
    )

    field_matches = {
        "company": company_matches,
        "role": role_matches,
        "years_experience_required": experience_matches,
    }

    evaluated_result["field_matches"] = field_matches
    evaluated_result["accuracy"] = sum(field_matches.values())

    return evaluated_result


def evaluate_results(
    llm_results: list[dict],
    golden_by_id: dict,
) -> list[dict]:
    """
    Evaluate multiple LLM results against the golden dataset.
    """

    evaluated_results = []

    for llm_result in llm_results:
        snippet_id = llm_result["snippet_id"]

        if snippet_id not in golden_by_id:
            raise KeyError(
                f"No golden record found for snippet ID: {snippet_id}"
            )

        evaluated_result = evaluate_result(
            llm_result=llm_result,
            golden_record=golden_by_id[snippet_id],
        )

        evaluated_results.append(evaluated_result)

    return evaluated_results
