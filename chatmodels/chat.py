# from dotenv import load_dotenv
# from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
# load_dotenv()
# from langchain_google_genai import ChatGoogleGenerativeAI
# # from langchain.chat_models import init_chat_model
#
# import os
# # os.getenv("GOOGLE_API_KEY")
# model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite")
# print("Select the option to change AI mode")
# print("1. Angry Mode")
# print("2. funny mode")
# print("3. sad mode")
#
# choice = int(input("Enter your choice: "))
# if choice == 1:
#     mode = "You are Angry Ai response in Aggressively "
# elif choice == 2:
#     mode = "You are Funny Ai response in funny way and joking "
# elif choice == 3:
#     mode = "You are Sad Ai response in sad way "
#
# messages = [
#     SystemMessage(content= mode)
# ]
# while True:
#     print("------------------------ welcome type 0 to exit the application")
#     prompt = input("you : ")
#     messages.append(HumanMessage(content=prompt))
#     if prompt == "0":
#         break
#     response = model.invoke(messages)
#     #messages.append(response.content)
#     messages.append(AIMessage(content=response.content))
#     print("Bot : ", response.content)
#

import os
from dotenv import load_dotenv

import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

load_dotenv()

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(
    page_title="AI Personality Chat",
    page_icon="🤖",
    layout="wide"
)

# -----------------------
# CUSTOM CSS
# -----------------------
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.stChatMessage {
    border-radius: 15px;
}

.title {
    text-align:center;
    font-size:40px;
    font-weight:bold;
    margin-bottom:10px;
}

.subtitle {
    text-align:center;
    color:gray;
    margin-bottom:30px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------
# HEADER
# -----------------------
st.markdown(
    '<div class="title">🤖 AI Personality Chat</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Chat with Gemini in different personalities</div>',
    unsafe_allow_html=True
)

# -----------------------
# SIDEBAR
# -----------------------
with st.sidebar:

    st.header("⚙️ Configuration")

    model_name = st.selectbox(
        "Select Gemini Model",
        [
            "gemini-2.5-flash-lite",
            "gemini-2.5-flash",
            "gemini-2.5-pro"
        ]
    )

    personality = st.radio(
        "Choose Personality",
        [
            "😡 Angry",
            "😂 Funny",
            "😢 Sad"
        ]
    )

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.info(
        f"Messages: "
        f"{len(st.session_state.get('messages', []))}"
    )

# -----------------------
# PERSONALITY PROMPTS
# -----------------------
personality_prompts = {
    "😡 Angry":
        "You are an angry AI. Reply aggressively but do not use abusive language.",

    "😂 Funny":
        "You are a funny AI. Reply with jokes, humor and entertaining comments.",

    "😢 Sad":
        "You are a sad AI. Reply in a melancholic and emotional style."
}

system_prompt = personality_prompts[personality]

# -----------------------
# MODEL
# -----------------------
llm = ChatGoogleGenerativeAI(
    model=model_name,
    temperature=0.8
)

# -----------------------
# SESSION STATE
# -----------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------
# DISPLAY CHAT
# -----------------------
for message in st.session_state.messages:

    role = message["role"]

    with st.chat_message(role):
        st.markdown(message["content"])

# -----------------------
# USER INPUT
# -----------------------
prompt = st.chat_input(
    "Type your message..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    langchain_messages = [
        SystemMessage(content=system_prompt)
    ]

    for msg in st.session_state.messages:

        if msg["role"] == "user":
            langchain_messages.append(
                HumanMessage(content=msg["content"])
            )

        else:
            langchain_messages.append(
                AIMessage(content=msg["content"])
            )

    response = llm.invoke(langchain_messages)

    with st.chat_message("assistant"):

        placeholder = st.empty()

        displayed_text = ""

        for word in response.content.split():

            displayed_text += word + " "

            placeholder.markdown(displayed_text)

        placeholder.markdown(response.content)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response.content
        }
    )