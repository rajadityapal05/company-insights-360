
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL UNIQUE,
    location TEXT NOT NULL
);

CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name TEXT NOT NULL,
    department_id INTEGER NOT NULL,
    salary REAL NOT NULL CHECK (salary > 0),
    performance_score REAL NOT NULL
        CHECK (performance_score BETWEEN 0 AND 5),
    region TEXT NOT NULL,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    employee_id INTEGER NOT NULL,
    department_id INTEGER NOT NULL,
    region TEXT NOT NULL,
    sale_date TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    discount REAL NOT NULL CHECK (discount BETWEEN 0 AND 1),
    revenue REAL NOT NULL CHECK (revenue >= 0),
    cost REAL NOT NULL CHECK (cost >= 0),
    profit REAL NOT NULL,
    FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id),
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

CREATE INDEX idx_employees_department
ON employees(department_id);

CREATE INDEX idx_sales_employee
ON sales(employee_id);

CREATE INDEX idx_sales_department
ON sales(department_id);

CREATE INDEX idx_sales_region
ON sales(region);

CREATE INDEX idx_sales_date
ON sales(sale_date);
