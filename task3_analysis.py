"""
Task 3 — Analysis with Pandas & NumPy
TrendPulse Project

This script loads the cleaned CSV data, performs exploratory
analysis using Pandas and NumPy, adds new columns, and saves
the analysed data for visualization.
"""

import pandas as pd
import numpy as np
import os

# -----------------------------------------------------------
# Step 1: Load the Clean CSV File
# -----------------------------------------------------------

# Determine the base directory of the script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Path to the cleaned CSV file
file_path = os.path.join(DATA_DIR, "trends_clean.csv")

# Check if the file exists
if not os.path.exists(file_path):
    raise FileNotFoundError(
        f"'{file_path}' not found. Please run task2_data_processing.py first."
    )

# Load the data into a Pandas DataFrame
df = pd.read_csv(file_path)
print(f"Loaded data: {df.shape}")

# -----------------------------------------------------------
# Step 2: Explore the Data
# -----------------------------------------------------------

print("\nFirst 5 rows:")
print(df.head())

# Calculate average score and comments using Pandas
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {avg_score:,.0f}")
print(f"Average comments: {avg_comments:,.0f}")

# -----------------------------------------------------------
# Step 3: Basic Analysis with NumPy
# -----------------------------------------------------------

scores = df["score"].to_numpy()
comments = df["num_comments"].to_numpy()

mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)
max_score = np.max(scores)
min_score = np.min(scores)

print("\n--- NumPy Stats ---")
print(f"Mean score   : {mean_score:,.0f}")
print(f"Median score : {median_score:,.0f}")
print(f"Std deviation: {std_score:,.0f}")
print(f"Max score    : {max_score:,}")
print(f"Min score    : {min_score:,}")

# Category with the most stories
category_counts = df["category"].value_counts()
top_category = category_counts.idxmax()
top_category_count = category_counts.max()

print(f"\nMost stories in: {top_category} ({top_category_count} stories)")

# Story with the most comments
most_commented_row = df.loc[df["num_comments"].idxmax()]
print(
    f"Most commented story: \"{most_commented_row['title']}\" "
    f"— {most_commented_row['num_comments']:,} comments"
)

# -----------------------------------------------------------
# Step 4: Add New Columns
# -----------------------------------------------------------

# Engagement: how much discussion per upvote
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular: True if score is above the average score
df["is_popular"] = df["score"] > avg_score

# -----------------------------------------------------------
# Step 5: Save the Analysed Data
# -----------------------------------------------------------

output_file = os.path.join(DATA_DIR, "trends_analysed.csv")
df.to_csv(output_file, index=False)

print(f"\nSaved to {output_file}")