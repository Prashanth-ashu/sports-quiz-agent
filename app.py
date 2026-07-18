import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load local .env (works locally)
load_dotenv()

# Get API key (Local first, then Streamlit Cloud)
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        st.error("❌ Gemini API Key not found.")
        st.stop()

# Configure Gemini
genai.configure(api_key=api_key)

# Create model
model = genai.GenerativeModel("gemini-2.5-flash")

# ---------------- UI ----------------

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

    if question.strip() == "":
        st.warning("Please enter a question.")

    elif not any(word in question.lower() for word in sports_keywords):
        st.warning("I can answer only sports-related questions.")

    else:
        prompt = f"""
You are a Sports Quiz Agent.

Rules:
- Answer ONLY sports-related questions.
- If the question is not about sports, reply exactly:
I can answer only sports-related questions.
- Keep answers short and accurate.

Question:
{question}
"""

        try:
            with st.spinner("Thinking..."):
                response = model.generate_content(prompt)

            st.success(response.text)

        except Exception as e:
            st.error(f"❌ Error: {e}")