import gradio as gr

from url_summarizer.scraper import scrape_source
from url_summarizer.summarizer import summarize_text


def handle_summarize_click(source_input: str, generate_actions_choice: str) -> tuple[str, str]:
    """Controller triggered by the Summarize button. Returns (summary_md, action_items_md)."""
    include_actions = generate_actions_choice == "Yes"

    try:
        cleaned_text = scrape_source(source_input)
        result = summarize_text(cleaned_text, include_action_items=include_actions)

        summary_md = f"### Summary\n{result.summary}"

        if not include_actions:
            actions_md = ""
        elif result.action_items:
            bullets = "\n".join(f"- {item}" for item in result.action_items)
            actions_md = f"### Action Items\n{bullets}"
        else:
            actions_md = "### Action Items\n*No specific action items identified.*"

        return summary_md, actions_md

    except Exception as exc:
        return f"**Error:** {exc}", ""


def build_ui() -> gr.Blocks:
    """Constructs and returns the Gradio Blocks interface."""
    with gr.Blocks(title="URL & File Summarizer") as demo:
        gr.Markdown("# Web & Local File Summarizer")
        gr.Markdown(
            "Enter a web URL (`https://...`) or a local HTML/text file path (`/path/to/file.html`) "
            "to extract content and generate a structured summary using `openai/gpt-oss-20b`."
        )

        with gr.Row():
            source_box = gr.Textbox(
                label="Web URL or Local File Path",
                placeholder="https://example.com or /Users/you/Documents/page.html",
                scale=4,
            )
            action_items_radio = gr.Radio(
                choices=["Yes", "No"],
                value="Yes",
                label="Generate action items",
                scale=1,
            )
            summarize_btn = gr.Button("Summarize", variant="primary", scale=1)

        with gr.Row():
            summary_output = gr.Markdown(label="Summary")
            actions_output = gr.Markdown(label="Action Items")

        summarize_btn.click(
            fn=handle_summarize_click,
            inputs=[source_box, action_items_radio],
            outputs=[summary_output, actions_output],
        )

    return demo


if __name__ == "__main__":
    app = build_ui()
    app.launch()
