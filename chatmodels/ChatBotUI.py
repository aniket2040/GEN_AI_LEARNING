import os
from dotenv import load_dotenv
import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="Gemini Chat UI", page_icon="💬", layout="centered")

st.title("💬 Gemini Chat UI")
st.caption("A simple Streamlit chat app powered by Google Gemini")

# --- Sidebar ---
with st.sidebar:
    st.header("Settings")
    model_name = st.text_input("Model", value="gemini-2.5-flash-lite")
    system_prompt = st.text_area(
        "System prompt",
        value="You are a diplomatic person.",
        height=120,
    )
    show_raw = st.toggle("Show raw conversation", value=False)

    st.divider()
    st.subheader("API Key")
    if not os.getenv("GOOGLE_API_KEY"):
        st.warning("GOOGLE_API_KEY is not set in your environment.")
    else:
        st.success("GOOGLE_API_KEY found.")

    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = [SystemMessage(content=system_prompt)]
        st.rerun()

# --- Session state ---
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=system_prompt)]

# Keep system prompt updated if user edits it
if st.session_state.messages and isinstance(st.session_state.messages[0], SystemMessage):
    st.session_state.messages[0] = SystemMessage(content=system_prompt)
else:
    st.session_state.messages.insert(0, SystemMessage(content=system_prompt))

# --- Model init ---
try:
    model = ChatGoogleGenerativeAI(model=model_name)
except Exception as e:
    st.error(f"Failed to initialize model: {e}")
    st.stop()

# --- Render chat history ---
for msg in st.session_state.messages:
    if isinstance(msg, SystemMessage):
        continue
    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

# --- Input ---
user_prompt = st.chat_input("Type your message here...")

if user_prompt:
    st.session_state.messages.append(HumanMessage(content=user_prompt))
    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = model.invoke(st.session_state.messages)
                reply = response.content
            except Exception as e:
                reply = f"Error: {e}"
            st.markdown(reply)

    st.session_state.messages.append(AIMessage(content=reply))

# --- Optional raw view ---
if show_raw:
    st.divider()
    st.subheader("Raw messages")
    for i, msg in enumerate(st.session_state.messages):
        st.write(f"{i+1}. {msg.__class__.__name__}: {msg.content}")
