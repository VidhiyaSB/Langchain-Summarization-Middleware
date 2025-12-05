# LangChain Summarization Middleware

A chat agent implementation using LangChain's SummarizationMiddleware with Google Gemini AI. Automatically summarizes conversation history when it exceeds token or message limits.

## Features

- **Automatic Summarization**: Triggers when tokens ≥ 4000 or messages > 20
- **Two Interfaces**: CLI and Streamlit web UI
- **Google Gemini Integration**: Uses gemini-2.5-flash model
- **Conversation Memory**: Maintains context across interactions

## Setup

### 1. Install Dependencies

```bash
pip install langchain langchain-google-genai streamlit
```

### 2. Configure API Key

Edit `.env` file and add your Google API key:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

## Usage

### CLI Version

```bash
python langchain_summarization.py
```

Type your messages and press Enter. Type `exit` or `quit` to stop.

### Streamlit Web UI

```bash
streamlit run streamlit_app.py
```

Opens a chat interface in your browser at `http://localhost:8501`

## How It Works

- **Main Model**: Handles user interactions
- **Summary Model**: Condenses conversation history when limits are reached
- **Middleware**: Automatically manages summarization without manual intervention
- **Thread ID**: Maintains conversation state across sessions

## Files

- `langchain_summarization.py` - CLI chat interface
- `streamlit_app.py` - Web-based chat UI
- `.env` - API key configuration
