
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

reviews = pd.read_csv(
    CLEAN_DIR / "olist_order_reviews_dataset.csv"
)

# Average review score
average_score = reviews["review_score"].mean()

# Count reviews by score
review_distribution = (
    reviews["review_score"]
    .value_counts()
    .sort_index()
)

# Positive reviews: 4 and 5 stars
positive_reviews = reviews[
    reviews["review_score"] >= 4
]

# Negative reviews: 1 and 2 stars
negative_reviews = reviews[
    reviews["review_score"] <= 2
]

positive_percentage = (
    len(positive_reviews) / len(reviews)
) * 100

negative_percentage = (
    len(negative_reviews) / len(reviews)
) * 100

print("=" * 65)
print("               CUSTOMER REVIEW ANALYSIS")
print("=" * 65)

print("\n1. TOTAL REVIEWS")
print(len(reviews))

print("\n2. AVERAGE REVIEW SCORE")
print(round(average_score, 2))

print("\n3. REVIEW DISTRIBUTION")
print(review_distribution.to_string())

print("\n4. POSITIVE REVIEWS (4-5 STARS)")
print(len(positive_reviews))
print(f"Percentage: {positive_percentage:.2f}%")

print("\n5. NEGATIVE REVIEWS (1-2 STARS)")
print(len(negative_reviews))
print(f"Percentage: {negative_percentage:.2f}%")

# Save reports
REPORT_DIR.mkdir(parents=True, exist_ok=True)

review_distribution.to_csv(
    REPORT_DIR / "review_distribution.csv",
    header=["Total_Reviews"]
)

review_summary = pd.DataFrame({
    "Metric": [
        "Total Reviews",
        "Average Review Score",
        "Positive Reviews",
        "Positive Percentage",
        "Negative Reviews",
        "Negative Percentage"
    ],
    "Value": [
        len(reviews),
        round(average_score, 2),
        len(positive_reviews),
        round(positive_percentage, 2),
        len(negative_reviews),
        round(negative_percentage, 2)
    ]
})

review_summary.to_csv(
    REPORT_DIR / "review_summary.csv",
    index=False
)

print("\nReview reports saved successfully.")

print("\n" + "=" * 65)
print("           REVIEW ANALYSIS COMPLETED")
print("=" * 65)
