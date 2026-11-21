# MP1 – Prompt Strategy Comparison

## Objective and Evaluation Setup

This experiment compares four prompting strategies—Zero-shot, Few-shot, Structured, and Chain-of-Thought (CoT)—for extracting **company name**, **job role**, and **minimum required years of experience** from 10 job-posting snippets. Each strategy was run on the same 10 snippets, giving **40 extraction results**. The outputs were evaluated against the golden dataset and independently reviewed using an LLM-as-a-Judge, giving **40 judge evaluations**.

The extraction model was `gpt-4o-mini`, and the judge model was `gpt-4o`. Temperature was set to `0.0`.

## Strategy Comparison

| Prompting Strategy | Avg. Strict Accuracy (out of 3 fields) | Normalized Accuracy (out of 3) | Parsing Success | Avg. Judge Score (out of 25) | Extraction Cost (USD, 10 records) | Median Latency (s) |
|---|---:|---:|---:|---:|---:|---:|
| Chain-of-Thought (CoT) | **2.9** | 3.0 | 100% | **24.9** | $0.00048900 | **0.956** |
| Few-shot | 2.8 | 3.0 | 100% | 24.8 | $0.00069270 | 1.079 |
| Structured | 2.8 | 3.0 | 100% | 24.8 | $0.00052770 | 1.002 |
| Zero-shot | 2.8 | 3.0 | 100% | 24.8 | **$0.00040170** | 1.130 |

*Accuracy is the average number of exact-match fields correct per record (0–3). Normalized accuracy accounts for harmless formatting differences. Parsing success is the proportion of outputs successfully parsed into the required schema. Cost is the sum of extraction costs for the 10 records under each strategy. Latency is the median extraction latency, as reported by the latest notebook run.*

## Experiment Cost

- Total extraction cost: **$0.00211110**
- Total judge cost: **$0.05472000**
- Total experiment cost: **$0.05683110**

Judge evaluation accounts for most of the measured cost in this experiment. The cost totals cover the recorded 40 extraction calls and 40 judge calls, not earlier development or test calls.

## Key Findings

- **CoT had the highest strict-match accuracy** (2.9/3) and highest average judge score (24.9/25). Its advantage was small: the other three strategies averaged 2.8/3 and 24.8/25.
- **CoT also had the lowest median latency** in this latest run at 0.956 seconds. Zero-shot's median latency was 1.130 seconds.
- **Zero-shot was the most economical extraction strategy**, with a total cost of $0.00040170 for 10 records. Few-shot was the most expensive at $0.00069270.
- **All strategies had 100% parsing success.** All 40 extraction outputs parsed successfully, and all 40 judge evaluations completed without errors.
- **Normalized accuracy was 3.0/3 for every strategy.** Strict-match differences were caused by company-name punctuation/formatting rather than substantive extraction mistakes.
- Few-shot prompting did not improve measured accuracy over Zero-shot in this small dataset, and it had the highest extraction cost.

## Error and Edge-Case Analysis

| Snippet | Strategies affected | Field | Observed difference | Impact |
|---|---|---|---|---|
| J02 | Zero-shot, Few-shot, Structured | Company | `Northwind Ltd.` vs golden answer `Northwind Ltd` (final period difference). CoT matched the golden answer. | Strict accuracy counted the field as incorrect for the three listed strategies; normalized accuracy counted it as correct. |
| J08 | All four strategies | Company | `Wonka Confectionery Ltd.` vs golden answer without the final period. | Strict accuracy counted the company field as incorrect; normalized accuracy counted it as correct. |
| J10 | All four strategies | Experience | The posting did not specify minimum experience; all strategies returned `null`. | Correct missing-value handling; no unsupported value was invented. |

These discrepancies are formatting-related rather than substantive extraction errors. J10 is an important null-value test: returning `null` was correct because the snippet did not provide an experience requirement.

## Conclusion and Recommendation

For this task and dataset, **CoT is the strongest overall choice**, with the highest strict accuracy and judge score, and the lowest median latency in the latest run. Its advantage in accuracy and judge score is marginal. **Zero-shot is the best choice when minimizing extraction cost is the priority**, since it had the lowest cost while matching the other strategies on normalized accuracy and parsing success.

The results are based on only 10 snippets and should be considered indicative, not statistically conclusive. A larger dataset with more ambiguous postings, varied company-name formats, and missing or implicit experience requirements would provide a stronger comparison. Future evaluation should report both strict and normalized accuracy to distinguish true extraction errors from harmless formatting differences.
