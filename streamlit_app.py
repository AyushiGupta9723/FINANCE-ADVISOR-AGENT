import streamlit as st
import requests

API_URL = "http://api:8000/chat"

st.set_page_config(page_title="Finance Advisor Chatbot", page_icon="💰")
st.title("💰 Finance Advisor Chatbot")

# -----------------------------
# Session state
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "memory" not in st.session_state:
    st.session_state.memory = {
        "age": None,
        "income": None,
        "expense": None,
        "goal": None
    }

# -----------------------------
# Render chat history (ONLY HERE)
# -----------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# Chat input (ONLY input method)
# -----------------------------
user_input = st.chat_input("Type your message here...")

if user_input:
    # 1️⃣ Append user message ONCE
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    payload = {
        "message": user_input,
        **st.session_state.memory
    }

    try:
        res = requests.post(API_URL, json=payload)
        res.raise_for_status()
        data = res.json()

        reply = data.get("response", "⚠️ No response")

        # Update memory if backend sends it
        for key in st.session_state.memory:
            if key in data and data[key] is not None:
                st.session_state.memory[key] = data[key]

    except Exception as e:
        reply = f"❌ Error: {e}"

    # 2️⃣ Append assistant message ONCE
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.markdown(reply)
