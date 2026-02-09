import psycopg2
import streamlit as st

def get_connection():
    return psycopg2.connect(
        host=st.secrets["db.rztwzybzgcbctldpkywu.supabase.co"],
        database=st.secrets["postgres"],
        user=st.secrets["postgres"],
        password=st.secrets["postgresql://postgres:[YOUR-PASSWORD]@db.rztwzybzgcbctldpkywu.supabase.co:5432/postgres"],
        port=st.secrets["5432"]
    )
