"""
Task 4 — Visualizations
TrendPulse Project

This script loads the analysed data and creates three charts
using Matplotlib. It also combines them into a dashboard.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------------------------------
# Step 1: Setup
# -----------------------------------------------------------

# Determine base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# Create outputs directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load the analysed CSV
file_path = os.path.join(DATA_DIR, "trends_analysed.csv")

if not os.path.exists(file_path):
    raise FileNotFoundError(
        f"{file_path} not found. Please run task3_analysis.py first."
    )

df = pd.read_csv(file_path)
print(f"Loaded data: {df.shape}")

# Helper function to shorten long titles
def shorten_title(title, max_length=50):
    return title if len(title) <= max_length else title[:max_length] + "..."

# -----------------------------------------------------------
# Chart 1: Top 10 Stories by Score (Horizontal Bar Chart)
# -----------------------------------------------------------

top_stories = df.sort_values(by="score", ascending=False).head(10)
top_stories["short_title"] = top_stories["title"].apply(shorten_title)

plt.figure(figsize=(10, 6))
plt.barh(top_stories["short_title"], top_stories["score"])
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Stories by Score")
plt.gca().invert_yaxis()  # Highest score at the top
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "chart1_top_stories.png"))
plt.close()

# -----------------------------------------------------------
# Chart 2: Stories per Category (Bar Chart)
# -----------------------------------------------------------

category_counts = df["category"].value_counts()

plt.figure(figsize=(8, 6))
plt.bar(category_counts.index, category_counts.values,
        color=["#4E79A7", "#F28E2B", "#E15759", "#76B7B2", "#59A14F"])
plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Stories per Category")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "chart2_categories.png"))
plt.close()

# -----------------------------------------------------------
# Chart 3: Score vs Comments (Scatter Plot)
# -----------------------------------------------------------

plt.figure(figsize=(8, 6))

# Separate popular and non-popular stories
popular = df[df["is_popular"] == True]
non_popular = df[df["is_popular"] == False]

plt.scatter(popular["score"], popular["num_comments"],
            color="green", label="Popular", alpha=0.7)
plt.scatter(non_popular["score"], non_popular["num_comments"],
            color="red", label="Not Popular", alpha=0.7)

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "chart3_scatter.png"))
plt.close()

# -----------------------------------------------------------
# Bonus: Combined Dashboard
# -----------------------------------------------------------

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Dashboard Chart 1
axes[0].barh(top_stories["short_title"], top_stories["score"], color="#4E79A7")
axes[0].set_title("Top 10 Stories")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()

# Dashboard Chart 2
axes[1].bar(category_counts.index, category_counts.values,
            color=["#F28E2B", "#E15759", "#76B7B2", "#59A14F", "#EDC948"])
axes[1].set_title("Stories per Category")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Count")
axes[1].tick_params(axis='x', rotation=45)

# Dashboard Chart 3
axes[2].scatter(popular["score"], popular["num_comments"],
                color="green", label="Popular", alpha=0.7)
axes[2].scatter(non_popular["score"], non_popular["num_comments"],
                color="red", label="Not Popular", alpha=0.7)
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")
axes[2].legend()

# Overall dashboard title
fig.suptitle("TrendPulse Dashboard", fontsize=16)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig(os.path.join(OUTPUT_DIR, "dashboard.png"))
plt.close()

print(f"Charts saved in: {OUTPUT_DIR}")