# MP1 – Reflection

### 1. Which strategy won, and on what dimension?

Based on my experiment, **Chain of Thought (CoT) performed slightly better in terms of extraction accuracy**. It achieved an average accuracy of 2.9 out of 3 and a judge score of 24.9 out of 25. The other three strategies scored 2.8 out of 3.

However, CoT was not the best in every area. Zero-shot had the lowest extraction cost and the fastest response time, with a p50 latency of 1.132 seconds. All four strategies also achieved a 100% parsing success rate.

So, I would choose CoT when accuracy is the main priority and Zero-shot when cost and speed are more important.

### 2. What surprised you?

What surprised me most was how similar the results were across all four strategies. I initially expected Few-shot prompting to perform better because it provides examples to the model. However, it did not show any clear improvement over Zero-shot prompting.

I also realised that a response can contain valid JSON and still have incorrect information. This is why checking only the response format is not enough. We also need to compare the extracted values against the expected results.

Another useful learning was that small formatting differences, such as extra punctuation in company names, can affect strict accuracy. To handle this, I added a normalization step to the evaluation code.

### 3. For your capstone domain, which strategy would you reach for first?

For my FinGuard AI capstone project, I would start with **Structured prompting**. The project involves monitoring financial data pipelines, identifying data quality issues and generating outputs that other agents and services can use.

I think structured prompts, along with Pydantic validation, will help maintain consistent outputs. For more complex tasks, such as finding the possible root cause of a failed production batch, I would also try CoT.

### 4. If you had another day, what would you try next?

I would test the prompts on a larger and more varied dataset. I would include more difficult examples, such as unclear job titles, multiple company references and different ways of expressing experience requirements.

I would also compare the original CoT prompt with my improved CoT V2 version to see whether the additional instructions actually improve accuracy.

Finally, I would compare strict accuracy with normalized accuracy to understand how much of the difference comes from actual extraction mistakes versus simple formatting issues.

I also created a revised version of the Chain-of-Thought prompt (CoT V2), with clearer extraction instructions, better handling of ambiguous experience requirements, and an additional verification step. I did not include it in the main experiment, but testing it against the original CoT prompt would be a useful next step to see whether these changes improve extraction accuracy.