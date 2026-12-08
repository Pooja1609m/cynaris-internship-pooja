
import os
import tempfile

from pptx import Presentation
from week8_day2.ppt_export import create_business_ppt


def test_business_ppt_creates_seven_slides():
    insights = [
        "Insight 1: Sales performance",
        "Insight 2: Profit performance",
        "Insight 3: Regional performance",
        "Insight 4: Category performance",
        "Insight 5: Growth opportunity",
    ]

    recommendations = [
        "Recommendation 1",
        "Recommendation 2",
        "Recommendation 3",
        "Recommendation 4",
        "Recommendation 5",
    ]

    with tempfile.TemporaryDirectory() as temp_dir:
        output_path = os.path.join(temp_dir, "test_report.pptx")

        create_business_ppt(
            insights=insights,
            recommendations=recommendations,
            summary="Test executive summary",
            output_path=output_path,
        )

        assert os.path.exists(output_path)

        presentation = Presentation(output_path)

        assert len(presentation.slides) == 7

        print("PASS: PowerPoint file generated.")
        print("PASS: Exactly 7 slides created.")


def test_business_ppt_rejects_wrong_insight_count():
    try:
        create_business_ppt(
            insights=["Only one insight"],
            recommendations=["Test recommendation"],
            output_path="invalid_test.pptx",
        )
    except ValueError:
        print("PASS: Invalid insight count rejected.")
    else:
        raise AssertionError("Expected ValueError for incorrect insight count.")


if __name__ == "__main__":
    test_business_ppt_creates_seven_slides()
    test_business_ppt_rejects_wrong_insight_count()
    print("\nAll W8D2 PowerPoint tests passed!")
