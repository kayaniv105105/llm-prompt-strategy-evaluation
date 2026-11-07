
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
    """
    Ask the model to carefully reason through the extraction
    before producing the final structured response.
    """

    system_prompt = """
    You are a careful job description analysis assistant.

    Analyze the job description step by step before
    producing the final extraction.

    Consider the following:
    1. Identify the hiring company.
    2. Identify the exact job title.
    3. Locate the experience requirement.
    4. Interpret approximate or written numbers.
    5. For experience ranges, select the minimum.
    6. Distinguish zero experience from missing information.

    Use null if no experience requirement is specified.
    Use 0 if fresh graduates are accepted.

    Return only the final valid JSON object.
    Do not include your internal reasoning.
    """

    user_prompt = f"""
    Carefully analyse this job description and extract
    the required fields:

    {snippet}
    """

    return {
        "system": system_prompt.strip(),
        "user": user_prompt.strip()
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
