import time
import requests

# Steam app ID -> name (the ID is the number in a game's store page URL)
GAMES = {
    730: "Counter-Strike 2",
    570: "Dota 2",
    1245620: "Elden Ring",
    413150: "Stardew Valley",
    1086940: "Baldur's Gate 3",
    3764200: "Resident Evil Requiem",
    1903340: "Clair Obscur: Expedition 33",
    252490: "Rust",
    990080: "Hogwarts Legacy",
    3240220: "GTA V Enhanced",
}

PLAYERS_URL = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/"
STORE_URL = "https://store.steampowered.com/api/appdetails"


def get_json(url, params):
    """Request a URL and turn the JSON reply into Python objects."""
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()  # stop with an error on a bad reply
    return response.json()


def get_player_count(app_id):
    data = get_json(PLAYERS_URL, {"appid": app_id})
    return data["response"].get("player_count")


def get_price(app_id):
    """Return (price in USD, discount %), or (None, None) if no price is listed."""
    params = {"appids": app_id, "cc": "us", "filters": "price_overview"}
    entry = get_json(STORE_URL, params)[str(app_id)]
    data = entry.get("data") or {}  # free games come back with empty data
    price = data.get("price_overview")
    if price is None:
        return None, None
    return price["final"] / 100, price["discount_percent"]  # Steam sends cents


def collect():
    rows = []
    for app_id, name in GAMES.items():
        try:
            players = get_player_count(app_id)
            price, discount = get_price(app_id)
        except (requests.RequestException, KeyError, ValueError) as error:
            print(f"Skipped {name}: {error}")
            continue
        rows.append({"app_id": app_id, "name": name, "players": players,
                     "price": price, "discount": discount})
        time.sleep(1.5)  # pause so we don't hammer Steam
    return rows


if __name__ == "__main__":
    for row in collect():
        print(row)
