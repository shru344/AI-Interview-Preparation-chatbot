import streamlit as st
from chatbot import generate_question
from evaluator import evaluate_answer

st.set_page_config(
    page_title="AI Interview Preparation Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Interview Preparation Chatbot")

st.write("Practice technical interviews with AI-powered feedback!")

st.divider()

# Select Job Role
role = st.selectbox(
    "Select Your Job Role",
    [
        "Python Developer",
        "AI Engineer",
        "ML Engineer",
        "Data Scientist",
        "GenAI Engineer"
    ]
)

# Select Interview Topic
topic = st.selectbox(
    "Select Interview Topic",
    [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "Generative AI",
        "SQL",
        "RAG",
        "LLM",
        "embeddings"
    ]
)

# Select Difficulty
difficulty = st.selectbox(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

# Generate Question
if st.button("Generate Interview Question"):

    with st.spinner("Generating interview question..."):

        try:
            question = generate_question(role, topic, difficulty)

            st.session_state.question = question

        except Exception as e:
            st.error(f"Error generating question: {e}")

# Display Question
if "question" in st.session_state:

    st.subheader("📝 Interview Question")

    st.write(st.session_state.question)

    answer = st.text_area(
        "Enter Your Answer",
        height=150
    )

    # Evaluate Answer
    if st.button("Evaluate My Answer"):

        if answer.strip():

            with st.spinner("Evaluating your answer..."):

                try:
                    feedback = evaluate_answer(
                        st.session_state.question,
                        answer
                    )

                    st.subheader("📊 AI Evaluation")

                    st.markdown(feedback)

                except Exception as e:
                    st.error(f"Evaluation error: {e}")

        else:
            st.warning("Please enter your answer first.")

st.divider()

st.caption(
    "Built with Python, Streamlit, LangChain and Gemini API"
)