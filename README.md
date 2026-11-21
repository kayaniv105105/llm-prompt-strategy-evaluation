# LLM Prompt Strategy Evaluation

An experimental comparison of **Zero-shot, Few-shot, Structured, and Chain-of-Thought (CoT) prompting** for structured information extraction using Large Language Models.

## Overview

This project evaluates how different prompt engineering strategies affect the performance of an LLM when extracting structured information from job descriptions.

The experiment focuses on extracting:

- Company name
- Job role
- Minimum required years of experience

Four prompting strategies are evaluated using the same dataset and model configuration. Their performance is compared using extraction accuracy, output parsing success, LLM-as-a-Judge scores, API cost, and response latency.

The objective is to understand the trade-offs between **accuracy, consistency, cost, and latency** when selecting prompting strategies for real-world LLM applications.

## Prompting Strategies

| Strategy | Description |
|---|---|
| Zero-shot | Performs extraction using instructions without examples |
| Few-shot | Uses examples to guide the model's extraction behavior |
| Structured | Uses explicit role-based instructions and structured output expectations |
| Chain-of-Thought (CoT) | Encourages step-by-step reasoning before producing the extraction result |

## Experimental Setup

| Parameter | Configuration |
|---|---|
| Extraction model | `gpt-4o-mini` |
| Judge model | `gpt-4o` |
| Temperature | `0.0` |
| Dataset | 10 job-description snippets |
| Prompting strategies | 4 |
| Extraction calls | 40 |
| Judge evaluations | 40 |
| Maximum concurrency | 5 |

Each strategy was evaluated against the same 10 job-description snippets using a golden dataset for reference-based evaluation.

## Evaluation Metrics

The strategies were evaluated across five dimensions:

- **Strict Accuracy:** Exact-match correctness of extracted fields.
- **Normalized Accuracy:** Accuracy after accounting for harmless formatting differences.
- **Parsing Success Rate:** Percentage of responses successfully parsed into the required structured schema.
- **LLM-as-a-Judge Score:** Independent evaluation of extraction quality.
- **Cost and Latency:** API cost and median response latency for each strategy.

## Results

| Strategy | Avg. Accuracy (3 fields) | Judge Score (25) | Parse Rate | Extraction Cost | P50 Latency |
|---|---:|---:|---:|---:|---:|
| Chain-of-Thought (CoT) | **2.9** | **24.9** | 100% | $0.000489 | **0.956 s** |
| Few-shot | 2.8 | 24.8 | 100% | $0.000693 | 1.079 s |
| Structured | 2.8 | 24.8 | 100% | $0.000528 | 1.002 s |
| Zero-shot | 2.8 | 24.8 | 100% | **$0.000402** | 1.130 s |

### Key Findings

- **CoT achieved the highest strict-match accuracy** and the highest average judge score.
- **CoT had the lowest median latency** in the latest experimental run.
- **Zero-shot was the most cost-efficient strategy**, with the lowest extraction cost.
- All four strategies achieved **100% parsing success**.
- All four strategies achieved **3.0/3 normalized accuracy**, indicating that strict-match differences were primarily caused by formatting variations rather than substantive extraction errors.
- Few-shot prompting did not demonstrate a measurable accuracy improvement over Zero-shot in this experiment despite having the highest extraction cost.

### Overall Recommendation

For this experiment, CoT provided the strongest overall results when considering accuracy, judge score, and latency. Zero-shot remains a practical option when minimizing API cost is the primary objective.

The differences between strategies were relatively small, and the experiment was conducted on only 10 snippets. Therefore, the results should be considered indicative rather than statistically conclusive.

## Technology Stack

- **Python**
- **OpenAI API**
- **AsyncOpenAI**
- **asyncio**
- **Pydantic**
- **Pandas**
- **Jupyter Notebook**
- **JSONL**

## Project Structure

```text
llm-prompt-strategy-evaluation/
├── mp1_prompt_lab.ipynb
├── mp1_comparison.md
├── mp1_writeup.md
└── MP1_PromptLab/
    ├── README.md
    ├── requirements.txt
    ├── data/
    │   ├── job_snippets.jsonl
    │   └── golden_set.jsonl
    ├── learner/
    │   ├── MP1_FAQ.md
    │   └── MP1_Starter_Template.ipynb
    ├── results/
    │   ├── judged_results.csv
    │   └── strategy_comparison.csv
    └── src/
        ├── config.py
        ├── cost_tracker.py
        ├── data_loader.py
        ├── evaluation.py
        ├── llm_client.py
        ├── llm_judge.py
        ├── prompts.py
        ├── runner.py
        └── schemas.py
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/llm-prompt-strategy-evaluation.git
cd llm-prompt-strategy-evaluation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

**Windows**

```powershell
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r MP1_PromptLab/requirements.txt
```

### 4. Configure the OpenAI API key

Set your API key as an environment variable.

**Windows PowerShell**

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

**Linux/macOS**

```bash
export OPENAI_API_KEY="your-api-key"
```

> Never commit API keys, credentials, or other sensitive information to GitHub.

### 5. Run the experiment

Open `mp1_prompt_lab.ipynb` in Jupyter Notebook or VS Code and execute the notebook cells in order.

The experiment performs:

1. Dataset loading and validation
2. Execution of four prompting strategies
3. Structured output parsing and validation
4. Golden-set evaluation
5. Cost and latency measurement
6. LLM-as-a-Judge evaluation
7. Results aggregation and export

> Running the experiment makes API calls and may incur costs. Existing CSV results are included for reference and can be inspected without rerunning the experiment.

## Results and Analysis

Detailed experimental analysis is available in:

- [`mp1_comparison.md`](mp1_comparison.md) — detailed comparison, metrics, error analysis, and conclusions
- [`mp1_writeup.md`](mp1_writeup.md) — reflection on findings, strategy selection, and future experiments
- `results/strategy_comparison.csv` — aggregated strategy metrics
- `results/judged_results.csv` — detailed extraction and judge evaluation results

## Limitations

- The evaluation dataset contains only 10 job-description snippets.
- Results may not generalize to other domains or datasets.
- Strict-match accuracy can penalize harmless formatting differences.
- LLM-as-a-Judge scores may introduce evaluator bias.
- API latency and cost may vary depending on model availability, infrastructure, and token usage.

## Future Work

Potential improvements include:

- Expanding the dataset with more diverse and ambiguous job descriptions
- Testing additional prompting strategies
- Evaluating multiple prompt variations within each strategy
- Adding automated normalization for company names and job titles
- Testing extraction performance across different LLMs
- Evaluating prompt robustness on missing, ambiguous, and conflicting information
- Comparing strict accuracy with semantic or normalized evaluation

## Author

**Vinayak Rane**

This project was developed as part of an LLM Prompt Engineering mini-project focused on experimentation, evaluation, and evidence-based prompt strategy selection.
