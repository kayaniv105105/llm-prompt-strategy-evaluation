
import asyncio

from src.config import MAX_CONCURRENCY
from src.llm_client import call_llm
from src.prompts import STRATEGIES


async def run_single_extraction(
    snippet: dict,
    strategy_name: str,
    prompt_function,
    semaphore: asyncio.Semaphore,
) -> dict:
    """
    Execute one extraction request under the concurrency limit.
    """

    async with semaphore:
        prompt_messages = prompt_function(snippet["snippet"])

        result = await call_llm(
            prompt_messages=prompt_messages,
            strategy_name=strategy_name,
            snippet_id=snippet["id"],
        )

        return result


async def run_all_extractions(
    snippets: list[dict],
) -> list[dict]:
    """
    Run every snippet against every prompt strategy.

    With 10 snippets and 4 strategies, this creates 40 API calls.
    """

    semaphore = asyncio.Semaphore(MAX_CONCURRENCY)

    tasks = []

    for snippet in snippets:
        for strategy_name, prompt_function in STRATEGIES.items():

            task = run_single_extraction(
                snippet=snippet,
                strategy_name=strategy_name,
                prompt_function=prompt_function,
                semaphore=semaphore,
            )

            tasks.append(task)

    print(f"Total API calls scheduled: {len(tasks)}")
    print(f"Maximum concurrent requests: {MAX_CONCURRENCY}")

    results = await asyncio.gather(*tasks)

    print(f"Completed API calls: {len(results)}")

    return results
