import anthropic
import os
from datetime import datetime

from dotenv import load_dotenv

load_dotenv()

# --- CONFIG ---
INPUT_FOLDER = "inputs"
OUTPUT_FOLDER = "outputs"

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def call_claude(prompt, article):
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": f"{prompt}\n\n---\n\n{article}"}
        ]
    )
    return message.content[0].text

def summarize(article):
    prompt = """You are a policy analyst. Read the following article and write a concise 3-5 sentence summary. Focus on the core issue, what is happening, and why it matters. Be direct and clear. Do not include any headers or labels in your response, just the summary text."""
    return call_claude(prompt, article)

def extract_themes(article):
    prompt = """You are a policy analyst. Read the following article and extract:
- 3 key themes or trends
- 3 important facts or data points
- The main stakeholders involved

Format your response exactly like this:
KEY THEMES:
1.
2.
3.

IMPORTANT FACTS:
1.
2.
3.

STAKEHOLDERS:
1.
2.
3."""
    return call_claude(prompt, article)

def generate_takeaways(article):
    prompt = """You are a senior policy advisor. Read the following article and provide:
- 2-3 decision-relevant implications (what should a policymaker or analyst act on?)
- 1 key risk or uncertainty to watch

Format your response exactly like this:
IMPLICATIONS:
1.
2.
3.

KEY RISK:"""
    return call_claude(prompt, article)

def process_article(filename):
    filepath = os.path.join(INPUT_FOLDER, filename)
    with open(filepath, "r") as f:
        article = f.read()

    print(f"Processing: {filename}")

    summary = summarize(article)
    themes = extract_themes(article)
    takeaways = generate_takeaways(article)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_filename = f"{filename.replace('.txt', '')}_{timestamp}.md"
    output_path = os.path.join(OUTPUT_FOLDER, output_filename)

    with open(output_path, "w") as f:
        f.write(f"# Analysis: {filename}\n\n")
        f.write(f"## Summary\n{summary}\n\n")
        f.write(f"## Themes & Facts\n{themes}\n\n")
        f.write(f"## Implications & Risks\n{takeaways}\n")

    print(f"Output saved: {output_filename}")

def main():
    files = [f for f in os.listdir(INPUT_FOLDER) if f.endswith(".txt")]
    if not files:
        print("No .txt files found in inputs folder.")
        return
    for f in files:
        process_article(f)

if __name__ == "__main__":
    main()