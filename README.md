# AI Interview Preparation Chatbot 🤖

## Project Overview
The AI Interview Preparation Chatbot is an interactive web application designed to help job seekers prepare for technical interviews using Generative AI.

It uses Google Gemini API to generate interview questions, provide relevant answers, and evaluate users' responses with helpful feedback.

## Features
- AI-generated interview questions.
- Technical interview preparation.
- AI-powered answer generation.
- Evaluation of user responses.
- Personalized feedback to improve interview performance.
- Interactive user interface using Streamlit.

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- LangChain
- Generative AI
- Prompt Engineering

## Project Architecture
- **app.py:** Handles the Streamlit user interface and user interactions.
- **chatbot.py:** Manages chatbot functionality and generates AI responses.
- **evaluate.py:** Evaluates user answers and provides feedback.

## How to Run the Project

1. Clone the repository.
2. Install the required dependencies.
3. Configure your Google Gemini API key in the `.env` file.
4. Run the application using Streamlit.

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Objective
To provide an AI-powered platform that helps freshers and job seekers improve their technical interview skills and build confidence through interactive practice.
