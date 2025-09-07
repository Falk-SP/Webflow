
import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
API_TOKEN = os.getenv("WEBFLOW_API_TOKEN")
SITE_ID = os.getenv("SITE_ID")

# Set headers for authentication
headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "accept-version": "1.0.0"
}

# Base URL for Webflow API
BASE_URL = "https://api.webflow.com"

# Step 1: Get all collections for the site
collections_url = f"{BASE_URL}/sites/{SITE_ID}/collections"
collections_response = requests.get(collections_url, headers=headers)
collections = collections_response.json()

# Create output directory
os.makedirs("webflow_exports", exist_ok=True)

# Step 2: For each collection, fetch all items and export to JSON and CSV
for collection in collections:
    collection_id = collection["_id"]
    collection_name = collection["name"].replace(" ", "_")
    print(f"Exporting collection: {collection_name}")

    # Fetch items
    items_url = f"{BASE_URL}/collections/{collection_id}/items?limit=100"
    items_response = requests.get(items_url, headers=headers)
    items_data = items_response.json()
    items = items_data.get("items", [])

    # Export to JSON
    json_path = f"webflow_exports/{collection_name}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        import json
        json.dump(items, f, ensure_ascii=False, indent=2)

    # Export to CSV
    if items:
        df = pd.json_normalize(items)
        csv_path = f"webflow_exports/{collection_name}.csv"
        df.to_csv(csv_path, index=False)

print("Export completed. All data saved in 'webflow_exports' folder.")
