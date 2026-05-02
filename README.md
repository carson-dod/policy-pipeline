# Policy Pipeline

An AI-assisted workflow that transforms long-form policy and energy articles into structured, decision-ready intelligence briefs.

## What It Does

Most policy and research content is long, dense, and hard to act on quickly. This pipeline solves that by running articles through a multi-step AI prompt system that extracts what actually matters:

- **Summary** — core issue and why it matters in 3-5 sentences
- **Key Themes & Facts** — main trends, data points, and stakeholders
- **Implications & Risks** — decision-relevant takeaways for analysts and policymakers

## Why Multi-Step

Instead of one "summarize this" prompt, the pipeline uses three specialized prompts in sequence — each with a distinct role. This produces more consistent, structured outputs than a single prompt and makes it easy to swap or refine individual stages without rebuilding the whole system.

## Project Structure
policy-pipeline/
├── inputs/          # Drop .txt articles here
├── outputs/         # Structured .md briefs saved here
├── pipeline.py      # Main script
├── requirements.txt
└── .env             # API key (not committed)

## How To Run

1. Clone the repo
2. Install dependencies:
pip install -r requirements.txt

3. Add your Anthropic API key to a `.env` file:
ANTHROPIC_API_KEY=your-key-here

4. Drop `.txt` articles into the `inputs/` folder
5. Run:
python3 pipeline.py

6. Find your structured briefs in `outputs/`

## Example Output

Each article produces a brief like this:

Analysis: ai_regulation_2026.txt
Summary
The article examines an emerging conflict between the Trump administration and US
states over AI regulation. Following Congress's failure to pass federal AI legislation...
Themes & Facts
KEY THEMES:

Federal-state conflict over AI regulatory authority
Political polarization around AI regulation
Growing public pressure for AI safety measures

IMPORTANT FACTS:

In 2025, state legislators introduced more than 1,000 AI bills
Trump's executive order directs Commerce to withhold broadband funding from states with "onerous" AI laws
Google and Character Technologies settled lawsuits with families of teenagers who died after interacting with AI chatbots

STAKEHOLDERS:

State governments (California, New York) pushing for regulatory authority
Tech industry (OpenAI, Google, Meta) seeking minimal regulation
Child safety advocates and affected families demanding accountability

Implications & Risks
IMPLICATIONS:

Federal-state legal battles will create compliance uncertainty across jurisdictions
Child safety is the most viable pathway for bipartisan AI legislation
States dependent on federal broadband funding face a strategic tradeoff

KEY RISK:
Constitutional basis for federal preemption of state AI laws via executive action remains untested

## Domain Focus

Articles cover the intersection of AI policy, energy infrastructure, and federal/state governance — domains where structured analysis directly supports faster, better-informed decision-making.

## Iteration Notes

| Version | Change | Reason |
|---|---|---|
| v1 | Single summarization prompt | Baseline |
| v2 | Split into 3 specialized prompts | Improved structure and consistency |
| v3 | Added explicit format instructions | Eliminated unstructured responses |
| v4 | Moved API key to .env | Security best practice |