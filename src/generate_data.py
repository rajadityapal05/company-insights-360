
import csv
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

random.seed(42)

# 1. Department data
departments = [
    {"department_id": 1, "department_name": "Sales", "location": "Mumbai"},
    {"department_id": 2, "department_name": "Marketing", "location": "Delhi"},
    {"department_id": 3, "department_name": "Finance", "location": "Bengaluru"},
    {"department_id": 4, "department_name": "IT", "location": "Hyderabad"},
    {"department_id": 5, "department_name": "Human Resources", "location": "Pune"},
]

with (DATA_DIR / "departments.csv").open(
    "w", newline="", encoding="utf-8"
) as file:
    writer = csv.DictWriter(file, fieldnames=departments[0].keys())
    writer.writeheader()
    writer.writerows(departments)


# 2. Employee data
employees = []

first_names = [
    "Aarav", "Diya", "Rohan", "Ananya", "Kabir",
    "Ishita", "Arjun", "Meera", "Vivaan", "Sara"
]

last_names = [
    "Sharma", "Patel", "Singh", "Das", "Gupta",
    "Kumar", "Reddy", "Nair", "Roy", "Mehta"
]

regions = ["North", "South", "East", "West"]

for employee_id in range(1, 101):
    department = random.choice(departments)

    employees.append({
        "employee_id": employee_id,
        "employee_name": (
            f"{random.choice(first_names)} "
            f"{random.choice(last_names)}"
        ),
        "department_id": department["department_id"],
        "salary": random.randint(30000, 120000),
        "performance_score": round(random.uniform(2.5, 5.0), 2),
        "region": random.choice(regions),
    })

with (DATA_DIR / "employees.csv").open(
    "w", newline="", encoding="utf-8"
) as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(employees)


# 3. Sales transaction data across four years
sales = []

for sale_id in range(1, 1001):
    employee = random.choice(employees)

    quantity = random.randint(1, 20)
    unit_price = round(random.uniform(100, 5000), 2)
    discount = round(random.choice([0, 0.05, 0.10, 0.15, 0.20]), 2)

    revenue = round(
        quantity * unit_price * (1 - discount), 2
    )

    cost = round(
        revenue * random.uniform(0.55, 0.85), 2
    )

    sales.append({
        "sale_id": sale_id,
        "employee_id": employee["employee_id"],
        "department_id": employee["department_id"],
        "region": employee["region"],
        "sale_date": (
            f"{random.randint(2022, 2025)}-"
            f"{random.randint(1, 12):02d}-"
            f"{random.randint(1, 28):02d}"
        ),
        "quantity": quantity,
        "unit_price": unit_price,
        "discount": discount,
        "revenue": revenue,
        "cost": cost,
        "profit": round(revenue - cost, 2),
    })

with (DATA_DIR / "sales.csv").open(
    "w", newline="", encoding="utf-8"
) as file:
    writer = csv.DictWriter(file, fieldnames=sales[0].keys())
    writer.writeheader()
    writer.writerows(sales)


# 4. Completion summary
print("Sample data generated successfully.")
print(f"Departments: {len(departments)}")
print(f"Employees: {len(employees)}")
print(f"Sales transactions: {len(sales)}")
print("Sales years: 2022, 2023, 2024, 2025")
print(f"Output directory: {DATA_DIR}")
