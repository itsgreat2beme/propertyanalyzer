# Real Estate Property Analyzer

A small Python command-line tool for comparing rental property investments.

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
