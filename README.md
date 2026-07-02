# Real Estate Property Analyzer

[![Tests](https://github.com/itsgreat2beme/propertyanalyzer/actions/workflows/tests.yml/badge.svg)](https://github.com/itsgreat2beme/propertyanalyzer/actions/workflows/tests.yml)

A small Python command-line tool for comparing rental property investments.
It helps investors quickly screen rental deals by turning price, rent, financing,
and monthly costs into cash flow and return metrics.

## Why it is useful

- Compare multiple properties from a CSV file
- Rank deals by cash-on-cash ROI
- Estimate mortgage payment, expenses, cash flow, cap rate, and rent-to-price ratio
- Run locally with Python only, no paid APIs or setup required

It estimates:

- Monthly mortgage payment
- Monthly cash flow
- Annual cash flow
- Cap rate
- Cash-on-cash ROI
- Rent-to-price ratio
- Cash needed up front

## Quick start

```bash
python3 property_analyzer.py --csv sample_properties.csv
```

Example output:

```text
Property                 Cash Flow/mo   Cap Rate   Cash ROI  Rent/Price   Cash Needed
--------------------------------------------------------------------------------------
Maple Duplex           $          435      7.88%      5.59%       0.92% $      93,500
Pine Starter Home      $           69      6.83%      1.09%       0.84% $      75,600
Oak Street Condo       $          -30      6.17%     -0.63%       0.87% $      56,900
```

Analyze one property directly:

```bash
python3 property_analyzer.py \
  --name "Demo Rental" \
  --purchase-price 300000 \
  --monthly-rent 2800 \
  --down-payment-percent 20 \
  --interest-rate-percent 7.1 \
  --property-tax-monthly 320 \
  --insurance-monthly 120 \
  --maintenance-monthly 220 \
  --vacancy-percent 5 \
  --closing-costs 7000 \
  --rehab-costs 5000
```

## CSV columns

Required columns:

- `name`
- `purchase_price`
- `monthly_rent`

Optional columns:

- `down_payment_percent`
- `interest_rate_percent`
- `loan_years`
- `property_tax_monthly`
- `insurance_monthly`
- `maintenance_monthly`
- `hoa_monthly`
- `vacancy_percent`
- `closing_costs`
- `rehab_costs`

## Run tests

```bash
PYTHONPATH=. python3 -m unittest discover -s tests
```

This is an educational estimator, not financial advice. Verify inputs, taxes, financing, and local costs before making an investment decision.

## Ways to support the project

If this project helps you screen a rental deal, consider starring the repository
on GitHub and sharing it with other real estate or Python learners.
