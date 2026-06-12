import streamlit as st

st.set_page_config(page_title="AI Resume Ranker")

st.title("🤖 AI Resume Ranking System")

job = st.text_area("Enter Job Description")

candidate = st.text_input("Candidate Name")

skills = st.text_input("Enter Skills (Example: Python, C++, SQL)")

if st.button("Check Candidate"):
    st.success("Candidate Details")
    st.write("**Job Description:**", job)
    st.write("**Candidate Name:**", candidate)
    st.write("**Skills:**", skills)