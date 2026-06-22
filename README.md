# AI Chatbot using Groq

A simple AI chatbot prototype powered by the Groq Python SDK and Llama 3.1. This project includes both a terminal-based chatbot and a Streamlit web interface for interactive AI conversations.

## Features

- Chat with an AI assistant using the Groq API
- Supports a terminal mode (`chatbot.py`)
- Web-based interface using Streamlit (`app.py`)
- Uses the `llama-3.1-8b-instant` model for fast conversational responses

## Requirements

- Python 3.10 or newer
- `groq` Python package
- `streamlit` package for the web app
- Groq API key

## Setup

1. Clone or copy the project files to your local machine.
2. Install dependencies:

```bash
pip install groq streamlit
```

3. Set your Groq API key as an environment variable:

**Windows (PowerShell)**
```powershell
$env:GROQ_API_KEY = "your_api_key_here"
```

**macOS / Linux**
```bash
export GROQ_API_KEY="your_api_key_here"
```

## Usage

### Terminal Chatbot

Run the terminal-based chatbot:

```bash
python chatbot.py
```

Type messages at the prompt and receive responses from the AI assistant.

### Streamlit Web App

Run the Streamlit interface:

```bash
streamlit run app.py
```

Open the local URL shown in your browser to chat with the AI.

## Project Files

- `chatbot.py` - terminal-based chat interface
- `app.py` - Streamlit web chat interface

## Notes

- Keep conversation history in `messages` to preserve context across the chat.
- Update `GROQ_API_KEY` with your actual API key before running.
- Make sure your environment is connected to the internet for API requests.

## License

This project is provided as-is for learning and experimentation.