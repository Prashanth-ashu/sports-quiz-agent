import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("🏆 Sports Quiz Agent")

st.write("Ask me anything about sports!")

question = st.text_input("Enter your question")

sports_keywords = [
    "cricket", "football", "soccer", "tennis", "basketball", "hockey",
    "badminton", "volleyball", "kabaddi", "golf", "rugby", "fifa",
    "ipl", "odi", "t20", "test match", "olympics", "world cup",
    "virat", "dhoni", "rohit", "kohli", "player", "match", "runs",
    "wicket", "goal", "bat", "ball", "sport", "sports"
]

if st.button("Ask"):

    if not any(word in question.lower() for word in sports_keywords):
        st.warning("I can answer only sports-related questions.")

    else:
        prompt = f"""
You are a Sports Quiz Agent.

Answer ONLY sports-related questions.

If the question is not related to sports, reply exactly:

I can answer only sports-related questions.

Question:
{question}
"""

        response = model.generate_content(prompt)

        st.success(response.text)