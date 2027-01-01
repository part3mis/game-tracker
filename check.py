import time
from collect import GAMES, STORE_URL, get_json

for app_id, name in GAMES.items():
    entry = get_json(STORE_URL, {"appids": app_id, "filters": "basic"})[str(app_id)]
    print(name, "->", entry.get("data", {}).get("name", "NOT FOUND"))
    time.sleep(1.5)
