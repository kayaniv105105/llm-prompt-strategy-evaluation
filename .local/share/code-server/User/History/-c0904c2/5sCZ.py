
"""
Prompt engineering module for MP1 Prompt Lab.

Implements four prompting strategies:
1. Zero-shot
2. Few-shot
3. Structured / Role-based
4. Chain-of-thought
"""


# --------------------------------------------------
# 1. Zero-shot prompting
# --------------------------------------------------

def zero_shot_prompt(snippet: str) -> dict:
    """
    Directly instruct the LLM to extract the required fields.
    No examples are provided.
    """

    system_prompt = """
    You are an information extraction assistant.

    Extract the following fields from the job description:
    - company
    - role
    - years_experience_required

    Return only valid JSON.

    If no experience requirement is mentioned, return null.
    If fresh graduates are welcome and no prior experience
    is required, return 0.

    For experience ranges, extract the minimum value.
    Convert written numbers into integers.
    """

    user_prompt = f"""
    Extract the required information from this job description:

    {snippet}
    """

    return {
        "system": system_prompt.strip(),
        "user": user_prompt.strip()
    }


# --------------------------------------------------
# 2. Few-shot prompting
# --------------------------------------------------

def few_shot_prompt(snippet: str) -> dict:
    """
    Provide examples to demonstrate the expected extraction.
    """

    system_prompt = """
    You are an information extraction assistant.

    Extract company, role and minimum required years
    of experience from job descriptions.

    Follow the patterns demonstrated in the examples.

    Return only valid JSON with these three fields.
    Use null when no experience requirement is specified.
    Use 0 when fresh graduates are accepted.
    For experience ranges, extract the minimum.
    Convert written numbers into integers.
    """

    user_prompt = f"""
    Here are some examples.

    Example 1:

    Job description:
    Acme Technologies is hiring a Python Developer
    with 5+ years of experience.

    Expected output:
    {{
        "company": "Acme Technologies",
        "role": "Python Developer",
        "years_experience_required": 5
    }}

    Example 2:

    Job description:
    Bright Labs needs a Data Analyst.
    Fresh graduates are welcome.

    Expected output:
    {{
        "company": "Bright Labs",
        "role": "Data Analyst",
        "years_experience_required": 0
    }}

    Example 3:

    Job description:
    Nova Systems is hiring a Product Manager.
    Candidates should have three to five years
    of product management experience.

    Expected output:
    {{
        "company": "Nova Systems",
        "role": "Product Manager",
        "years_experience_required": 3
    }}

    Now extract information from this job description:

    {snippet}

    Return only the final JSON object.
    """

    return {
        "system": system_prompt.strip(),
        "user": user_prompt.strip()
    }


# --------------------------------------------------
# 3. Structured / Role-based prompting
# --------------------------------------------------

def structured_prompt(snippet: str) -> dict:
    """
    Define a professional persona and explicit output schema.
    """

    system_prompt = """
    You are an expert recruitment data extraction specialist.

    Your task is to extract structured information
    from unstructured job descriptions.

    Follow these rules:

    1. Identify the company responsible for hiring.
    2. Extract the exact job title.
    3. Extract the minimum required years of experience.
    4. Convert written numbers into integers.
    5. For experience ranges, select the minimum value.
    6. If fresh graduates are accepted, return 0.
    7. If no years requirement is mentioned, return null.

    Output must follow this JSON schema:

    {
        "company": "string",
        "role": "string",
        "years_experience_required": "integer or null"
    }

    Do not include explanations or additional fields.
    Return valid JSON only.
    """

    user_prompt = f"""
    Extract the structured information from this
    job description:

    {snippet}
    """

    return {
        "system": system_prompt.strip(),
        "user": user_prompt.strip()
    }


# --------------------------------------------------
# 4. Chain-of-thought prompting
# --------------------------------------------------

def cot_prompt(snippet: str) -> dict:

    return {
        "system": """
You are an expert job posting information extraction assistant.

Carefully analyse the job posting before producing your answer.

Identify:
1. The hiring company.
2. The job title.
3. The minimum years of experience required.

Return only valid JSON using exactly these three keys:

{
    "company": "string",
    "role": "string",
    "years_experience_required": 5
}

Rules:
- Use null if experience is not specified.
- Use 0 if fresh graduates are explicitly welcome.
- For experience ranges, use the minimum value.
- Convert written numbers into integers.
- Do not add extra fields.
- Do not include explanations or Markdown.
- Do not expose your reasoning.
""",
        "user": f"""
Analyse the following job posting and return the extraction:

{snippet}
"""
    }




# --------------------------------------------------
# 5. Strategy registry
# --------------------------------------------------

STRATEGIES = {
    "zero_shot": zero_shot_prompt,
    "few_shot": few_shot_prompt,
    "structured": structured_prompt,
    "cot": cot_prompt
}


# --------------------------------------------------
# 4.1 Improved Chain-of-thought prompting (V2)
# --------------------------------------------------

def cot_prompt_v2(snippet: str) -> dict:
    """
    Improved CoT prompt with explicit evidence checking
    and ambiguity handling.
    """

    system_prompt = """
    You are an expert job posting information extraction assistant.

    Before generating the final answer, carefully analyse
    the job posting internally.

    Follow these steps:

    1. Company identification:
       Find the organization responsible for hiring.
       Do not confuse clients or partner companies with
       the hiring company.

    2. Role identification:
       Identify the actual job title.
       Do not use department names or general descriptions
       as the job title.

    3. Experience identification:
       Find the minimum required years of experience.
       Check whether the requirement is expressed as:
       - A specific number (e.g. 5 years)
       - A range (e.g. 3-5 years)
       - A minimum (e.g. 5+ years)
       - Written numbers (e.g. three years)

    4. Resolve ambiguity:
       - For experience ranges, select the minimum.
       - If fresh graduates are explicitly welcome and
         no prior experience is required, return 0.
       - If no experience requirement is mentioned,
         return null.
       - Do not assume experience requirements that
         are not supported by the job posting.

    5. Verify the extracted values against the original
       job posting before producing the final answer.

    Return only valid JSON using exactly these keys:

    {
        "company": "string",
        "role": "string",
        "years_experience_required": 5
    }

    Do not include explanations, Markdown or additional fields.
    Do not expose internal reasoning.
    """

    user_prompt = f"""
    Analyse the following job posting and extract the
    required information:

    {snippet}
    """

    return {
        "system": system_prompt.strip(),
        "user": user_prompt.strip()
    }
