# MP1 – Reflection

### 1. Which strategy won, and on what dimension?

In my latest experiment, **Chain of Thought (CoT) performed slightly better on strict extraction accuracy**, achieving an average of 2.9 out of 3 and a judge score of 24.9 out of 25. The other three strategies scored 2.8 out of 3 and 24.8 out of 25.

CoT also had the lowest median latency in this run (0.956 seconds). Zero-shot was the most cost-efficient strategy, with a total extraction cost of $0.00040170 for the 10 records. All four strategies achieved 100% parsing success and 3.0/3 normalized accuracy.

Therefore, I would choose CoT when accuracy and response latency are priorities, and Zero-shot when minimizing cost is more important.

### 2. What surprised you?

I was surprised by how similar the results were across all four strategies. I initially expected Few-shot prompting to perform better because it provides examples, but it did not show a measurable improvement over Zero-shot in this experiment and had the highest extraction cost.

Most strict-match discrepancies were related to company-name punctuation in J02 and J08, rather than incorrect extraction of the company, role, or experience. This highlighted how formatting differences can affect strict accuracy even when the extracted information is semantically correct.

Another important observation was J10, where the job description did not specify a minimum experience requirement. All four strategies correctly returned `null` instead of inventing a number. This was a useful test of missing-information handling.

### 3. For your capstone domain, which strategy would you reach for first?

For my FinGuard AI capstone project, I would start with **Structured prompting**. The project involves monitoring financial data pipelines, identifying data quality issues, and generating outputs that other agents and services can use.

Structured prompts, along with Pydantic validation, can help maintain consistent outputs. For more complex tasks, such as identifying possible root causes of a failed production batch, I would also experiment with CoT.

### 4. If you had another day, what would you try next?

I would test the prompts on a larger and more varied dataset, including unclear job titles, multiple company references, and different ways of expressing experience requirements.

I would also test a revised Chain-of-Thought prompt (CoT V2), with clearer extraction instructions, better handling of ambiguous experience requirements, and an additional verification step. Comparing it with the original CoT prompt would help determine whether these changes improve extraction accuracy.

Finally, I would continue comparing strict accuracy with normalized accuracy to distinguish actual extraction mistakes from harmless formatting differences.
