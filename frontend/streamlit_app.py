import streamlit as st
import requests

st.title("ARCON Chatbot - test")

if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_input("Ask a question")

if st.button("Submit"):

    response = requests.post(
        "http://localhost:8000/chat",
        json={"question": query}
    )

    data = response.json()

    st.session_state.history.append((query, data["answer"]))

for q, a in st.session_state.history:
    st.write("User:", q)
    st.write("Bot:", a)