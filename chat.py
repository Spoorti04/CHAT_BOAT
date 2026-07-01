from groq import Groq
from dotenv import load_dotenv
import os
import json
from datetime import datetime

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("❌ GROQ_API_KEY not found in .env file")
    exit()

# Initialize Groq Client
client = Groq(api_key=api_key)

# Conversation History
conversation_history = [
    {
        "role": "system",
        "content": """
        You are a helpful AI assistant.
        Answer clearly and professionally.
        """
    }
]

# Log file
LOG_FILE = "chat_log.json"


def save_chat(user_message, bot_response):
    """Save chats into JSON log file"""

    chat_entry = {
        "timestamp": str(datetime.now()),
        "user": user_message,
        "bot": bot_response
    }

    try:
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r") as file:
                data = json.load(file)
        else:
            data = []

        data.append(chat_entry)

        with open(LOG_FILE, "w") as file:
            json.dump(data, file, indent=4)

    except Exception as e:
        print("Logging Error:", e)


def get_response(user_input):
    """Get response from Groq"""

    conversation_history.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history,
        temperature=0.7,
        max_tokens=1024
    )

    response = completion.choices[0].message.content

    conversation_history.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    save_chat(user_input, response)

    return response


print("=" * 50)
print("🤖 Advanced Groq Chatbot")
print("Type 'exit' to quit")
print("Type 'history' to view conversation")
print("Type 'batch' for batch processing")
print("=" * 50)

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("👋 Goodbye!")
        break

    elif user_input.lower() == "history":

        print("\n------ CHAT HISTORY ------")

        for msg in conversation_history:
            if msg["role"] != "system":
                print(f"{msg['role'].upper()}: {msg['content']}")

        continue

    elif user_input.lower() == "batch":

        print("\nEnter multiple questions.")
        print("Type DONE when finished.\n")

        batch_questions = []

        while True:

            question = input("Question: ")

            if question.upper() == "DONE":
                break

            batch_questions.append(question)

        print("\n----- BATCH RESPONSES -----")

        for i, question in enumerate(batch_questions, start=1):

            try:
                response = get_response(question)

                print(f"\nQuestion {i}: {question}")
                print(f"Answer {i}: {response}")

            except Exception as e:
                print(f"Error on Question {i}: {e}")

        continue

    try:

        response = get_response(user_input)

        print(f"\nBot: {response}")

    except Exception as e:

        print("❌ Error:", e)