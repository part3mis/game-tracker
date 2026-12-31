import os
from datetime import datetime, timezone
from pathlib import Path

import psycopg
from dotenv import load_dotenv

from collect import collect  # reuse the function from step 1

# Read DATABASE_URL from the .env file next to this script
load_dotenv(Path(__file__).parent / ".env")


def save(rows):
    collected_at = datetime.now(timezone.utc)
    url = os.environ["DATABASE_URL"]

    # The "with" block saves on success and closes the connection
    with psycopg.connect(url) as connection:
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO snapshots
                    (collected_at, app_id, name, players, price, discount)
                VALUES
                    (%(collected_at)s, %(app_id)s, %(name)s,
                     %(players)s, %(price)s, %(discount)s)
                """,
                [{**row, "collected_at": collected_at} for row in rows],
            )
            cursor.execute("SELECT COUNT(*) FROM snapshots")
            total = cursor.fetchone()[0]

    print(f"Saved {len(rows)} rows to Neon. The table now has {total}.")


if __name__ == "__main__":
    save(collect())
