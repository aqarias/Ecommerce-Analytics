# E-Commerce Analytics Project

## Project Overview
An end-to-end E-Commerce Analytics project using Python, SQL, Advanced Excel, and Tableau. This project analyzes Brazilian e-commerce data from the Olist dataset to identify business trends, customer behavior, sales performance, payment preferences, and delivery performance.

## Technologies Used
- Python (Pandas, Matplotlib)
- SQL (planned; queries pending)
- Microsoft Excel (Pivot Tables, Charts, Dashboard)
- Tableau
- CSV Dataset

## Project Structure
- data/raw – Original datasets
- data/cleaned – Cleaned datasets
- python – Python scripts for data cleaning and analysis
- sql – SQL queries
- excel – Excel dashboard and analysis
- tableau – Tableau workbook
- reports – Analysis reports and visualizations
- screenshots – Project screenshots

## Key Business Insights
- Total orders: 99,441
- Total customers: 96,096
- Delivered revenue: R$13.22 million
- Average order value: R$136.68
- Average review score: 4.09
- On-time delivery rate: 91.89%
- Top product category: Health & Beauty

## Project Features
1. Data cleaning and preprocessing
2. Sales and revenue analysis
3. Customer analysis
4. Payment method analysis
5. Delivery performance analysis
6. Customer review analysis
7. Excel business intelligence dashboard
8. Tableau visualization (Live connectivity pending)

## How to Run
1. Clone this repository.
2. Install dependencies using:
   pip install -r requirements.txt
3. Run Python scripts from the python folder.

## Project Status
Python analysis, Excel dashboard, and reports are completed. Tableau Live connectivity is pending further configuration.

## Dataset
Brazilian E-Commerce Public Dataset by Olist.

## Author
E-Commerce Analytics Portfolio Project

## 📊 Excel Business Intelligence Dashboard

![Excel Dashboard](screenshots/excel_dashboard.png)

## 🐍 Python Data Analysis & Visualizations

### Monthly Sales Trend
![Monthly Sales](reports/monthly_sales_chart.png)

### Top 10 Product Categories
![Top Categories](reports/top_categories_chart.png)

### Delivery Performance
![Delivery Analysis](reports/delivery_performance_chart.png)

### Payment Method Analysis
![Payment Analysis](reports/payment_methods_chart.png)

### Customer Review Analysis
![Customer Reviews](reports/customer_reviews_chart.png)


## SQL Business Analysis

A SQLite database was created using all 9 Olist datasets, containing over 1.3 million records.

**Database:** SQLite  
**Database creation:** Python (`sqlite3`, `pandas`)

### SQL Analysis Performed

The project includes 8 SQL queries covering:

1. Overall business performance
2. Monthly revenue analysis
3. Top 10 product categories
4. Payment method analysis
5. Customer state analysis
6. Delivery performance
7. Customer review analysis
8. Average order value

### Key SQL Findings

| Metric | Result |
|---|---:|
| Delivered Orders | 96,478 |
| Delivered Revenue | R$13.22 Million |
| Average Order Value | R$137.04 |
| On-Time Delivery | 91.89% |
| Top Category | Health & Beauty |
| Top Payment Method | Credit Card |
| Top Customer State | São Paulo |
| Five-Star Reviews | 57.78% |

### SQL Files

- `sql/analysis_queries.sql` – Business analysis queries.
- `python/load_sql_database.py` – Imports CSV datasets into SQLite.
- `python/run_sql_analysis.py` – Executes SQL queries and displays results.

The SQLite database can be recreated locally by running the database loader script.
