import json
import time
import pandas as pd
from datetime import datetime
from curl_cffi import requests
from concurrent.futures import ThreadPoolExecutor

def fetch_quadrant(x, y, zoom=2):
    url = f"https://www.marinetraffic.com/getData/get_data_json_4/z:{zoom}/X:{x}/Y:{y}/station:0"
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-GB,en;q=0.9",
        "Referer": "https://www.marinetraffic.com/",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
    }
    try:
        response = requests.get(url, headers=headers, impersonate="chrome120", timeout=15)
        if response.status_code == 200:
            data = response.json()
            if "data" in data and "rows" in data["data"]:
                return data["data"]["rows"]
    except Exception as e:
        pass
    return []

def run_scraper():
    all_rows = []
    quadrants = [(0,0), (0,1), (1,0), (1,1)]
    
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(fetch_quadrant, x, y) for x, y in quadrants]
        for future in futures:
            all_rows.extend(future.result())

    if not all_rows:
        return None
        
    df = pd.DataFrame(all_rows)
    df = df.drop_duplicates(subset=['SHIP_ID'])
    
    return df
