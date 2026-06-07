import google.generativeai as genai

from config import GEMINI_API_KEY

genai.configure(
    api_key=GEMINI_API_KEY
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def generate_genai_innovations(

    idea,

    patents,

    papers,

    gaps

):

    patent_text = ""

    for patent in patents:

        patent_text += (
            patent["title"] + "\n"
        )

    paper_text = ""

    for paper in papers:

        paper_text += (
            paper["title"] + "\n"
        )

    gap_text = ", ".join(

        gaps[
            "identified_gaps"
        ]
    )

    prompt = f"""

You are an expert startup
innovation consultant.

Startup Idea:
{idea}

Similar Patents:
{patent_text}

Related Research Papers:
{paper_text}

Innovation Gaps:
{gap_text}

Generate:

1. Three highly innovative startup ideas.

2. Explain why each idea is novel.

3. Explain commercialization potential.

Return structured output.

"""

    try:

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception:

        recommendations = ""

        for gap in gaps["identified_gaps"]:

            recommendations += (
                f"- {idea} with {gap}\n"
            )

        return f"""
AI Innovation Recommendations

Generated from Innovation Gap Analysis:

{recommendations}

Gemini quota exceeded.
Fallback innovation engine used.
"""