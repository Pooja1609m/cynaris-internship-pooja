
import os
from datetime import datetime

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR


def add_text(slide, text, left, top, width, height,
             font_size=22, bold=False,
             color=(40, 40, 40), alignment=PP_ALIGN.LEFT):

    textbox = slide.shapes.add_textbox(
        Inches(left), Inches(top),
        Inches(width), Inches(height)
    )

    textbox.text_frame.word_wrap = True
    textbox.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE

    paragraph = textbox.text_frame.paragraphs[0]
    paragraph.text = str(text)
    paragraph.alignment = alignment
    paragraph.font.size = Pt(font_size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = RGBColor(*color)

    return textbox


def create_business_ppt(
    insights,
    recommendations,
    summary="",
    output_path="week8_day2/business_recommendations_report.pptx",
    title="AI-Powered Business Recommendations Report"
):
    """
    Create a 7-slide business presentation:
    1 title slide
    5 analytical insight slides
    1 business recommendation slide
    """

    if not isinstance(insights, list) or len(insights) != 5:
        raise ValueError("Exactly 5 insights are required.")

    if not all(isinstance(i, str) and i.strip() for i in insights):
        raise ValueError("All insights must be non-empty strings.")

    if not recommendations:
        raise ValueError("At least one recommendation is required.")

    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    navy = (25, 45, 75)
    blue = (50, 110, 180)
    white = (255, 255, 255)
    dark = (45, 45, 45)

    # SLIDE 1: TITLE

    slide = prs.slides.add_slide(prs.slide_layouts[6])

    background = slide.background.fill
    background.solid()
    background.fore_color.rgb = RGBColor(*navy)

    add_text(
        slide, title,
        1, 1.3, 11.3, 1.2,
        32, True, white, PP_ALIGN.CENTER
    )

    add_text(
        slide,
        "AI Narrative from Analytics | W8D2",
        1, 2.8, 11.3, 0.7,
        22, False, white, PP_ALIGN.CENTER
    )

    add_text(
        slide,
        "Generated: " + datetime.now().strftime("%d %B %Y"),
        1, 3.8, 11.3, 0.5,
        16, False, white, PP_ALIGN.CENTER
    )

    if summary:
        add_text(
            slide,
            "Executive Overview\n" + summary[:650],
            1, 4.7, 11.3, 1.8,
            15, False, white
        )

    # SLIDES 2-6: FIVE INSIGHTS

    for index, insight in enumerate(insights, start=1):

        slide = prs.slides.add_slide(prs.slide_layouts[6])

        add_text(
            slide,
            f"Key Business Insight {index}",
            0.8, 0.7, 11.5, 0.8,
            30, True, navy
        )

        line = slide.shapes.add_shape(
            1,
            Inches(0.8), Inches(1.7),
            Inches(11.5), Inches(0.04)
        )

        line.fill.solid()
        line.fill.fore_color.rgb = RGBColor(*blue)
        line.line.fill.background()

        add_text(
            slide,
            insight,
            1.2, 2.2, 10.8, 2.8,
            25, False, dark
        )

        add_text(
            slide,
            f"Analytical Finding {index} of 5",
            1, 6.6, 10, 0.4,
            13, False, blue
        )

    # SLIDE 7: RECOMMENDATIONS

    slide = prs.slides.add_slide(prs.slide_layouts[6])

    add_text(
        slide,
        "Business Recommendations",
        0.8, 0.6, 11.5, 0.8,
        30, True, navy
    )

    textbox = slide.shapes.add_textbox(
        Inches(1), Inches(1.7),
        Inches(11), Inches(5)
    )

    textbox.text_frame.word_wrap = True

    for index, recommendation in enumerate(recommendations):

        paragraph = (
            textbox.text_frame.paragraphs[0]
            if index == 0
            else textbox.text_frame.add_paragraph()
        )

        paragraph.text = f"{index + 1}. {recommendation}"
        paragraph.font.size = Pt(18)
        paragraph.font.color.rgb = RGBColor(*dark)
        paragraph.space_after = Pt(16)

    # SAVE PRESENTATION

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    prs.save(output_path)

    print("\nW8D2 POWERPOINT CREATED SUCCESSFULLY!")
    print("File:", output_path)
    print("Total slides:", len(prs.slides))

    return output_path


if __name__ == "__main__":

    sample_insights = [
        "Electronics generated the highest revenue.",
        "Karnataka recorded strong sales performance.",
        "Sales increased during the final quarter.",
        "Furniture showed lower revenue than Electronics.",
        "Clothing has potential for cross-selling."
    ]

    sample_recommendations = [
        "Develop bundled offers for Electronics and Clothing.",
        "Strengthen marketing activities in Karnataka.",
        "Use seasonal promotions to benefit from Q4 demand.",
        "Investigate Furniture revenue and improve its product strategy.",
        "Diversify revenue sources to reduce dependence on Electronics."
    ]

    sample_summary = (
        "Electronics leads revenue, Karnataka performs strongly, "
        "and cross-selling offers additional growth opportunities."
    )

    create_business_ppt(
        insights=sample_insights,
        recommendations=sample_recommendations,
        summary=sample_summary
    )
