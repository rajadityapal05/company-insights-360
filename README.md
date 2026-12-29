# Company Insights 360 – Business Performance Analytics

An end-to-end **Business Intelligence and Data Analytics project** that transforms sales, employee, department, and regional data into meaningful business insights using **Python, SQL, SQLite, and Pandas**.

The project demonstrates how raw business data can be generated, organized, stored, processed, analyzed, and converted into structured reports that support data-driven business decisions.

> **Dataset Disclaimer:** This project uses synthetically generated data for educational, analytical, and portfolio demonstration purposes. It does not contain real company or employee information.

---

## 1. Project Overview

Businesses generate large amounts of data through sales transactions, employee activities, departmental operations, and regional performance. However, raw data alone does not provide meaningful information unless it is properly organized and analyzed.

**Company Insights 360** addresses this problem by developing an automated analytics workflow that:

- Generates realistic sample business data using Python.
- Organizes business information into relational database tables.
- Stores and manages data using SQLite.
- Uses SQL queries to perform business-focused analysis.
- Processes and exports analytical results using Pandas.
- Validates database records and analytical queries.
- Produces CSV reports that can be used for further analysis and Power BI visualization.

The main objective is to demonstrate a complete data analytics workflow, from data generation to business reporting.

## 2. Project Objectives

The key objectives of this project are:

1. **Data Generation:** Create structured sample datasets representing departments, employees, sales, and regional business activities.
2. **Database Management:** Design and manage a relational database using SQLite.
3. **Data Analysis:** Apply SQL queries to identify business trends, performance patterns, and important metrics.
4. **Data Processing:** Use Python and Pandas to automate data processing and generate reports.
5. **Data Validation:** Verify database integrity and check whether analytical queries produce valid results.
6. **Business Insights:** Identify high-performing employees, profitable departments, successful regions, and yearly sales trends.
7. **Reporting:** Export analysis results into CSV files for reporting and visualization.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation, automation, and pipeline execution |
| SQLite | Relational database storage and management |
| SQL | Data retrieval, filtering, joins, aggregations, and business analysis |
| Pandas | Data manipulation and analytical report generation |
| CSV | Storage and exchange of analytical reports |
| Power BI | Optional interactive dashboards and data visualization |

### Why These Technologies?

- **Python** automates the complete workflow and reduces repetitive manual work.
- **SQLite** provides a lightweight relational database without requiring a separate database server.
- **SQL** makes it possible to retrieve, combine, summarize, and analyze business information.
- **Pandas** simplifies data processing and exporting results into structured reports.
- **Power BI** can transform exported reports into interactive visual dashboards.

## 4. Dataset Description

The project generates a sample business dataset containing information about employees, departments, sales transactions, and regional performance.

### Dataset Summary

| Dataset | Description |
|---|---|
| Departments | Information about 5 business departments |
| Employees | Records of 100 employees |
| Sales | 1,000 sales transactions |
| Regional Sales | Sales performance across different regions |
| Analysis Reports | CSV files containing analytical results |

**Data coverage:** 2022–2025.

The generated data is stored in a SQLite database and supporting CSV files.

### Main Business Entities

**1. Departments**

Contains department-related information used to evaluate departmental performance and profitability.

**2. Employees**

Contains employee information used to analyze salary, performance scores, and individual sales contributions.

**3. Sales Transactions**

Contains transaction-level information used to calculate revenue, profit, and discount-related metrics.

**4. Regional Sales**

Contains regional sales information used to compare business performance across geographical areas.

## 5. Key Business Analyses

The project performs six major business analyses.

### 5.1 Department Performance Analysis

Evaluates the performance of individual departments using employee-related metrics.

**Key metrics:**
- Total number of employees in each department.
- Average employee salary.
- Average employee performance score.

**Business value:**

Helps management understand departmental workforce distribution, salary patterns, and employee performance.

### 5.2 Regional Sales Analysis

Examines sales performance across different business regions.

**Key metrics:**
- Total revenue.
- Total profit.
- Profit margin.

**Business value:**

Helps identify high-performing and low-performing regions and understand where the business generates the most revenue and profit.

### 5.3 Top 10 Employees Analysis

Identifies the highest-performing employees based on their sales contributions.

**Key metrics:**
- Employee identification and details.
- Total sales generated.
- Ranking of the top 10 employees.

**Business value:**

Helps management recognize high-performing employees, understand individual contributions, and identify potential performance benchmarks.

### 5.4 Department Profit Contribution Analysis

Measures how much each department contributes to overall business revenue and profit.

**Key metrics:**
- Department-wise revenue.
- Department-wise profit.
- Contribution to total profit.

**Business value:**

Helps identify departments that contribute significantly to business profitability and supports resource allocation decisions.

### 5.5 Yearly Sales Performance Analysis

Studies business performance over time by comparing annual sales results.

**Key metrics:**
- Yearly revenue.
- Yearly profit.
- Annual performance trends.

**Business value:**

Helps identify business growth patterns, compare yearly performance, and understand changes in revenue and profitability.

### 5.6 Discount Impact Analysis

Examines how different discount categories relate to sales and profit performance.

**Key metrics:**
- Discount categories.
- Transaction performance.
- Revenue and profit across discount levels.

**Business value:**

Helps evaluate discounting patterns and understand the relationship between discounts, revenue, and profitability.

> These analyses describe relationships in the generated dataset. They should not be interpreted as proof of real-world business causation.

## 6. Project Workflow and Architecture

The project follows a structured analytics pipeline.

```text
       Python Data Generation
                |
                v
        Business Dataset
                |
                v
       SQLite Database
                |
                v
          SQL Analysis
                |
                v
       Python + Pandas
                |
                v
       Analytical Reports
                |
                v
          CSV Exports
                |
                v
      Optional Power BI
        Visualization
```

### Workflow Explanation

**Step 1 – Data Generation**

Python scripts generate sample department, employee, and sales records.

**Step 2 – Database Storage**

The generated information is stored in a SQLite database for structured management and querying.

**Step 3 – SQL Analysis**

SQL queries perform joins, aggregations, calculations, and business analysis.

**Step 4 – Data Processing**

Python and Pandas process analytical results and prepare them for reporting.

**Step 5 – Report Generation**

The project exports analysis results into CSV files.

**Step 6 – Validation**

Validation scripts check the project data and SQL analysis.

**Step 7 – Visualization**

The exported CSV files can optionally be imported into Power BI to create dashboards.

## 7. Repository Structure

```text
company-insights-360/
│
├── data/
│   ├── company_insights.db
│   ├── departments.csv
│   ├── employees.csv
│   ├── sales.csv
│   ├── regional_sales.csv
│   ├── department_performance.csv
│   ├── department_profit.csv
│   ├── top_employees.csv
│   ├── yearly_sales.csv
│   └── discount_analysis.csv
│
├── powerbi/
│   └── README.md
│
├── sql/
│   ├── schema.sql
│   └── analysis.sql
│
├── src/
│   ├── generate_data.py
│   ├── run_pipeline.py
│   ├── validate_project.py
│   └── validate_sql.py
│
├── requirements.txt
└── README.md
```

### Important Files

| File | Description |
|---|---|
| `generate_data.py` | Generates the sample business datasets |
| `run_pipeline.py` | Executes the main analytics workflow |
| `validate_project.py` | Checks project data and validation requirements |
| `validate_sql.py` | Validates SQL analysis |
| `schema.sql` | Defines the database structure |
| `analysis.sql` | Contains business analysis queries |
| `company_insights.db` | SQLite database containing business data |
| `requirements.txt` | Lists required Python packages |
| `powerbi/README.md` | Provides guidance for Power BI visualization |

## 8. Getting Started

Follow these instructions to run the project on your local machine.

### Prerequisites

Make sure you have installed:

- Python 3.9 or later.
- Git.
- A code editor such as Visual Studio Code.
- Power BI Desktop (optional).

SQLite is included with standard Python installations through the `sqlite3` module in most environments, so a separate database server is not required.

### Step 1 – Clone the Repository

Open a terminal or command prompt and execute:

```bash
git clone https://github.com/rajadityapal05/company-insights-360.git
```

Move into the project directory:

```bash
cd company-insights-360
```

### Step 2 – Create a Virtual Environment (Recommended)

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3 – Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### Step 4 – Generate the Dataset

Run the data generation script:

```bash
python src/generate_data.py
```

This script generates the sample business datasets used by the project.

### Step 5 – Execute the Analytics Pipeline

Run the main pipeline:

```bash
python src/run_pipeline.py
```

The pipeline creates or updates the SQLite database and generates the analytical CSV reports.

### Step 6 – Validate the Project

Run the project validation script:

```bash
python src/validate_project.py
```

Validate the SQL analysis:

```bash
python src/validate_sql.py
```

These scripts help verify the project data and SQL analysis.

## 9. Output and Reports

The project generates structured CSV reports containing the results of its business analyses.

| Output File | Information |
|---|---|
| `department_performance.csv` | Department-wise employee and performance metrics |
| `regional_sales.csv` | Regional revenue, profit, and profit margin |
| `top_employees.csv` | Top 10 employees based on sales |
| `department_profit.csv` | Department-wise revenue and profit contribution |
| `yearly_sales.csv` | Annual revenue and profit performance |
| `discount_analysis.csv` | Sales and profit analysis by discount category |

These reports can be opened using Microsoft Excel, Google Sheets, Python, or Power BI.

## 10. Power BI Dashboard Integration

The exported CSV reports can be imported into **Microsoft Power BI Desktop** to create interactive business dashboards.

### Suggested Dashboard Components

- **KPI Cards:** Total Revenue, Total Profit, and Profit Margin.
- **Department Analysis:** Compare department performance and profitability.
- **Regional Analysis:** Visualize revenue and profit across regions.
- **Employee Performance:** Display the top 10 employees by sales.
- **Yearly Trends:** Analyze annual revenue and profit trends.
- **Discount Analysis:** Compare performance across discount categories.

### Suggested Visualizations

| Business Analysis | Recommended Power BI Visual |
|---|---|
| Total Revenue | KPI Card |
| Total Profit | KPI Card |
| Department Performance | Bar Chart |
| Regional Sales | Column Chart |
| Top Employees | Horizontal Bar Chart |
| Yearly Sales | Line Chart |
| Discount Analysis | Clustered Column Chart |

**Note:** A native Power BI `.pbix` dashboard is not currently included in this repository. The project provides the exported data and guidance for creating one.

For additional instructions, refer to `powerbi/README.md`.

## 11. Data Validation and Quality Checks

Data validation is an important part of any analytics project because incorrect or incomplete data can lead to misleading results.

This project includes separate validation scripts to help check the generated data and SQL analysis.

The validation process supports:

- Checking whether the required project data is available.
- Verifying database and project structure.
- Checking SQL query execution.
- Identifying potential data inconsistencies.

Run both validation scripts before using the generated reports.

## 12. Skills Demonstrated

This project demonstrates practical skills in:

**Python Programming**
- Data generation.
- Script automation.
- Working with external libraries.
- File and database operations.

**SQL and Database Management**
- Relational database design.
- SQL queries.
- Joins and aggregations.
- Filtering and grouping.
- Business metric calculations.
- SQLite database management.

**Data Analytics**
- Exploratory business analysis.
- Revenue and profit analysis.
- Employee performance analysis.
- Department and regional comparisons.
- Trend analysis.
- Discount analysis.

**Data Processing and Reporting**
- Pandas data manipulation.
- CSV report generation.
- Data validation.
- Analytics pipeline development.

**Business Intelligence**
- KPI identification.
- Business performance measurement.
- Dashboard preparation.
- Data-driven decision support.

## 13. Future Improvements

The project can be extended with additional features:

1. Build an interactive Power BI dashboard with filters and slicers.
2. Add more business KPIs such as average order value and sales growth.
3. Introduce more advanced SQL queries and window functions.
4. Add automated data quality checks.
5. Develop a Streamlit dashboard for interactive analysis.
6. Add automated report generation.
7. Integrate real-world datasets for more practical business analysis.
8. Implement unit tests and continuous integration using GitHub Actions.

## 14. Project Limitations

- The dataset is synthetically generated and does not represent a real organization.
- The project is designed primarily for educational and portfolio demonstration.
- Power BI visualization is optional and requires a separate dashboard-building step.
- Business conclusions depend on the generated sample data and should not be treated as actual business recommendations.

## 15. Author

**Raj Aditya Pal**

GitHub: [@rajadityapal05](https://github.com/rajadityapal05)

Explore more projects on my [GitHub profile](https://github.com/rajadityapal05).

## 16. License

This project is intended for educational and portfolio demonstration purposes.

No formal open-source license is currently included. Add an explicit license file before granting others permission to reuse, modify, or distribute the project.

---

**If you find this project useful, consider giving the repository a star!**
