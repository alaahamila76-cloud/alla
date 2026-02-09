import streamlit as st
from database import get_connection
import pandas as pd

st.title("🛠️ لوحة التحكم")

conn = get_connection()
df = pd.read_sql("SELECT first_name, last_name, age FROM users", conn)
conn.close()

st.dataframe(df)

st.page_link("app.py", label="⬅️ خروج")
