import os
import json
import time
import logging
from datetime import datetime

import requests

logger = logging.getLogger("pipeline.ingestion")


def fetch_and_store_weather(api_key, cities, raw_dir):
    """Fetch current weather for a list of cities and store raw JSON files.

    Returns list of saved file paths.
    """
    os.makedirs(raw_dir, exist_ok=True)
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    saved_files = []

    for city in cities:
        params = {"q": city, "appid": api_key, "units": "metric"}
        try:
            resp = requests.get(base_url, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            # attach fetch timestamp
            data["_fetched_at"] = datetime.utcnow().isoformat() + "Z"

            ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
            filename = f"{city.replace(' ', '_')}_{ts}.json"
            path = os.path.join(raw_dir, filename)
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False, indent=2)
            saved_files.append(path)
            logger.info("Saved raw weather for %s -> %s", city, path)
        except Exception as e:
            logger.exception("Failed to fetch weather for %s: %s", city, e)
        time.sleep(1)

    return saved_files
