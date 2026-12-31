import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from collect import collect  # reuse the function from step 1

# Keep the database next to this script, wherever you run it from
DB_PATH = Path(__file__).parent / "games.db"


def save(rows):
    collected_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    connection = sqlite3.connect(DB_PATH)

    with connection:  # saves (commits) if everything inside succeeds
        connection.execute("""
            CREATE TABLE IF NOT EXISTS snapshots (
                collected_at TEXT    NOT NULL,
                app_id       INTEGER NOT NULL,
                name         TEXT    NOT NULL,
                players      INTEGER,
                price        REAL,
                discount     INTEGER
            )
        """)
        connection.executemany(
            """
            INSERT INTO snapshots
            VALUES (:collected_at, :app_id, :name, :players, :price, :discount)
            """,
            [{**row, "collected_at": collected_at} for row in rows],
        )

    total = connection.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0]
    connection.close()
    print(f"Saved {len(rows)} rows. The table now has {total}.")


if __name__ == "__main__":
    save(collect())
