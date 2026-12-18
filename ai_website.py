import streamlit as st
import ollama

st.title("🤖 My AI Chatbot")
st.caption("Running on my laptop, without internet!")

# Create an empty chat history the first time the page loads
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show all the old messages on the screen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Box at the bottom where the user types
question = st.chat_input("Ask something...")

if question:
    # 1. Save and show the user's message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    # 2. Send the whole conversation to the AI
    response = ollama.chat(model="llama3.2", messages=st.session_state.messages)
    answer = response["message"]["content"]

    # 3. Save and show the AI's answer
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.write(answer)