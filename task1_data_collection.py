"""
TrendPulse - Task 1: Fetch Data from HackerNews API

This script:
1. Fetches the top 500 trending story IDs from HackerNews.
2. Retrieves details for each story.
3. Categorizes stories based on keywords in their titles.
4. Collects up to 25 stories per category (125 total).
5. Saves the collected data to a JSON file in the data/ folder.
"""

import requests
import json
import os
import time
from datetime import datetime

# -----------------------------------------------------------
# Configuration
# -----------------------------------------------------------

# HackerNews API endpoints
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# Required header for API requests
HEADERS = {"User-Agent": "TrendPulse/1.0"}

# Maximum number of stories per category
MAX_PER_CATEGORY = 25

# Category keywords (case-insensitive)
CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# -----------------------------------------------------------
# Helper Function: Assign Category
# -----------------------------------------------------------

def assign_category(title):
    """
    Assigns a category to a story based on keywords
    found in its title (case-insensitive).
    """
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return None  # Return None if no keyword matches


# -----------------------------------------------------------
# Step 1: Fetch Top Story IDs
# -----------------------------------------------------------

def fetch_top_story_ids():
    """
    Fetches the first 500 top story IDs from HackerNews.
    """
    try:
        response = requests.get(TOP_STORIES_URL, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()[:500]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching top stories: {e}")
        return []


# -----------------------------------------------------------
# Step 2: Fetch Story Details
# -----------------------------------------------------------

def fetch_story_details(story_id):
    """
    Fetches details for a single story.
    If the request fails, it prints an error and returns None.
    """
    try:
        response = requests.get(ITEM_URL.format(story_id), headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None


# -----------------------------------------------------------
# Step 3: Collect and Categorize Stories
# -----------------------------------------------------------

def collect_stories():
    """
    Collects up to 25 stories for each category.
    Waits 2 seconds after completing each category.
    """
    top_story_ids = fetch_top_story_ids()
    collected_stories = []

    # Track how many stories have been collected per category
    category_counts = {category: 0 for category in CATEGORIES}

    for category in CATEGORIES:
        print(f"\nCollecting stories for category: {category}")

        for story_id in top_story_ids:
            # Stop collecting if the category limit is reached
            if category_counts[category] >= MAX_PER_CATEGORY:
                break

            story = fetch_story_details(story_id)
            if not story:
                continue

            # Ensure the item is a valid story with a title
            if story.get("type") != "story" or not story.get("title"):
                continue

            # Assign category based on title
            assigned_category = assign_category(story["title"])
            if assigned_category != category:
                continue

            # Extract required fields
            story_data = {
                "post_id": story.get("id"),
                "title": story.get("title"),
                "category": assigned_category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": datetime.now().isoformat(timespec="seconds")
            }

            collected_stories.append(story_data)
            category_counts[category] += 1

            print(f"Collected ({category_counts[category]}/{MAX_PER_CATEGORY}) - {story['title']}")

        # Wait 2 seconds after completing each category
        print(f"Completed category '{category}'. Waiting for 2 seconds...")
        time.sleep(2)

    return collected_stories


# -----------------------------------------------------------
# Step 4: Save Data to JSON File
# -----------------------------------------------------------

def save_to_json(stories):
    """
    Saves the collected stories to a JSON file in the data/ directory.
    """
    # Create the data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)

    # Generate filename with current date
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    # Save the data to the JSON file
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(stories, file, indent=4, ensure_ascii=False)

    print(f"\nCollected {len(stories)} stories. Saved to {filename}")


# -----------------------------------------------------------
# Main Execution
# -----------------------------------------------------------

if __name__ == "__main__":
    stories = collect_stories()

    if stories:
        save_to_json(stories)
    else:
        print("No stories were collected.")