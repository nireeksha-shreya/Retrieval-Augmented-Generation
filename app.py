import streamlit as st
from rag import ask_question

st.set_page_config(page_title="Review AI", layout="wide")

st.title("🛍️ E-commerce Review Analyzer (RAG AI)")
st.write("Ask questions about product reviews")

question = st.text_input("Enter your question:")

if st.button("Ask AI"):
    if question:
        answer = ask_question(question)
        st.write("### AI Answer:")
        st.write(answer)