# MP1 – Prompt Strategy Comparison

## Project Overview

This project compares four prompting strategies for structured information extraction from job descriptions:

1. Zero-shot prompting
2. Few-shot prompting
3. Structured / Role-Based prompting
4. Chain-of-Thought (CoT) prompting

The objective is to evaluate their impact on extraction accuracy, output consistency, API cost and latency.

## Project Structure

```text
MP1_PromptLab/
├── data/
│   ├── job_snippets.jsonl
│   └── golden_set.jsonl
├── learner/
│   ├── MP1_FAQ.md
│   └── MP1_Starter_Template.ipynb
├── results/
│   ├── judged_results.csv
│   └── strategy_comparison.csv
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── cost_tracker.py
│   ├── data_loader.py
│   ├── evaluation.py
│   ├── llm_client.py
│   ├── llm_judge.py
│   ├── prompts.py
│   ├── runner.py
│   └── schemas.py
├── mp1_writeup.md
├── requirements.txt
└── README.md
```

The main experiment notebook, `mp1_prompt_lab_clean.ipynb`, is maintained in the workspace root.

## Technology Stack

- Python
- OpenAI API
- AsyncOpenAI for asynchronous API requests
- asyncio for concurrency control
- Pydantic for structured output validation
- Pandas for result analysis and reporting
- JSONL for input and reference datasets

## Experimental Configuration

| Parameter | Value |
|---|---|
| Extraction model | `gpt-4o-mini` |
| Judge model | `gpt-4o` |
| Temperature | 0.0 |
| Input snippets | 10 |
| Prompting strategies | 4 |
| Extraction requests | 40 |
| Judge evaluations | 40 |
| Maximum concurrency | 5 |

## Setup Instructions

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the OpenAI API key

Set `OPENAI_API_KEY` as an environment variable in your execution environment.

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

Linux / macOS:

```bash
export OPENAI_API_KEY="your-api-key"
```

Do not commit API keys or other credentials to Git.

## Running the Experiment

Open `mp1_prompt_lab_clean.ipynb` from the workspace root and execute the notebook cells in order.

The notebook loads and validates the datasets, executes the four prompting strategies, evaluates the extractions against the golden set, and runs the independent LLM judge.

**Note:** The full extraction and judge cells make API calls and incur usage costs. Existing saved outputs can be inspected without rerunning these cells.

## Evaluation Metrics

- **Accuracy:** Number of correctly extracted fields, from 0 to 3.
- **Parse success rate:** Percentage of valid, schema-compliant responses.
- **Judge score:** Independent quality assessment from 1 to 25.
- **API cost:** Estimated using input and output token usage.
- **P50 latency:** Median extraction request latency.

## Results

The experiment produced 40 extraction results and 40 successful judge evaluations.

CoT achieved the highest average extraction accuracy (2.9/3) and judge score (24.9/25) in this dataset. Structured prompting achieved the lowest p50 latency, while Zero-shot prompting had the lowest extraction cost.

Detailed results are available in the `results/` directory.

## Deliverables

- `mp1_prompt_lab_clean.ipynb` – experiment notebook
- `src/` – reusable Python modules
- `results/judged_results.csv` – detailed extraction and judge results
- `results/strategy_comparison.csv` – strategy-wise comparison
- `mp1_writeup.md` – experiment findings and reflection