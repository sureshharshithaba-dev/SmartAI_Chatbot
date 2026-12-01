
import streamlit as st
from google import genai
from google.genai import types

# Website settings
st.set_page_config(
    page_title="SmartAI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Website heading
st.title("🤖 SmartAI Chatbot")
st.write("Welcome! I am your personal AI assistant.")
st.caption("Ask me anything about AI, ML, Python, studies and more.")

# Connect to Gemini
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=30000)
)
except Exception:
    st.error("Please configure your Gemini API key in secrets.toml.")
    st.stop()

# Store chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("SmartAI Assistant")
    st.write("Your AI learning companion.")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Type your question here...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    # Prepare conversation
    history = []

    for message in st.session_state.messages:
        role = "user" if message["role"] == "user" else "model"

        history.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("SmartAI is thinking..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=history,
                    config={
                        "system_instruction": (
                            "You are SmartAI, a friendly AI assistant. "
                            "Answer questions clearly and accurately. "
                            "Help users with Python, AI, machine learning, "
                            "coding, education and general knowledge. "
                            "Explain difficult topics in simple language."
                        )
                    }
                )

                answer = response.text

                if not answer:
                    answer = "Sorry, no response was generated."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"AI Error: {error}")
