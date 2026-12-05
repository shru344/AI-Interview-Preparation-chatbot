import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0.7

)
def extract_text(response):
    if isinstance(response.content, str):
        return response.content

    if isinstance(response.content, list):
        return "\n".join(
            item["text"]
            for item in response.content
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return str(response.content)

def generate_question(role, topic,difficulty):
    prompt = f"""
    You are an experienced technical interviewer.

    Generate one interview question for:
    Job Role: {role}
    Topic: {topic}

    Keep the question suitable for a fresher.
    """

    response = llm.invoke(prompt)
    return extract_text(response)