from chatbot import llm, extract_text

def evaluate_answer(question, answer):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate the candidate's answer.

    Interview Question:
    {question}

    Candidate Answer:
    {answer}

    Provide the evaluation in this format:

    1. Score out of 10
    2. What the candidate did well
    3. Missing concepts
    4. Areas for improvement
    5. A better sample answer

    Keep the feedback simple and beginner-friendly.
    """

    response = llm.invoke(prompt)

    return extract_text(response)
