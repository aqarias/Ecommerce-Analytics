from flask import Flask, render_template_string, send_from_directory
import pandas as pd
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"


def read_csv(filename):
    file_path = REPORTS_DIR / filename

    if file_path.exists():
        return pd.read_csv(file_path)

    return pd.DataFrame()


categories = read_csv("top_10_categories.csv")
payments = read_csv("payment_value_by_type.csv")
delivery = read_csv("delivery_performance.csv")
reviews = read_csv("review_summary.csv")


def get_metric(data, metric_name):
    if data.empty:
        return 0

    result = data.loc[data["Metric"] == metric_name, "Value"]

    if result.empty:
        return 0

    return float(result.iloc[0])


@app.route("/")
def dashboard():

    category_names = []
    category_revenue = []

    if not categories.empty:
        category_names = categories[
            "product_category_name_english"
        ].fillna("").tolist()

        category_revenue = categories["Revenue"].fillna(0).tolist()

    payment_names = []
    payment_values = []

    if not payments.empty:
        payments_clean = payments[
            payments["payment_type"] != "not_defined"
        ]

        payment_names = payments_clean["payment_type"].fillna("").tolist()
        payment_values = payments_clean["Payment_Value"].fillna(0).tolist()

    delivery_data = {
        "total": get_metric(delivery, "Total Deliveries Analysed"),
        "average_days": get_metric(delivery, "Average Delivery Days"),
        "on_time": get_metric(delivery, "On-Time Deliveries"),
        "late": get_metric(delivery, "Late Deliveries"),
        "on_time_percentage": get_metric(delivery, "On-Time Percentage"),
    }

    review_data = {
        "total": get_metric(reviews, "Total Reviews"),
        "average": get_metric(reviews, "Average Review Score"),
        "positive_percentage": get_metric(reviews, "Positive Percentage"),
        "negative_percentage": get_metric(reviews, "Negative Percentage"),
    }

    return render_template_string(
        HTML,
        category_names=category_names,
        category_revenue=category_revenue,
        payment_names=payment_names,
        payment_values=payment_values,
        delivery=delivery_data,
        reviews=review_data
    )


@app.route("/reports/<path:filename>")
def report_image(filename):
    allowed_images = {
        "monthly_sales_chart.png",
        "top_categories_chart.png",
        "payment_methods_chart.png",
        "delivery_performance_chart.png",
        "customer_reviews_chart.png",
    }

    if filename not in allowed_images:
        return "Image not found", 404

    return send_from_directory(REPORTS_DIR, filename)


HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>E-commerce Analytics Dashboard</title>

    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f4f6fa;
            color: #172033;
        }

        header {
            background: #172554;
            color: white;
            padding: 25px 5%;
        }

        header h1 {
            font-size: 27px;
            margin-bottom: 8px;
        }

        header p {
            color: #cbd5e1;
        }

        .container {
            width: 90%;
            max-width: 1300px;
            margin: 30px auto;
        }

        .section-title {
            margin: 30px 0 18px;
            font-size: 21px;
        }

        .kpis {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 18px;
        }

        .card {
            background: white;
            padding: 22px;
            border-radius: 12px;
            box-shadow: 0 3px 12px rgba(0,0,0,0.05);
        }

        .card p {
            color: #64748b;
            font-size: 14px;
            margin-bottom: 12px;
        }

        .card h2 {
            font-size: 27px;
            color: #172554;
        }

        .charts {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }

        .chart-card {
            background: white;
            padding: 22px;
            border-radius: 12px;
            box-shadow: 0 3px 12px rgba(0,0,0,0.05);
            min-width: 0;
        }

        .chart-card h3 {
            margin-bottom: 20px;
            font-size: 17px;
        }

        .chart-container {
            position: relative;
            height: 320px;
        }

        .report-image {
            width: 100%;
            display: block;
            border-radius: 8px;
        }

        footer {
            text-align: center;
            padding: 25px;
            color: #64748b;
            margin-top: 35px;
        }

        @media (max-width: 600px) {
            header h1 {
                font-size: 22px;
            }

            .container {
                width: 94%;
            }
        }
    </style>
</head>

<body>

<header>
    <h1>E-commerce Business Intelligence</h1>
    <p>Sales, customers, payments and delivery performance analysis</p>
</header>

<div class="container">

    <h2 class="section-title">Business Overview</h2>

    <div class="kpis">
        <div class="card">
            <p>Total Revenue</p>
            <h2>R$ 13.22M</h2>
        </div>

        <div class="card">
            <p>Total Orders</p>
            <h2>99,441</h2>
        </div>

        <div class="card">
            <p>Total Customers</p>
            <h2>96,096</h2>
        </div>

        <div class="card">
            <p>Average Order Value</p>
            <h2>R$ 136.68</h2>
        </div>
    </div>

    <h2 class="section-title">Sales Analysis</h2>

    <div class="charts">
        <div class="chart-card">
            <h3>Top 10 Product Categories</h3>
            <div class="chart-container">
                <canvas id="categoryChart"></canvas>
            </div>
        </div>

        <div class="chart-card">
            <h3>Payment Method Analysis</h3>
            <div class="chart-container">
                <canvas id="paymentChart"></canvas>
            </div>
        </div>
    </div>

    <h2 class="section-title">Delivery Performance</h2>

    <div class="kpis">
        <div class="card">
            <p>On-Time Delivery</p>
            <h2>{{ "%.2f"|format(delivery.on_time_percentage) }}%</h2>
        </div>

        <div class="card">
            <p>Average Delivery Days</p>
            <h2>{{ "%.2f"|format(delivery.average_days) }}</h2>
        </div>

        <div class="card">
            <p>On-Time Deliveries</p>
            <h2>{{ "{:,.0f}".format(delivery.on_time) }}</h2>
        </div>

        <div class="card">
            <p>Late Deliveries</p>
            <h2>{{ "{:,.0f}".format(delivery.late) }}</h2>
        </div>
    </div>

    <h2 class="section-title">Customer Review Analysis</h2>

    <div class="kpis">
        <div class="card">
            <p>Average Review Score</p>
            <h2>{{ "%.2f"|format(reviews.average) }} / 5</h2>
        </div>

        <div class="card">
            <p>Positive Reviews</p>
            <h2>{{ "%.2f"|format(reviews.positive_percentage) }}%</h2>
        </div>

        <div class="card">
            <p>Negative Reviews</p>
            <h2>{{ "%.2f"|format(reviews.negative_percentage) }}%</h2>
        </div>

        <div class="card">
            <p>Total Reviews</p>
            <h2>{{ "{:,.0f}".format(reviews.total) }}</h2>
        </div>
    </div>

    <h2 class="section-title">Project Reports</h2>

    <div class="charts">
        <div class="chart-card">
            <h3>Monthly Sales</h3>
            <img class="report-image" src="/reports/monthly_sales_chart.png"
                 alt="Monthly sales chart">
        </div>

        <div class="chart-card">
            <h3>Delivery Performance</h3>
            <img class="report-image" src="/reports/delivery_performance_chart.png"
                 alt="Delivery performance chart">
        </div>

        <div class="chart-card">
            <h3>Customer Reviews</h3>
            <img class="report-image" src="/reports/customer_reviews_chart.png"
                 alt="Customer reviews chart">
        </div>
    </div>

</div>

<footer>
    E-commerce Analytics Project | Built with Python, Flask and Chart.js
</footer>

<script>
    new Chart(document.getElementById("categoryChart"), {
        type: "bar",
        data: {
            labels: {{ category_names | tojson }},
            datasets: [{
                label: "Revenue (R$)",
                data: {{ category_revenue | tojson }},
                backgroundColor: "#2563eb"
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            indexAxis: "y"
        }
    });

    new Chart(document.getElementById("paymentChart"), {
        type: "doughnut",
        data: {
            labels: {{ payment_names | tojson }},
            datasets: [{
                data: {{ payment_values | tojson }},
                backgroundColor: [
                    "#2563eb", "#16a34a", "#f59e0b", "#9333ea"
                ]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
</script>

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)