import streamlit as st
from buddy_logic import ask_study_buddy
import fitz
import os
from dotenv import load_dotenv
import openai

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("📚 Study Buddy (Simple Version)")

uploaded_file = st.file_uploader("Upload your notes (PDF)", type="pdf")
question = st.text_input("Ask a question about your notes")

if uploaded_file and question:
    file_path = f"data/{uploaded_file.name}"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    answer = ask_study_buddy(file_path, question)
    st.markdown("### 🤖 Answer:")
    st.write(answer)