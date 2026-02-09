import streamlit as st
from database import get_connection

st.title("🔑 تسجيل دخول")

name = st.text_input("الاسم")
password = st.text_input("كلمة المرور", type="password")

if st.button("دخول"):
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "SELECT * FROM users WHERE first_name=%s AND password=%s",
        (name, password)
    )
    user = c.fetchone()
    conn.close()

    if user:
        st.success("تم تسجيل الدخول")
        st.switch_page("pages/3_صفحة_المستخدم.py")
    else:
        st.error("بيانات خاطئة")

