import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()
6
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY not found in .env")
    st.stop()

client = Groq(api_key=api_key)

# Chat History File
HISTORY_FILE = "chat_history.json"

def load_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
    except:
        return []

def save_history(history):
    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)

def ask_ai(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

# Page Config
st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Learning Assistant")

# Sidebar
st.sidebar.title("Features")

st.sidebar.success("Answer Questions")
st.sidebar.success("Follow-up Questions")
st.sidebar.success("Interview Questions")
st.sidebar.success("Quiz Generator")
st.sidebar.success("Learning Roadmap")

# Load History
if "history" not in st.session_state:
    st.session_state.history = load_history()

# User Input
user_input = st.text_input(
    "Enter your topic or question"
)

if st.button("Generate"):

    if user_input:

        # Main Answer
        answer = ask_ai(user_input)

        # Follow-ups
        followups = ask_ai(
            f"Generate 5 follow-up learning questions for {user_input}"
        )

        # Interview Questions
        interview = ask_ai(
            f"Generate 10 interview questions on {user_input}"
        )

        # Quiz
        quiz = ask_ai(
            f"Generate 5 MCQ quiz questions with answers on {user_input}"
        )

        # Roadmap
        roadmap = ask_ai(
            f"Create a step-by-step learning roadmap for {user_input}"
        )

        # Display Output
        st.subheader("📚 Answer")
        st.write(answer)

        st.subheader("📌 Follow-up Questions")
        st.write(followups)

        st.subheader("💼 Interview Questions")
        st.write(interview)

        st.subheader("📝 Quiz")
        st.write(quiz)

        st.subheader("🗺️ Learning Roadmap")
        st.write(roadmap)

        # Save History
        st.session_state.history.append(
            {
                "question": user_input,
                "answer": answer
            }
        )

        save_history(st.session_state.history)

# Sidebar History
st.sidebar.title("📜 History")

for item in reversed(st.session_state.history):

    st.sidebar.write(
        "Q: " + item["question"]
    )