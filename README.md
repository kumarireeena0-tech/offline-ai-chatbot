# offline-ai-chatbot# Offline AI Chatbot 🤖

A chatbot that runs fully offline on my laptop using Python, Streamlit and Ollama (Llama 3.2).

## Features
- Chat interface in the browser
- Remembers the conversation
- Works without internet
- No GPU required

## Tech Stack
Python, Streamlit, Ollama, Llama 3.2

## How to run
1. Install Ollama and run: `ollama pull llama3.2`
2. Install libraries: `pip install streamlit ollama`
3. Run: `python -m streamlit run ai_website.py`
4. Open `localhost:8501` in the browser

## What I learned
- Building a web UI with Streamlit
- Using a local LLM with Python
- Managing chat history with session state
