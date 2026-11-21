# MP1 – Prompt Strategy Comparison

## Objective and Evaluation Setup

This experiment compares four prompting strategies—Zero-shot, Few-shot, Structured, and Chain-of-Thought (CoT)—for extracting **company name**, **job role**, and **minimum required years of experience** from 10 job-posting snippets. Each strategy was run on the same 10 snippets, giving **40 extraction results**. The outputs were evaluated against the golden dataset and independently reviewed using an LLM-as-a-Judge, giving **40 judge evaluations**.

The extraction model was `gpt-4o-mini`, and the judge model was `gpt-4o`. Temperature was set to `0.0`.

## Strategy Comparison

| Prompting Strategy | Avg. Strict Accuracy (out of 3 fields) | Parsing Success | Avg. Judge Score (out of 25) | Extraction Cost (USD, total for 10 records) | Median Latency (s) |
|---|---:|---:|---:|---:|---:|
| Chain-of-Thought (CoT) | **2.9** | 100% | **24.9** | $0.000489 | 1.170 |
| Few-shot | 2.8 | 100% | 24.8 | $0.000693 | 1.224 |
| Structured | 2.8 | 100% | 24.8 | $0.000528 | 1.225 |
| Zero-shot | 2.8 | 100% | 24.8 | **$0.000402** | **1.132** |

*Accuracy is the average number of exact-match fields correct per record (0–3). Parsing success is the proportion of outputs successfully parsed into the required schema. Cost is the sum of extraction costs for the 10 records under each strategy. Latency is the median extraction latency.*

## Key Findings

- **CoT achieved the highest strict-match accuracy** at 2.9/3 fields on average and the highest judge score (24.9/25). Its advantage was small: the other three strategies averaged 2.8/3 and 24.8/25.
- **Zero-shot was the most economical and fastest option** in this run, with a total extraction cost of $0.000402 and a median latency of 1.132 seconds.
- **All strategies had a 100% parsing success rate.** All 40 extraction outputs were parsed successfully, and there were no extraction or judge errors recorded.
- **Normalized accuracy was 3.0/3 for every strategy.** The strict-match differences were caused by company-name punctuation/formatting, rather than incorrect identification of the company, job role, or experience requirement. This suggests that normalization can make evaluation more representative of semantic correctness, while strict matching remains useful for detecting output consistency.
- Few-shot prompting did not improve measured accuracy over Zero-shot in this small dataset, and it had the highest extraction cost and a slightly slower median latency.

## Error and Edge-Case Analysis

| Snippet | Strategies affected | Field | Observed difference | Impact |
|---|---|---|---|
| J02 | Zero-shot, Few-shot, Structured | Company | Output was `Northwind Ltd.` while the golden answer omitted the final period (`Northwind Ltd`). | Strict accuracy counted the company field as incorrect; normalized accuracy counted it as correct. |
| J08 | All four strategies | Company | Output was `Wonka Confectionery Ltd.` while the golden answer omitted the final period. | Strict accuracy counted the company field as incorrect; normalized accuracy counted it as correct. |
| J10 | All four strategies | Experience | The posting did not state a minimum experience requirement; every strategy returned `null`. | Correct handling of missing information; no unsupported value was invented. |

The errors were formatting-related company-name differences, not substantive extraction errors. J10 is an important null-value test: returning `null` was correct because the snippet did not provide the experience requirement.

## Conclusion and Recommendation

For this task and dataset, **CoT is the winner on strict accuracy and judge score**, although the margin is minimal. **Zero-shot is the practical choice when lower cost and faster responses are prioritized**, because it produced the same normalized accuracy and parsing success as the other strategies while using the least extraction cost and having the lowest median latency.

The results are based on only 10 snippets and should be considered indicative, not statistically conclusive. A larger dataset with more ambiguous postings, varied company-name formats, and missing or implicit experience requirements would provide a stronger comparison. Future evaluation should report both strict and normalized accuracy to distinguish true extraction errors from harmless formatting differences.
