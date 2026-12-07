
import os
from groq import Groq


def generate_business_narrative(insights):
    """
    Generate an approximately 200-word business narrative
    from exactly five analytical insights.
    """

    if not isinstance(insights, list) or len(insights) != 5:
        raise ValueError("Exactly 5 data insights are required.")

    if not all(isinstance(i, str) and i.strip() for i in insights):
        raise ValueError("All five insights must be non-empty strings.")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable is missing.")

    client = Groq(api_key=api_key)

    insights_text = "\n".join(
        f"{index + 1}. {insight}"
        for index, insight in enumerate(insights)
    )

    prompt = f"""
You are a senior business data analyst.

Analyze the following five verified analytical insights:

{insights_text}

Write an executive business narrative of approximately 200 words.

Structure:
1. Executive overview
2. Major business findings
3. Opportunities and risks
4. Actionable business recommendations
5. Expected business impact

Requirements:
- Use simple professional language.
- Base findings only on the supplied insights.
- Never invent numbers, facts or business results.
- Separate observed findings from proposed actions.
- Make recommendations practical and specific.
- Target approximately 200 words.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert business intelligence "
                    "and strategic analytics consultant."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=500
    )

    return response.choices[0].message.content.strip()


if __name__ == "__main__":

    sample_insights = [
        "Electronics generated the highest revenue.",
        "Karnataka recorded strong sales performance.",
        "Sales increased during the final quarter.",
        "Furniture showed lower revenue than Electronics.",
        "Clothing has potential for cross-selling."
    ]

    try:
        narrative = generate_business_narrative(sample_insights)

        print("\n========== AI BUSINESS NARRATIVE ==========\n")
        print(narrative)
        print("\n===========================================\n")

    except Exception as error:
        print("Narrative generation failed:", error)
