"""
Task 2 — Clean the Data & Save as CSV
TrendPulse Project
"""

import pandas as pd
import os
from glob import glob

# -------------------------------
# Step 1: Ensure 'data' directory exists
# -------------------------------
data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

# -------------------------------
# Step 2: Find the latest JSON file
# -------------------------------
json_files = glob(os.path.join(data_dir, "trends_*.json"))

if not json_files:
    print("❌ No JSON files found in the 'data/' directory.")
    print("👉 Please run 'task1_data_collection.py' first to generate the file.")
    print(f"📂 Current working directory: {os.getcwd()}")
    exit()

# Select the most recent JSON file
latest_json = max(json_files, key=os.path.getctime)

# -------------------------------
# Step 3: Load the JSON file
# -------------------------------
df = pd.read_json(latest_json)
print(f"Loaded {len(df)} stories from {latest_json}")

# -------------------------------
# Step 4: Data Cleaning
# -------------------------------

# Remove duplicates
df = df.drop_duplicates(subset="post_id")
print(f"After removing duplicates: {len(df)}")

# Remove rows with missing essential fields
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# Ensure correct data types
df["score"] = pd.to_numeric(df["score"], errors="coerce").fillna(0).astype(int)
df["num_comments"] = pd.to_numeric(
    df["num_comments"], errors="coerce"
).fillna(0).astype(int)

# Remove low-quality stories
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# Strip extra whitespace from titles
df["title"] = df["title"].str.strip()

# -------------------------------
# Step 5: Save Cleaned Data
# -------------------------------
output_file = os.path.join(data_dir, "trends_clean.csv")
df.to_csv(output_file, index=False)

print(f"\n✅ Saved {len(df)} rows to {output_file}")

# -------------------------------
# Step 6: Print Summary
# -------------------------------
print("\n📊 Stories per category:")
print(df["category"].value_counts())