from pydantic import BaseModel, ConfigDict, Field

class SummaryResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    summary: str = Field(
        description="A short, friendly overview of the content in markdown. Do NOT include action items or next steps here."
    )
    action_items: list[str] | None = Field(
        default=None,
        description="Key takeaways or actionable next steps if requested; otherwise null.",
    )
