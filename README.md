# AI Chatbot Using Google Gemini

## Project Overview
This project is an AI-powered chatbot developed using Python, Streamlit, and Google's Gemini API. It allows users to interact with an AI assistant through a simple web interface.

## Features
- AI-generated responses using Google Gemini.
- Interactive chat interface using Streamlit.
- Conversation history management.
- Custom system instructions.
- Token usage tracking.
- API error handling.
- Secure API key configuration.

## Technologies Used
- Python
- Streamlit
- Google Gen AI SDK
- Google Gemini API

## Project Structure
```text
AI-Chatbot-Module-3/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── secrets.toml
```

## Installation and Setup

1. Clone the repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.streamlit/secrets.toml` file and configure your Gemini API key:

```toml
GEMINI_API_KEY = "your_api_key"
```

4. Run the application:

```bash
streamlit run app.py
```

## Project Objective
To develop a functional AI chatbot using an LLM API and demonstrate API integration, conversation management, custom instructions, and token usage tracking.

## Author
AI Chatbot Module 3 Project