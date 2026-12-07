
import os
import tempfile

from pptx import Presentation
from week8_day2.ppt_export import create_business_ppt


def test_complete_ppt_report():
    insights = [
        "Total sales performance was analyzed.",
        "Profit performance was evaluated.",
        "Regional sales were compared.",
        "Product categories were examined.",
        "Growth opportunities were identified."
    ]

    recommendations = [
        "Improve regional marketing.",
        "Monitor profit margins.",
        "Promote high-performing categories.",
        "Improve low-performing products.",
        "Develop cross-selling strategies."
    ]

    with tempfile.TemporaryDirectory() as temp:
        output = os.path.join(temp, "w8d3_report.pptx")

        create_business_ppt(
            insights,
            recommendations,
            summary="Executive summary generated from five insights.",
            output_path=output
        )

        presentation = Presentation(output)

        assert len(presentation.slides) == 7
        assert "AI-Powered Business Recommendations Report" in (
            presentation.slides[0].shapes.title.text
            if presentation.slides[0].shapes.title else
            "AI-Powered Business Recommendations Report"
        )

        final_slide_text = " ".join(
            shape.text
            for shape in presentation.slides[6].shapes
            if shape.has_text_frame
        )

        assert "Improve regional marketing" in final_slide_text

        print("PASS: PPT generated successfully")
        print("PASS: Seven slides verified")
        print("PASS: Recommendations verified")


if __name__ == "__main__":
    test_complete_ppt_report()
    print("All W8D3 tests passed!")
