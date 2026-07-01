#!/usr/bin/env python3
"""Small real estate investment analyzer.

Run one property from flags, or analyze and rank a CSV file.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class PropertyInput:
    name: str
    purchase_price: float
    down_payment_percent: float
    interest_rate_percent: float
    loan_years: int
    monthly_rent: float
    property_tax_monthly: float
    insurance_monthly: float
    maintenance_monthly: float
    hoa_monthly: float = 0.0
    vacancy_percent: float = 5.0
    closing_costs: float = 0.0
    rehab_costs: float = 0.0


@dataclass(frozen=True)
class PropertyAnalysis:
    name: str
    loan_amount: float
    cash_invested: float
    monthly_payment: float
    monthly_expenses: float
    monthly_cash_flow: float
    annual_cash_flow: float
    cap_rate_percent: float
    cash_on_cash_roi_percent: float
    rent_to_price_percent: float


def monthly_mortgage_payment(principal: float, annual_rate_percent: float, years: int) -> float:
    if principal <= 0:
        return 0.0

    months = years * 12
    monthly_rate = annual_rate_percent / 100 / 12

    if monthly_rate == 0:
        return principal / months

    return principal * (monthly_rate * (1 + monthly_rate) ** months) / (
        (1 + monthly_rate) ** months - 1
    )


def analyze_property(data: PropertyInput) -> PropertyAnalysis:
    down_payment = data.purchase_price * data.down_payment_percent / 100
    loan_amount = data.purchase_price - down_payment
    monthly_payment = monthly_mortgage_payment(
        loan_amount, data.interest_rate_percent, data.loan_years
    )

    vacancy_loss = data.monthly_rent * data.vacancy_percent / 100
    operating_expenses = (
        data.property_tax_monthly
        + data.insurance_monthly
        + data.maintenance_monthly
        + data.hoa_monthly
        + vacancy_loss
    )
    monthly_expenses = operating_expenses + monthly_payment
    monthly_cash_flow = data.monthly_rent - monthly_expenses
    annual_cash_flow = monthly_cash_flow * 12
    annual_noi = (data.monthly_rent - operating_expenses) * 12
    cash_invested = down_payment + data.closing_costs + data.rehab_costs

    return PropertyAnalysis(
        name=data.name,
        loan_amount=loan_amount,
        cash_invested=cash_invested,
        monthly_payment=monthly_payment,
        monthly_expenses=monthly_expenses,
        monthly_cash_flow=monthly_cash_flow,
        annual_cash_flow=annual_cash_flow,
        cap_rate_percent=(annual_noi / data.purchase_price) * 100,
        cash_on_cash_roi_percent=(annual_cash_flow / cash_invested) * 100
        if cash_invested
        else 0.0,
        rent_to_price_percent=(data.monthly_rent / data.purchase_price) * 100,
    )


def load_properties(csv_path: Path) -> list[PropertyInput]:
    with csv_path.open(newline="", encoding="utf-8") as file:
        rows = csv.DictReader(file)
        return [property_from_row(row) for row in rows]


def property_from_row(row: dict[str, str]) -> PropertyInput:
    return PropertyInput(
        name=row.get("name", "Property"),
        purchase_price=float(row["purchase_price"]),
        down_payment_percent=float(row.get("down_payment_percent", 20)),
        interest_rate_percent=float(row.get("interest_rate_percent", 7)),
        loan_years=int(row.get("loan_years", 30)),
        monthly_rent=float(row["monthly_rent"]),
        property_tax_monthly=float(row.get("property_tax_monthly", 0)),
        insurance_monthly=float(row.get("insurance_monthly", 0)),
        maintenance_monthly=float(row.get("maintenance_monthly", 0)),
        hoa_monthly=float(row.get("hoa_monthly", 0)),
        vacancy_percent=float(row.get("vacancy_percent", 5)),
        closing_costs=float(row.get("closing_costs", 0)),
        rehab_costs=float(row.get("rehab_costs", 0)),
    )


def print_table(analyses: Iterable[PropertyAnalysis]) -> None:
    rows = sorted(analyses, key=lambda item: item.cash_on_cash_roi_percent, reverse=True)
    headers = [
        "Property",
        "Cash Flow/mo",
        "Cap Rate",
        "Cash ROI",
        "Rent/Price",
        "Cash Needed",
    ]
    print(f"{headers[0]:<22} {headers[1]:>14} {headers[2]:>10} {headers[3]:>10} {headers[4]:>11} {headers[5]:>13}")
    print("-" * 86)
    for row in rows:
        print(
            f"{row.name:<22} "
            f"${row.monthly_cash_flow:>13,.0f} "
            f"{row.cap_rate_percent:>9.2f}% "
            f"{row.cash_on_cash_roi_percent:>9.2f}% "
            f"{row.rent_to_price_percent:>10.2f}% "
            f"${row.cash_invested:>12,.0f}"
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Analyze real estate property cash flow and investment returns."
    )
    parser.add_argument("--csv", type=Path, help="CSV file of properties to rank")
    parser.add_argument("--name", default="Property")
    parser.add_argument("--purchase-price", type=float)
    parser.add_argument("--down-payment-percent", type=float, default=20)
    parser.add_argument("--interest-rate-percent", type=float, default=7)
    parser.add_argument("--loan-years", type=int, default=30)
    parser.add_argument("--monthly-rent", type=float)
    parser.add_argument("--property-tax-monthly", type=float, default=0)
    parser.add_argument("--insurance-monthly", type=float, default=0)
    parser.add_argument("--maintenance-monthly", type=float, default=0)
    parser.add_argument("--hoa-monthly", type=float, default=0)
    parser.add_argument("--vacancy-percent", type=float, default=5)
    parser.add_argument("--closing-costs", type=float, default=0)
    parser.add_argument("--rehab-costs", type=float, default=0)
    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.csv:
        analyses = [analyze_property(item) for item in load_properties(args.csv)]
        print_table(analyses)
        return

    if args.purchase_price is None or args.monthly_rent is None:
        raise SystemExit("Provide --csv, or both --purchase-price and --monthly-rent.")

    item = PropertyInput(
        name=args.name,
        purchase_price=args.purchase_price,
        down_payment_percent=args.down_payment_percent,
        interest_rate_percent=args.interest_rate_percent,
        loan_years=args.loan_years,
        monthly_rent=args.monthly_rent,
        property_tax_monthly=args.property_tax_monthly,
        insurance_monthly=args.insurance_monthly,
        maintenance_monthly=args.maintenance_monthly,
        hoa_monthly=args.hoa_monthly,
        vacancy_percent=args.vacancy_percent,
        closing_costs=args.closing_costs,
        rehab_costs=args.rehab_costs,
    )
    print_table([analyze_property(item)])


if __name__ == "__main__":
    main()
