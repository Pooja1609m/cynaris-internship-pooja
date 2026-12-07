import os
import unittest
import pandas as pd

from week7_day5.cia_api import generate_five_insights
from week8_day1.ppt_export import create_executive_ppt


class TestW8D1(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "sale_date": ["2026-01-01", "2026-01-02", "2026-01-03"],
            "region": ["South", "North", "South"],
            "sales_amount": [1000, 2000, 3000]
        })

    def test_five_insights(self):
        insights = generate_five_insights(self.df)
        self.assertEqual(len(insights), 5)

    def test_powerpoint_creation(self):
        output = "week8_day1/test_report.pptx"

        create_executive_ppt(
            insights=[
                "Dataset contains 3 rows.",
                "Average sales are 2000.",
                "South is the most frequent region.",
                "Data covers January 2026.",
                "Sales range from 1000 to 3000."
            ],
            recommendations=[
                "Review sales performance.",
                "Monitor regional performance."
            ],
            summary="This is a sample executive summary.",
            output_path=output
        )

        self.assertTrue(os.path.exists(output))
        os.remove(output)

    def tearDown(self):
        pass


if __name__ == "__main__":
    unittest.main(verbosity=2)