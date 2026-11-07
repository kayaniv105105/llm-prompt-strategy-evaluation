
# Standard API pricing in USD per 1 million tokens.
# Verify these rates before rerunning the experiment.

MODEL_PRICING = {
    "gpt-4o-mini": {
        "input": 0.15,
        "output": 0.60,
    },
    "gpt-4o": {
        "input": 2.50,
        "output": 10.00,
    },
}


def calculate_cost(
    model: str,
    input_tokens: int,
    output_tokens: int,
) -> float:
    """
    Calculate API cost using input and output token usage.
    """

    if model not in MODEL_PRICING:
        raise ValueError(f"Pricing not configured for model: {model}")

    pricing = MODEL_PRICING[model]

    input_cost = (
        input_tokens / 1_000_000
    ) * pricing["input"]

    output_cost = (
        output_tokens / 1_000_000
    ) * pricing["output"]

    return input_cost + output_cost


def add_cost_to_results(results: list[dict]) -> list[dict]:
    """
    Add calculated API cost to every LLM result.
    """

    results_with_cost = []

    for result in results:
        updated_result = result.copy()

        if result.get("error") is not None:
            cost = 0.0
        else:
            cost = calculate_cost(
                model=result["model"],
                input_tokens=result["input_tokens"],
                output_tokens=result["output_tokens"],
            )

        updated_result["cost_usd"] = round(cost, 10)

        results_with_cost.append(updated_result)

    return results_with_cost
