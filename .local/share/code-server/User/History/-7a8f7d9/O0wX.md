# MP1 – Prompt Strategy Comparison and Analysis

## 1. Experiment Overview

The objective of this experiment was to compare four prompting strategies for structured information extraction from job descriptions: Zero-shot, Few-shot, Structured and Chain-of-Thought (CoT) prompting.

A dataset of 10 job posting snippets and their corresponding golden reference records was used. Each strategy processed all 10 snippets using `gpt-4o-mini` with a temperature of 0.0, resulting in 40 extraction API calls. An independent evaluation was also performed using GPT-4o as an LLM judge.

## 2. Results and Key Findings

CoT achieved the highest average extraction accuracy of 2.9 out of 3, while Zero-shot, Few-shot and Structured prompting each achieved 2.8 out of 3.

All four strategies achieved a 100% parsing success rate, demonstrating consistent compliance with the expected JSON structure and Pydantic schema.

CoT also achieved the highest average judge score of 24.9 out of 25. However, the difference from the other strategies, which scored 24.8, was marginal.

In terms of efficiency, Structured prompting recorded the lowest p50 latency at 0.982 seconds, while Zero-shot prompting had the lowest extraction cost at approximately $0.000402 for 10 requests.

An interesting observation was that the extraction errors were mainly related to company-name formatting, particularly trailing punctuation, rather than incorrect job titles or experience requirements.

## 3. Winning Strategy

CoT was the best-performing strategy for extraction accuracy and judge score on this dataset. It is therefore the preferred approach when extraction quality is the primary objective.

However, Structured prompting may be preferable when latency is important, while Zero-shot prompting offers the lowest extraction cost. The results demonstrate that the best strategy depends on the application's priorities rather than accuracy alone.

## 4. Surprising Observation

Despite using different prompting approaches, all four strategies achieved a 100% parsing success rate and very similar judge scores. This suggests that the task was relatively straightforward for the selected model and that more elaborate prompting did not produce a substantial improvement.

## 5. Strategy for the Capstone Project

For the capstone project, I would initially use Structured prompting for predictable and clearly defined extraction tasks. CoT-style reasoning guidance can be evaluated for more complex cases involving ambiguous or implicit requirements.

The final choice should be driven by measured accuracy, latency and cost rather than assumptions about prompting techniques.

## 6. Next Experiment

The next experiment would increase the dataset size and include more challenging job descriptions containing experience ranges, ambiguous job titles, multiple company references and implicit experience requirements.

I would also compare strict exact-match accuracy with punctuation-normalized accuracy to understand the impact of formatting differences on extraction quality.