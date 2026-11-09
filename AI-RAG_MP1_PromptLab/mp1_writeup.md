# MP1 – Reflection

### 1. Which strategy won, and on what dimension?

Based on my experiment, **Chain of Thought (CoT) performed slightly better in terms of extraction accuracy**. It achieved an average accuracy of 2.9 out of 3 and a judge score of 24.9 out of 25. The other three strategies scored 2.8 out of 3.

However, CoT was not the best in every area. Zero-shot had the lowest extraction cost and the fastest response time, with a p50 latency of 1.132 seconds. All four strategies also achieved a 100% parsing success rate.

So, I would choose CoT when accuracy is the main priority and Zero-shot when cost and speed are more important.

### 2. What surprised you?

One thing that surprised me was how similar the results were across all four strategies. I initially expected Few-shot prompting to perform better because it provides examples to the model. However, it did not show a measurable improvement over Zero-shot prompting in this experiment.

Looking at individual results, most of the strict matching errors were related to company-name formatting in J02 and J08, while the job titles and experience requirements were extracted correctly. This highlighted how small formatting differences can affect strict accuracy even when the model understands the information.

Another important observation was J10, where the job description did not specify a minimum experience requirement. All four strategies correctly returned `null` instead of inventing a number. This was a useful test of how well the prompts handled missing information and avoided hallucinations.

### 3. For your capstone domain, which strategy would you reach for first?

For my FinGuard AI capstone project, I would start with **Structured prompting**. The project involves monitoring financial data pipelines, identifying data quality issues and generating outputs that other agents and services can use.

I think structured prompts, along with Pydantic validation, will help maintain consistent outputs. For more complex tasks, such as finding the possible root cause of a failed production batch, I would also try CoT.

### 4. If you had another day, what would you try next?

I would test the prompts on a larger and more varied dataset. I would include more difficult examples, such as unclear job titles, multiple company references and different ways of expressing experience requirements.

I also created a revised version of the Chain-of-Thought prompt (CoT V2), with clearer extraction instructions, better handling of ambiguous experience requirements, and an additional verification step. I did not include it in the main experiment, but testing it against the original CoT prompt would be a useful next step to see whether these changes improve extraction accuracy.

Finally, I would compare strict accuracy with normalized accuracy to understand how much of the difference comes from actual extraction mistakes versus simple formatting issues.

