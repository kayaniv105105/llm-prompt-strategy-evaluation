
import asyncio
import json
import time

from pydantic import ValidationError

from src.config import JUDGE_MODEL, API_TIMEOUT, MAX_CONCURRENCY
from src.llm_client import client
from src.schemas import JudgeEvaluation


JUDGE_SYSTEM_PROMPT = """
You are an independent evaluator assessing structured information
extracted from job postings.

Compare the model extraction against the reference extraction.

Evaluate:
1. Company name correctness.
2. Job title correctness.
3. Minimum experience requirement correctness.
4. Completeness and adherence to the requested fields.

Scoring rubric:
- 1-5: Mostly incorrect or unusable extraction.
- 6-10: Major errors; only limited information is correct.
- 11-15: Partially correct, with at least one important error.
- 16-20: Mostly correct, with minor inaccuracies.
- 21-25: Fully correct, complete, and consistent with the reference.

Do not reward formatting alone. A valid JSON response with incorrect
values must receive a lower score.

Return only valid JSON in this exact structure:
{
    "score": 23,
    "rationale": "Brief explanation of the evaluation."
}
"""


async def judge_one_result(
    snippet: str,
    golden_record: dict,
    evaluated_result: dict,
) -> dict:
    """
    Ask GPT-4o to assess one extraction against the golden record.
    """

    start_time = time.perf_counter()

    try:
        parsed_extraction = evaluated_result.get("parsed_extraction")

        if parsed_extraction is None:
            raise ValueError("Cannot judge an extraction that failed parsing.")

        reference = {
            "company": golden_record["company"],
            "role": golden_record["role"],
            "years_experience_required": (
                golden_record["years_experience_required"]
            ),
        }

        user_prompt = f"""
Original job posting:
{snippet}

Reference extraction:
{json.dumps(reference, ensure_ascii=False)}

Model extraction:
{json.dumps(parsed_extraction, ensure_ascii=False)}

Evaluate the model extraction using the scoring rubric.
"""

        response = await client.chat.completions.create(
            model=JUDGE_MODEL,
            messages=[
                {"role": "system", "content": JUDGE_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.0,
            response_format={"type": "json_object"},
        )

        latency = time.perf_counter() - start_time
        raw_judge_response = response.choices[0].message.content

        judge_data = json.loads(raw_judge_response)
        judge_evaluation = JudgeEvaluation.model_validate(judge_data)

        return {
            "judge_score": judge_evaluation.score,
            "judge_rationale": judge_evaluation.rationale,
            "judge_raw_response": raw_judge_response,
            "judge_input_tokens": response.usage.prompt_tokens,
            "judge_output_tokens": response.usage.completion_tokens,
            "judge_latency_seconds": round(latency, 4),
            "judge_error": None,
        }

    except Exception as error:
        return {
            "judge_score": None,
            "judge_rationale": None,
            "judge_raw_response": None,
            "judge_input_tokens": 0,
            "judge_output_tokens": 0,
            "judge_latency_seconds": round(
                time.perf_counter() - start_time, 4
            ),
            "judge_error": str(error),
        }


async def run_llm_judge(
    evaluated_results: list[dict],
    snippets: list[dict],
    golden_by_id: dict,
) -> list[dict]:
    """
    Judge all successfully parsed extraction results concurrently.
    """

    snippet_by_id = {
        item["id"]: item["snippet"]
        for item in snippets
    }

    semaphore = asyncio.Semaphore(MAX_CONCURRENCY)

    async def judge_with_limit(result: dict) -> dict:
        if not result.get("parse_success"):
            return {
                **result,
                "judge_score": None,
                "judge_rationale": None,
                "judge_raw_response": None,
                "judge_input_tokens": 0,
                "judge_output_tokens": 0,
                "judge_latency_seconds": 0.0,
                "judge_error": "Skipped because extraction parsing failed.",
            }

        async with semaphore:
            judge_result = await judge_one_result(
                snippet=snippet_by_id[result["snippet_id"]],
                golden_record=golden_by_id[result["snippet_id"]],
                evaluated_result=result,
            )

        return {**result, **judge_result}

    tasks = [
        judge_with_limit(result)
        for result in evaluated_results
    ]

    return await asyncio.gather(*tasks)
