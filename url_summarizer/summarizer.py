from shared.llm_client import get_groq_client
from url_summarizer.models import SummaryResult

MODEL_NAME = "openai/gpt-oss-20b"
MAX_INPUT_CHARS = 30_000


def summarize_text(cleaned_text: str, include_action_items: bool = True) -> SummaryResult:
    """Sends cleaned text to Groq's openai/gpt-oss-20b model and returns a parsed SummaryResult."""
    client = get_groq_client()
    truncated_text = cleaned_text[:MAX_INPUT_CHARS]

    if include_action_items:
        system_prompt = (
            "You analyze the contents of a website and give a short, friendly summary. "
            "Ignore navigation menus. Put only the high-level overview in the summary field "
            "(formatted in markdown) and put all actionable next steps exclusively in the "
            "action_items list—do not repeat action items inside the summary."
        )
        user_prompt = f"Summarize the following content and extract action items:\n\n{truncated_text}"
    else:
        system_prompt = (
            "You analyze the contents of a website and give a short, friendly summary. "
            "Ignore navigation menus. Do not generate any action items (leave action_items as null). "
            "Use markdown formatting inside the summary field."
        )
        user_prompt = f"Summarize the following content:\n\n{truncated_text}"

    response = client.beta.chat.completions.parse(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format=SummaryResult,
        temperature=0.2,
    )

    result = response.choices[0].message.parsed
    if not result:
        raise RuntimeError("Model failed to return a parsed SummaryResult.")

    return result
