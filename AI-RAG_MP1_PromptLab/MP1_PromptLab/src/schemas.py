from pydantic import BaseModel, Field, ConfigDict


class JobExtraction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    company: str = Field(description="Hiring company name")
    role: str = Field(description="Job title")
    years_experience_required: int | None = Field(
    ge=0,
    description="Minimum required experience in years, or None"
)


class JudgeEvaluation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    score: int = Field(
        ge=1,
        le=25,
        description="Overall extraction quality score from 1 to 25"
    )
    rationale: str = Field(
        description="Brief explanation of the score"
    )

