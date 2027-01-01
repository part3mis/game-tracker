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
    1091500: "Cyberpunk 2077",
    1174180: "Red Dead Redemption 2",
    292030: "The Witcher 3",
    1593500: "God of War",
    1817070: "Spider-Man Remastered",
    2050650: "Resident Evil 4",
    2124490: "Silent Hill 2",
    1771300: "Kingdom Come: Deliverance II",
    2807960: "Battlefield 6",
    2369390: "Far Cry 6",
    1808500: "ARC Raiders",
    1282100: "Remnant II",
    1426210: "It Takes Two",
    534380: "Dying Light 2",
    221100: "DayZ",
    361420: "ASTRONEER",
    548430: "Deep Rock Galactic",
    275850: "No Man's Sky",
    105600: "Terraria",
    367520: "Hollow Knight",
    1145360: "Hades",
    620: "Portal 2",
    632470: "Disco Elysium",
    427520: "Factorio",
    440: "Team Fortress 2",
    230410: "Warframe",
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
