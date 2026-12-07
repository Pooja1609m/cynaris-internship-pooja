
import os
from groq import Groq


def generate_executive_summary(insights):
    """
    Generate a 200-word executive summary from five data insights.
    """

    if not insights or len(insights) != 5:
        raise ValueError("Exactly 5 data insights are required.")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable is missing.")

    client = Groq(api_key=api_key)

    insights_text = "\n".join(
        f"{index + 1}. {insight}"
        for index, insight in enumerate(insights)
    )

    prompt = f"""
    You are a professional business data analyst.

    Analyze these five data insights:

    {insights_text}

    Generate an executive summary of approximately 200 words.

    Include:
    1. Overall business performance.
    2. Important trends and patterns.
    3. Business opportunities and risks.
    4. Actionable recommendations.

    Use simple professional business language.
    Do not invent numbers or facts.
    Clearly distinguish observations from recommendations.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are an expert business intelligence analyst."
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
        "Furniture showed lower revenue than electronics.",
        "Clothing has potential for cross-selling."
    ]

    try:
        summary = generate_executive_summary(sample_insights)
        print("\nEXECUTIVE SUMMARY\n")
        print(summary)
    except Exception as error:
        print("Error:", error)
