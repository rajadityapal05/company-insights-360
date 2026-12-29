
import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "company_insights.db"

EXPECTED_COUNTS = {
    "departments": 5,
    "employees": 100,
    "sales": 1000,
}

REPORTS = [
    "department_performance.csv",
    "regional_sales.csv",
    "top_employees.csv",
    "department_profit.csv",
    "yearly_sales.csv",
    "discount_analysis.csv",
]


def main():
    print("=" * 45)
    print("COMPANY INSIGHTS 360 - VALIDATION")
    print("=" * 45)

    if not DB_PATH.exists():
        raise FileNotFoundError("Database not found. Run the pipeline first.")

    with sqlite3.connect(DB_PATH) as connection:
        for table, expected in EXPECTED_COUNTS.items():
            actual = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]

            status = "PASS" if actual == expected else "FAIL"
            print(f"{status}: {table}: {actual} records")

            if actual != expected:
                raise AssertionError(f"Unexpected count in {table}")

        foreign_key_errors = connection.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()

        if foreign_key_errors:
            raise AssertionError(f"Foreign key errors: {foreign_key_errors}")

        print("PASS: Foreign key integrity")

        revenue, profit = connection.execute(
            "SELECT SUM(revenue), SUM(profit) FROM sales"
        ).fetchone()

        margin = (profit / revenue * 100) if revenue else 0

        print(f"Total revenue: {revenue:,.2f}")
        print(f"Total profit:  {profit:,.2f}")
        print(f"Profit margin: {margin:.2f}%")

    for report in REPORTS:
        report_path = DATA_DIR / report

        if not report_path.exists():
            raise FileNotFoundError(f"Missing report: {report}")

        with report_path.open(
            "r", newline="", encoding="utf-8-sig"
        ) as file:
            rows = list(csv.DictReader(file))

        if not rows:
            raise AssertionError(f"Report is empty: {report}")

        print(f"PASS: {report} ({len(rows)} rows)")

    print("=" * 45)
    print("ALL VALIDATION CHECKS PASSED")
    print("=" * 45)


if __name__ == "__main__":
    main()
