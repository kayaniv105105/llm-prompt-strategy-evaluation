
import time

from openai import AsyncOpenAI

from src.config import (
    MODEL_NAME,
    TEMPERATURE,
    API_TIMEOUT,
    validate_environment,
)


# Check that the API key is configured.
validate_environment()

# Create one reusable asynchronous client.
client = AsyncOpenAI(timeout=API_TIMEOUT)


async def call_llm(
    prompt_messages: dict,
    strategy_name: str,
    snippet_id: str,
) -> dict:
    """
    Execute one LLM request and capture response metadata.
    """

    start_time = time.perf_counter()

    try:
        response = await client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": prompt_messages["system"],
                },
                {
                    "role": "user",
                    "content": prompt_messages["user"],
                },
            ],
            temperature=TEMPERATURE,
        )

        latency_seconds = time.perf_counter() - start_time

        raw_response = response.choices[0].message.content

        return {
            "strategy": strategy_name,
            "snippet_id": snippet_id,
            "raw_response": raw_response,
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens,
            "latency_seconds": round(latency_seconds, 4),
            "model": MODEL_NAME,
            "error": None,
        }

    except Exception as error:
        latency_seconds = time.perf_counter() - start_time

        return {
            "strategy": strategy_name,
            "snippet_id": snippet_id,
            "raw_response": None,
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "latency_seconds": round(latency_seconds, 4),
            "model": MODEL_NAME,
            "error": str(error),
        }
