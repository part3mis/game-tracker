import os
from pathlib import Path

import pandas as pd
import psycopg
import streamlit as st
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

QUERY = """
    SELECT name,
           (collected_at AT TIME ZONE 'America/Los_Angeles')::date AS day,
           AVG(players)::float AS avg_players,
           MIN(price)::float AS lowest_price
    FROM snapshots
    GROUP BY name, day
    ORDER BY name, day
"""


@st.cache_data(ttl=600)  # reuse the result for 10 minutes
def load_data():
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        cursor = connection.execute(QUERY)
        columns = [column.name for column in cursor.description]
        return pd.DataFrame(cursor.fetchall(), columns=columns)


st.title("Steam game tracker")
data = load_data()

game = st.selectbox("Game", data["name"].unique())
history = data[data["name"] == game].set_index("day")

st.subheader("Average players per day")
st.line_chart(history["avg_players"])

st.subheader("Lowest price per day (USD)")
if history["lowest_price"].notna().any():
    st.line_chart(history["lowest_price"])
else:
    st.write("This game is free.")

st.dataframe(history[["avg_players", "lowest_price"]])
