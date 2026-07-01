import unittest

from property_analyzer import PropertyInput, analyze_property, monthly_mortgage_payment


class PropertyAnalyzerTest(unittest.TestCase):
    def test_monthly_payment_zero_interest(self):
        self.assertEqual(monthly_mortgage_payment(120_000, 0, 30), 333.3333333333333)

    def test_analyze_property_cash_flow_metrics(self):
        result = analyze_property(
            PropertyInput(
                name="Test Rental",
                purchase_price=250_000,
                down_payment_percent=20,
                interest_rate_percent=7,
                loan_years=30,
                monthly_rent=2_400,
                property_tax_monthly=250,
                insurance_monthly=100,
                maintenance_monthly=200,
                hoa_monthly=0,
                vacancy_percent=5,
                closing_costs=5_000,
                rehab_costs=5_000,
            )
        )

        self.assertEqual(result.loan_amount, 200_000)
        self.assertEqual(round(result.monthly_cash_flow, 2), 399.40)
        self.assertEqual(round(result.cap_rate_percent, 2), 8.30)
        self.assertEqual(round(result.cash_on_cash_roi_percent, 2), 7.99)


if __name__ == "__main__":
    unittest.main()
