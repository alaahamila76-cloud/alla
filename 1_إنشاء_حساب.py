import streamlit as st
from database import get_connection

st.title("📝 إنشاء حساب")

with st.form("register"):
    first = st.text_input("الاسم")
    last = st.text_input("اللقب")
    age = st.number_input("العمر", 1, 120)
    password = st.text_input("كلمة المرور", type="password")
    submit = st.form_submit_button("إنشاء")

if submit:
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO users (first_name, last_name, age, password) VALUES (%s,%s,%s,%s)",
        (first, last, age, password)
    )
    conn.commit()
    conn.close()

    st.success("تم إنشاء الحساب")
    st.switch_page("pages/3_صفحة_المستخدم.py")
