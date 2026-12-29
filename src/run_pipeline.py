
import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
SQL_DIR = BASE_DIR / "sql"
DB_PATH = DATA_DIR / "company_insights.db"

REPORTS = {
    "department_performance": """
        SELECT d.department_name,
               COUNT(DISTINCT e.employee_id) AS total_employees,
               ROUND(AVG(e.salary), 2) AS average_salary,
               ROUND(AVG(e.performance_score), 2) AS average_performance
        FROM departments d
        LEFT JOIN employees e
          ON d.department_id = e.department_id
        GROUP BY d.department_id, d.department_name
        ORDER BY average_performance DESC
    """,
    "regional_sales": """
        SELECT region,
               ROUND(SUM(revenue), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_profit,
               ROUND(SUM(profit) * 100.0 /
                     NULLIF(SUM(revenue), 0), 2) AS profit_margin_percent
        FROM sales
        GROUP BY region
        ORDER BY total_sales DESC
    """,
    "top_employees": """
        SELECT e.employee_id, e.employee_name, d.department_name,
               ROUND(SUM(s.revenue), 2) AS total_sales,
               ROUND(SUM(s.profit), 2) AS total_profit
        FROM employees e
        JOIN departments d ON e.department_id = d.department_id
        JOIN sales s ON e.employee_id = s.employee_id
        GROUP BY e.employee_id, e.employee_name, d.department_name
        ORDER BY total_sales DESC
        LIMIT 10
    """,
    "department_profit": """
        SELECT d.department_name,
               ROUND(SUM(s.revenue), 2) AS total_revenue,
               ROUND(SUM(s.profit), 2) AS total_profit,
               ROUND(SUM(s.profit) * 100.0 /
                     NULLIF((SELECT SUM(profit) FROM sales), 0), 2)
                     AS profit_contribution_percent
        FROM departments d
        JOIN sales s ON d.department_id = s.department_id
        GROUP BY d.department_id, d.department_name
        ORDER BY total_profit DESC
    """,
    "yearly_sales": """
        SELECT SUBSTR(sale_date, 1, 4) AS sales_year,
               ROUND(SUM(revenue), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_profit
        FROM sales
        GROUP BY SUBSTR(sale_date, 1, 4)
        ORDER BY sales_year
    """,
    "discount_analysis": """
        SELECT CASE
                 WHEN discount = 0 THEN 'No Discount'
                 WHEN discount <= 0.05 THEN 'Up to 5%'
                 WHEN discount <= 0.10 THEN '6% to 10%'
                 WHEN discount <= 0.15 THEN '11% to 15%'
                 ELSE 'Above 15%'
               END AS discount_category,
               COUNT(*) AS transaction_count,
               ROUND(AVG(revenue), 2) AS average_revenue,
               ROUND(AVG(profit), 2) AS average_profit
        FROM sales
        GROUP BY discount_category
        ORDER BY MIN(discount)
    """
}


def load_csv(connection, table_name, file_name):
    file_path = DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(
            f"{file_path} not found. Run generate_data.py first."
        )

    with file_path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames
        placeholders = ", ".join("?" for _ in columns)
        column_names = ", ".join(columns)

        connection.execute(f"DELETE FROM {table_name}")

        query = (
            f"INSERT INTO {table_name} ({column_names}) "
            f"VALUES ({placeholders})"
        )

        connection.executemany(
            query,
            ([row[column] for column in columns] for row in reader)
        )


def export_report(connection, report_name, query):
    output_path = DATA_DIR / f"{report_name}.csv"
    cursor = connection.execute(query)

    with output_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow([column[0] for column in cursor.description])
        writer.writerows(cursor.fetchall())

    print(f"Exported: {output_path.name}")


def main():
    if not (DATA_DIR / "departments.csv").exists():
        raise FileNotFoundError(
            "CSV files are missing. Run generate_data.py first."
        )

    schema = (SQL_DIR / "schema.sql").read_text(encoding="utf-8")

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(schema)

        load_csv(connection, "departments", "departments.csv")
        load_csv(connection, "employees", "employees.csv")
        load_csv(connection, "sales", "sales.csv")

        connection.commit()

        print("\nDatabase created and data loaded.")
        for table in ("departments", "employees", "sales"):
            count = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {count} records")

        for report_name, query in REPORTS.items():
            export_report(connection, report_name, query)

    print("\nPipeline completed successfully!")
    print(f"Database: {DB_PATH}")


if __name__ == "__main__":
    main()
