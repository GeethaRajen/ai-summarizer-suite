**AI Summarizer suite**

A modular Python suite built with Gradio, BeautifulSoup4, and Pydantic that scrapes content from web URLs or local HTML/text files and generates concise markdown summaries—with optional actionable takeaways—using Groq (openai/gpt-oss-20b).
```text
ai-summarizer-suite/
├── pyproject.toml              # Project dependencies managed by uv
├── .env                        # API keys (excluded from version control)
├── shared/                     # Namespace package for reusable utilities
│   └── llm_client.py           # Centralized OpenAI-compatible client factory (Groq / Gemini)
└── url_summarizer/
    ├── __init__.py
    ├── models.py               # Pydantic DTOs defining strict LLM output contracts
    ├── scraper.py              # Ingestion layer: fetches web/local HTML and strips boilerplate
    ├── summarizer.py           # Service layer: invokes Groq with Structured Outputs
    └── app.py                  # Presentation layer: Gradio UI and controller wiring

```
**Project Architecture**

The project follows a layered separation-of-concerns structure so shared LLM utilities can be reused across multiple small applications:
Show Code
Download diagram SVG

**Prerequisites**

• Python 3.12+
• uv for dependency and virtual environment management
• A Groq API Key (or Gemini API key if extending shared/llm_client.py)

**Setup & Installation**

1. Navigate to the project root:bash
cd ai-summarizer-suite
Use code with caution.
2. Install dependencies using uv:bash
uv add gradio pydantic beautifulsoup4 requests openai python-dotenv
Use code with caution.
3. Configure environment variables:
Create a .env file in the root directory and add your API key:env
GROQ_API_KEY=your_groq_api_key_here
Use code with caution.

**Running the Application**

Launch the Gradio web interface from the project root directory as a Python module:
bash
uv run python -m url_summarizer.app
Use code with caution.
Once started, open the local URL shown in your terminal (typically http://127.0.0.1:7860) in your browser.

**Usage**

1. Enter a Source: Paste a public web URL (https://example.com) or a local file path (/path/to/file.html or file:///path/to/file.html).
2. Toggle Action Items: Select Yes or No under Generate action items depending on whether you want extracted next steps alongside the summary.
3. Summarize: Click Summarize to scrape, clean, and analyze the content.

**Key Design Decisions**

• OpenAI-Compatible Wrapper: Uses the standard OpenAI Python SDK pointed at Groq's base URL (https://api.groq.com/openai/v1) via shared.llm_client.get_groq_client(), allowing seamless model or provider swaps without altering application logic.
• Structured Outputs with Pydantic: Enforces a strict SummaryResult schema (ConfigDict(extra="forbid")) via client.beta.chat.completions.parse() to guarantee predictable, type-safe responses.
• Noise Filtering: Automatically strips non-content HTML elements (`<script>`,` <style>`, `<nav>`, `<header>`, `<footer>`, `<aside>`) prior to LLM inference to reduce token usage and improve summary quality.
