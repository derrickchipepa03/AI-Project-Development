import fitz  # PyMuPDF
import openai
import os
import requests
from dotenv import load_dotenv

# Load your OpenAI API key from .env file
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")


# 1. Extract text from PDF
def extract_text(file_path):
    doc = fitz.open(file_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    doc.close()
    return full_text


# 2. Build a prompt for GPT
def build_prompt(notes_text, question):
    prompt = (
        "Use the following notes to answer the question.\n\n"
        f"Notes:\n{notes_text}\n\n"
        f"Question: {question}"
    )
    return prompt

import os

def ask_gpt(prompt):
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
            "Content-Type": "application/json"
        },
        json={
            "model": "mistralai/mistral-7b-instruct",  # Free and reliable model
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    data = response.json()
    print("Response from OpenRouter:", data)
    return data["choices"][0]["message"]["content"]

# 4. Main controller function that brings it all together
def ask_study_buddy(file_path, question):
    text = extract_text(file_path)
    prompt = build_prompt(text, question)
    answer = ask_gpt(prompt)
    return answer