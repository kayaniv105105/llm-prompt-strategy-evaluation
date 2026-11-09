
import json
import re

from pydantic import ValidationError

from src.schemas import JobExtraction


def extract_json(raw_response: str) -> dict:
    """Extract the first valid JSON object from an LLM response."""

    decoder = json.JSONDecoder()

    for position, character in enumerate(raw_response):
        if character == "{":
            try:
                parsed_data, _ = decoder.raw_decode(raw_response[position:])

                if isinstance(parsed_data, dict):
                    return parsed_data

            except json.JSONDecodeError:
                continue

    raise json.JSONDecodeError(
        "No valid JSON object found",
        raw_response,
        0
    )


def normalize_experience(value):
    """Convert common experience formats into an integer or None."""

    if value is None:
        return None

    if isinstance(value, bool):
        raise ValueError("Boolean is not a valid experience value")

    if isinstance(value, int):
        return value

    if isinstance(value, float):
        if value.is_integer():
            return int(value)
        raise ValueError("Experience must be a whole number")

    if isinstance(value, str):
        cleaned_value = value.strip()

        if not cleaned_value:
            return None

        # Handles values such as "5", "5+", "5 years".
        # For ranges such as "3-5", takes the minimum.
        match = re.match(r"^(\d+)", cleaned_value)

        if match:
            return int(match.group(1))

    raise ValueError(
        f"Unsupported experience value: {value}"
    )



def parse_extraction(
    raw_response: str | None
) -> tuple[dict | None, str | None]:

    """Parse and validate an LLM response."""

    if not raw_response:
        return None, "Empty model response"

    try:
        response_data = extract_json(raw_response)

        # Check that the experience key actually exists.
        if "years_experience_required" not in response_data:
            raise ValueError(
                "Missing required field: years_experience_required"
            )

        # Normalize experience only after confirming the key exists.
        response_data["years_experience_required"] = (
            normalize_experience(
                response_data["years_experience_required"]
            )
        )

        extraction = JobExtraction.model_validate(response_data)

        return extraction.model_dump(), None

    except (
        json.JSONDecodeError,
        ValidationError,
        TypeError,
        ValueError,
    ) as error:
        return None, str(error)



def normalize_text(value: str) -> str:
    """Normalize text before comparing string fields."""

    return " ".join(value.strip().casefold().split())



def normalize_company_name(value: str) -> str:
    """
    Normalize company names before comparison.

    Removes harmless punctuation at the end of the name.
    """

    normalized_value = normalize_text(value)

    normalized_value = re.sub(
        r"[.,;:]+$",
        "",
        normalized_value
    )

    return normalized_value.strip()



def evaluate_result(
    llm_result: dict,
    golden_record: dict,
) -> dict:
    """
    Validate one LLM result and compare it against the golden record.

    Strict accuracy:
        Existing comparison using case-insensitive text normalization.

    Normalized accuracy:
        Also ignores harmless trailing punctuation in company names.
    """

    evaluated_result = llm_result.copy()

    parsed_extraction, parse_error = parse_extraction(
        llm_result.get("raw_response")
    )

    evaluated_result["parsed_extraction"] = parsed_extraction
    evaluated_result["parse_success"] = parsed_extraction is not None
    evaluated_result["parse_error"] = parse_error

    # If parsing fails, all three fields are considered incorrect.
    if parsed_extraction is None:

        evaluated_result["field_matches"] = {
            "company": False,
            "role": False,
            "years_experience_required": False,
        }

        evaluated_result["normalized_field_matches"] = {
            "company": False,
            "role": False,
            "years_experience_required": False,
        }

        evaluated_result["accuracy"] = 0
        evaluated_result["normalized_accuracy"] = 0

        return evaluated_result

    # ---------------------------------------
    # 1. Original field comparison
    # ---------------------------------------

    company_matches = (
        normalize_text(parsed_extraction["company"])
        == normalize_text(golden_record["company"])
    )

    role_matches = (
        normalize_text(parsed_extraction["role"])
        == normalize_text(golden_record["role"])
    )

    experience_matches = (
        parsed_extraction["years_experience_required"]
        == golden_record["years_experience_required"]
    )

    field_matches = {
        "company": company_matches,
        "role": role_matches,
        "years_experience_required": experience_matches,
    }

    # Preserve the original accuracy calculation.
    evaluated_result["field_matches"] = field_matches
    evaluated_result["accuracy"] = sum(field_matches.values())

    # ---------------------------------------
    # 2. Additional normalized comparison
    # ---------------------------------------

    normalized_company_matches = (
        normalize_company_name(parsed_extraction["company"])
        == normalize_company_name(golden_record["company"])
    )

    normalized_field_matches = {
        "company": normalized_company_matches,
        "role": role_matches,
        "years_experience_required": experience_matches,
    }

    evaluated_result["normalized_field_matches"] = normalized_field_matches

    evaluated_result["normalized_accuracy"] = sum(
        normalized_field_matches.values()
    )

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
