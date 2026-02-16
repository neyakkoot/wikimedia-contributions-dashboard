import json
import requests

def fetch_latest_data():
    # உங்கள் Python நிரலை இங்கே இயக்கவும்
    # contributionsData-ஐ JSON ஆக மாற்றி data.json-ல் சேமிக்கவும்
    
    data = [
        {
            "Sl.No": 1,
            "Wikimedia project": "Wikipedia",
            "User Name": "--Neyakkoo (5 தொகுப்புக)",
            "Edit Count": 5
        }
        # ... உங்கள் தரவுகள்
    ]
    
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    fetch_latest_data()
