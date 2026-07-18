# Sports Quiz Agent

## Description
This is a Streamlit-based Sports Quiz Agent powered by the Google Gemini API. It answers only sports-related questions and politely refuses to answer non-sports questions.

## Features
- Answers sports-related questions.
- Rejects non-sports questions.
- Built using Streamlit and Google Gemini.

## Requirements
- Python 3.10+
- Google Gemini API Key

## Installation

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

3. Run the application:

```bash
streamlit run app.py
```

## Project Structure

```
sports-quiz-agent/
│── app.py
│── requirements.txt
│── README.md
└── .env
```

## Example Questions

Sports:
- Who is Virat Kohli?
- Who won the FIFA World Cup 2022?
- Who is MS Dhoni?

Non-Sports:
- What is Python?
- What is AI?

The application responds to non-sports questions with:

```
I can answer only sports-related questions.
```