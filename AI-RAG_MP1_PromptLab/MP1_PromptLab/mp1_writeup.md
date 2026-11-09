# MP1 – Reflection

### 1. Which strategy won, and on what dimension?

Based on my results, **Chain of Thought (CoT) performed slightly better in terms of accuracy**. It achieved an average accuracy of 2.9 out of 3 and a judge score of 24.9 out of 25. The other three strategies scored 2.8 out of 3.

However, CoT was not the best in every area. Zero-shot had the lowest cost, while Structured prompting was the fastest, with a median response time of around 0.98 seconds. All four strategies achieved a 100% parsing success rate.

### 2. What surprised you?

One thing that surprised me was how similar the results were across all four strategies. I initially expected Few-shot prompting to perform better because it provides examples to the model. However, it did not show any real improvement over Zero-shot prompting.

Another interesting observation was that most of the extraction mistakes were related to company name formatting, such as extra punctuation, rather than incorrect job titles or experience requirements. This showed me that even when the model understands the information correctly, small formatting differences can affect the final accuracy.

### 3. For your capstone domain, which strategy would you reach for first?

For my FinGuard AI capstone project, I would start with **Structured prompting**. My project involves monitoring financial data pipelines, identifying data quality issues and generating structured outputs that can be consumed by other agents and services. Structured prompting, combined with Pydantic validation, would make it easier to maintain consistent outputs. For more complex cases, such as identifying the root cause of a failed production batch, I would also experiment with CoT.

### 4. If you had another day, what would you try next?

I would first increase the dataset size and include more difficult examples, especially ambiguous job descriptions and different ways of expressing experience requirements. I would also try another model and compare whether the results change significantly.

Another thing I would test is output normalization to handle small differences like extra punctuation. This would help me understand whether the model is actually extracting incorrect information or simply returning it in a slightly different format.