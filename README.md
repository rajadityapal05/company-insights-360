# Company Insights 360 – Business Performance Analytics

An end-to-end business analytics project that uses Python, SQL, SQLite, and Pandas to turn sales, employee, and department data into actionable business insights.

> **Dataset note:** All records are synthetically generated for educational and portfolio demonstration purposes.

## Project highlights

- Generate a structured business dataset with Python.
- Store and query relational data using SQLite and SQL.
- Analyze department performance, regional sales, employee rankings, profit contribution, yearly trends, and discount impact.
- Export analysis results as CSV reports.
- Validate database integrity and SQL queries.
- Prepare analysis outputs for optional Power BI dashboards.

## Technology stack

| Technology | Purpose |
|---|---|
| Python | Data generation and pipeline automation |
| SQLite | Relational database |
| SQL | Business analysis |
| Pandas | Data processing and CSV exports |
| CSV | Reporting outputs |
| Power BI | Optional dashboard visualization |

## Dataset

The generated sample dataset contains 5 departments, 100 employees, and 1,000 sales transactions covering 2022–2025. The repository also includes generated CSV analysis outputs and a SQLite database.

## Analyses

1. Department performance – employee count, average salary, and performance score.
2. Regional sales – revenue, profit, and profit margin.
3. Top employees – top 10 employees ranked by sales.
4. Department profit contribution – revenue, profit, and contribution by department.
5. Yearly sales performance – annual revenue and profit trends.
6. Discount analysis – transaction performance across discount categories.

## Repository structure

```text
company-insights-360/
├── data/                 # SQLite database, source data, and analysis CSVs
├── powerbi/              # Power BI guidance
├── sql/                  # Database schema and analysis queries
├── src/                  # Data generation, pipeline, and validation scripts
├── requirements.txt
└── README.md
```

## Getting started

### 1. Clone this repository

```bash
git clone https://github.com/rajadityapal05/company-insights-360.git
cd company-insights-360
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate the dataset

```bash
python src/generate_data.py
```

### 4. Run the complete pipeline

```bash
python src/run_pipeline.py
```

The pipeline creates/updates the SQLite database and exports the analytical CSV reports.

## Validation

```bash
python src/validate_project.py
python src/validate_sql.py
```

## Power BI

Import the exported CSV files from `data/` into Power BI Desktop to build KPI cards, department and regional comparisons, yearly revenue trends, employee rankings, and discount analysis visuals. A native Power BI report is not currently included.

## Skills demonstrated

- Relational database design
- SQL joins, aggregations, and analytical queries
- Python data generation and automation
- Data validation and integrity checks
- Business KPI analysis
- Reporting and visualization preparation

## Author

**Raj Aditya Pal**  
GitHub: [rajadityapal05](https://github.com/rajadityapal05)

## License

For educational and portfolio demonstration. Add an explicit open-source license before granting reuse permissions.
