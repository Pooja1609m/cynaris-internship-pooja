
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from datetime import datetime


def add_text(slide, text, left, top, width, height,
             font_size=22, bold=False, color=(40, 40, 40)):
    """Add formatted text to a PowerPoint slide."""

    textbox = slide.shapes.add_textbox(
        Inches(left), Inches(top),
        Inches(width), Inches(height)
    )

    paragraph = textbox.text_frame.paragraphs[0]
    paragraph.text = str(text)
    paragraph.font.size = Pt(font_size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = RGBColor(*color)

    return textbox


def create_executive_ppt(
    insights,
    recommendations,
    summary="",
    output_path="week8_day1/executive_report.pptx",
    title="Executive Business Insights Report"
):
    """
    Generate a 7-slide PowerPoint:
    1 title slide
    5 insight slides
    1 recommendation slide
    """

    if len(insights) != 5:
        raise ValueError("Exactly 5 insights are required.")

    if not recommendations:
        raise ValueError("At least one recommendation is required.")

    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # Theme colors
    navy = (25, 45, 75)
    blue = (50, 110, 180)
    white = (255, 255, 255)
    dark = (45, 45, 45)

    # --------------------------------
    # SLIDE 1: TITLE SLIDE
    # --------------------------------

    slide = prs.slides.add_slide(prs.slide_layouts[6])

    background = slide.background.fill
    background.solid()
    background.fore_color.rgb = RGBColor(*navy)

    add_text(
        slide, title,
        1, 1.5, 11, 1.2,
        32, True, white
    )

    add_text(
        slide,
        "AI-Powered Executive Summary using Groq",
        1, 3, 11, 0.7,
        22, False, white
    )

    add_text(
        slide,
        "Generated on: " + datetime.now().strftime("%d %B %Y"),
        1, 4, 11, 0.5,
        16, False, white
    )

    if summary:
        add_text(
            slide,
            "Executive Overview: " + summary[:450],
            1, 5, 11, 1.5,
            13, False, white
        )

    # --------------------------------
    # SLIDES 2-6: FIVE DATA INSIGHTS
    # --------------------------------

    for index, insight in enumerate(insights, start=1):

        slide = prs.slides.add_slide(prs.slide_layouts[6])

        add_text(
            slide,
            f"Key Data Insight {index}",
            0.8, 0.7, 11.5, 0.8,
            30, True, navy
        )

        # Blue separator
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
            1.2, 2.5, 10.8, 2.5,
            25, False, dark
        )

        add_text(
            slide,
            f"Insight {index} of 5",
            1, 6.7, 10, 0.4,
            12, False, blue
        )

    # --------------------------------
    # SLIDE 7: RECOMMENDATIONS
    # --------------------------------

    slide = prs.slides.add_slide(prs.slide_layouts[6])

    add_text(
        slide,
        "Business Recommendations",
        0.8, 0.6, 11.5, 0.8,
        30, True, navy
    )

    textbox = slide.shapes.add_textbox(
        Inches(1), Inches(1.8),
        Inches(11), Inches(4.8)
    )

    textbox.text_frame.word_wrap = True

    for index, recommendation in enumerate(recommendations):

        paragraph = (
            textbox.text_frame.paragraphs[0]
            if index == 0
            else textbox.text_frame.add_paragraph()
        )

        paragraph.text = f"{index + 1}. {recommendation}"
        paragraph.font.size = Pt(19)
        paragraph.font.color.rgb = RGBColor(*dark)
        paragraph.space_after = Pt(18)

    # --------------------------------
    # SAVE PRESENTATION
    # --------------------------------

    prs.save(output_path)

    print("\nPowerPoint created successfully!")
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
        "Develop bundled offers for Electronics and complementary products.",
        "Launch targeted cross-selling campaigns for Clothing.",
        "Strengthen distribution and marketing in Karnataka.",
        "Investigate pricing and assortment gaps in Furniture.",
        "Diversify the product mix to reduce dependence on Electronics."
    ]

    create_executive_ppt(
        insights=sample_insights,
        recommendations=sample_recommendations,
        summary="Electronics leads revenue, Karnataka performs strongly, "
                "and cross-selling offers growth opportunities."
    )
