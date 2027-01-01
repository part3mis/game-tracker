# Steam Game Tracker

<<<<<<< HEAD
I wanted to know if sales actually get more people playing a game. Steam shows how many people are playing right now, so I started saving that number, along with the price, for 36 games.

A GitHub Actions job is set to run every 4 hours (it's sometimes late). It runs `store.py`, which gets the data using `collect.py` and saves it to a Postgres database on Neon. `dashboard.py` is a small Streamlit app where I can pick a game and see its players and price by day. `check.py` makes sure I have the right Steam ID for each game.
=======
I wanted to know if sales actually get more people playing a game. Steam shows the number of current active players, so I track that number along with the price for 35+ games.

A GitHub Actions job is set to run every 4 hours. It runs `store.py`, which gets the data using `collect.py` and saves it to a Postgres database on Neon. `dashboard.py` is a small Streamlit app where I can pick a game and see its players and price by day. `check.py` makes sure I have the right Steam ID for each game.
>>>>>>> d9d69debeaade6dedc30b9864e1961072aafc639

I started in December 2026, in the middle of the winter sale, so I don't have results yet. I also only get to see how this sale ends, not how it starts. Holidays, weekends and updates change player counts too, so I keep some free and rarely discounted games to compare against.

## Run it yourself

1. Install the packages:
   ```
   pip install requests "psycopg[binary]" python-dotenv streamlit pandas
   ```
2. Create a Postgres table:
   ```sql
   CREATE TABLE snapshots (
       collected_at TIMESTAMPTZ NOT NULL,
       app_id       INTEGER     NOT NULL,
       name         TEXT        NOT NULL,
       players      INTEGER,
       price        NUMERIC(10,2),
       discount     INTEGER
   );
   ```
3. Add a `.env` file containing `DATABASE_URL="your-connection-string"`.
4. Collect a snapshot with `python store.py`, then open the dashboard with `python -m streamlit run dashboard.py`.

## To do

- Compare players before and after the sale ends
- Put the dashboard online (with a read-only database login)
