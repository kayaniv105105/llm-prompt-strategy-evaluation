# MP1 – Reflection

### 1. Which strategy won, and on what dimension?

Based on my results, **Chain of Thought (CoT) performed slightly better in terms of accuracy**. It achieved an average accuracy of 2.9 out of 3 and a judge score of 24.9 out of 25. The other three strategies scored 2.8 out of 3.

However, CoT was not the best in every area. Zero-shot had the lowest cost, while Structured prompting was the fastest, with a median response time of around 0.98 seconds. All four strategies achieved a 100% parsing success rate.

### 2. What surprised you?

One thing that surprised me was how similar the results were across all four strategies. I initially expected Few-shot prompting to perform better because it provides examples to the model. However, it did not show any real improvement over Zero-shot prompting.

Another interesting observation was that most of the extraction mistakes were related to company name formatting, such as extra punctuation, rather than incorrect job titles or experience requirements. This showed me that even when the model understands the information correctly, small formatting differences can affect the final accuracy.

### 3. For your capstone domain, which strategy would you reach for first?
For my FinGuard AI capstone project, I would start with Chain-of-Thought prompting. The project involves monitoring data pipelines and identifying issues such as missing files, incorrect record counts and pipeline failures. I think CoT could help the model analyse the available error information before identifying the possible root cause. I would also combine it with structured JSON output so the results can be easily used by other components.

### 4. If you had another day, what would you try next?

I would first increase the dataset size and include more difficult examples, especially ambiguous job descriptions and different ways of expressing experience requirements. I would also try another model and compare whether the results change significantly.

Another thing I would test is output normalization to handle small differences like extra punctuation. This would help me understand whether the model is actually extracting incorrect information or simply returning it in a slightly different format.