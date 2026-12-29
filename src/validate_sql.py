
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

db_path = ROOT / "data" / "company_insights.db"
sql_path = ROOT / "sql" / "analysis.sql"

connection = sqlite3.connect(db_path)

sql_content = sql_path.read_text(encoding="utf-8")

queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print("=" * 45)
print("COMPANY INSIGHTS 360 - SQL VALIDATION")
print("=" * 45)

passed = 0

try:
    for number, query in enumerate(queries, start=1):
        cursor = connection.execute(query)
        rows = cursor.fetchall()

        print(f"PASS: Query {number} - {len(rows)} rows returned")
        passed += 1

    print("=" * 45)
    print(f"SUCCESS: {passed}/{len(queries)} SQL queries passed")
    print("=" * 45)

except sqlite3.Error as error:
    print("SQL VALIDATION FAILED")
    print(error)

finally:
    connection.close()
