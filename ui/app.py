
import streamlit as st
import requests

st.title("RAG QA System")

question = st.text_input("Enter your question:")

if st.button("Ask"):
    resp = requests.post("http://localhost:8000/ask", json={"question": question})
    st.write(resp.json()["answer"])
