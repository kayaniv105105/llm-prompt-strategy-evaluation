# MP1 – Prompt Strategy Comparison

## Project Overview

This project compares four prompting strategies for structured information extraction from job descriptions:

1. Zero-shot prompting
2. Few-shot prompting
3. Structured / Role-Based prompting
4. Chain-of-Thought (CoT) prompting

The objective is to understand how different prompting strategies affect extraction accuracy, output consistency, API cost, and response latency.

## Project Structure

```text
AI-RAG_MP1_PromptLab/
├── mp1_prompt_lab.ipynb
└── MP1_PromptLab/
└── mp1_writeup.md/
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
    ├── requirements.txt
    └── README.md
```

The main experiment notebook is located in the workspace root: `mp1_prompt_lab.ipynb`.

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

Open `mp1_prompt_lab.ipynb` from the workspace root and execute the notebook cells in order.

The notebook loads and validates the datasets, executes the four prompting strategies, evaluates the extractions against the golden set, and runs the independent LLM judge.

**Note:** The extraction and judge evaluation cells make API calls and incur usage costs. Existing saved results can be inspected without rerunning these cells.

## Evaluation Metrics

- **Accuracy:** Number of correctly extracted fields, from 0 to 3.
- **Parse success rate:** Percentage of valid, schema-compliant responses.
- **Judge score:** Independent quality assessment from 1 to 25.
- **API cost:** Estimated using input and output token usage.
- **P50 latency:** Median extraction request latency.

## Results

The experiment produced 40 extraction results and 40 successful judge evaluations.

| Strategy | Average Accuracy | Judge Score | Parse Rate | Extraction Cost (USD) | P50 Latency (s) |
|---|---:|---:|---:|---:|---:|
| CoT | 2.9 / 3 | 24.9 / 25 | 100% | 0.000489 | 0.956 |
| Few-shot | 2.8 / 3 | 24.8 / 25 | 100% | 0.000693 | 1.079 |
| Structured | 2.8 / 3 | 24.8 / 25 | 100% | 0.000528 | 1.002 |
| Zero-shot | 2.8 / 3 | 24.8 / 25 | 100% | 0.000402 | 1.130 |

### Key Observations

- CoT achieved the highest average extraction accuracy and judge score.
- CoT also had the lowest median latency in the latest run.
- Zero-shot had the lowest extraction cost.
- All four strategies achieved a 100% parsing success rate.
- The accuracy and judge-score differences were small across the four strategies.

The results are based on 10 job descriptions, so the observed differences should be treated as indicative rather than statistically conclusive.

Detailed results are available in the `results/` directory.

## Deliverables

- `mp1_prompt_lab.ipynb` – main experiment notebook
- `src/` – reusable Python modules
- `results/judged_results.csv` – detailed extraction and judge results
- `results/strategy_comparison.csv` – strategy-wise comparison
- `mp1_writeup.md` – experiment findings and reflection