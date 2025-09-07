
# Webflow CMS Export Script

This script connects to the Webflow CMS API and exports all collections and items to JSON and CSV files.

## Setup

1. Create a `.env` file in the root directory:

```
WEBFLOW_API_TOKEN=your_webflow_token_here
SITE_ID=your_site_id_here
```

2. Install dependencies:
```
pip install requests pandas python-dotenv
```

3. Run the script:
```
python export_webflow.py
```

All exported data will be saved in the `webflow_exports/` folder.
