
import streamlit as st
from google import genai
from google.genai import types
import os

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Application title
st.title("🤖 AI Chatbot")
st.write("Chat with an AI assistant powered by Google Gemini.")

# Gemini API configuration
api_key = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Please configure GEMINI_API_KEY.")
    st.stop()

client = genai.Client(api_key=api_key)

# Custom system instruction
system_instruction = """
You are a helpful AI assistant.
Answer questions clearly and simply.
Be polite and provide useful explanations.
"""

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[
                        {
                            "role": "user" if msg["role"] == "user" else "model",
                            "parts": [{"text": msg["content"]}]
                        }
                        for msg in st.session_state.messages
                    ],
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction
                    )
                )

                ai_response = response.text
                st.markdown(ai_response)

                st.session_state.messages.append(
                    {"role": "assistant", "content": ai_response}
                )

                if response.usage_metadata:
                    st.caption(
                        f"Total tokens: {response.usage_metadata.total_token_count}"
                    )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
