import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

st.set_page_config(
    page_title="Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("AI Chatbot")
st.write("Choose how you want the chatbot to behave.")

if "history" not in st.session_state:
    st.session_state.history = []

if "mode" not in st.session_state:
    st.session_state.mode = None

if st.session_state.mode is None:
    choice = st.radio(
        "Select chatbot behaviour:",
        ["Normal Chatbot", "Developer", "Teacher"]
    )

    if st.button("Start Chat"):
        if choice == "Normal Chatbot":
            mode = "Behave normally and answer the user's questions clearly."

        elif choice == "Developer":
            mode = "Behave like a helpful software developer. Explain technical concepts clearly and provide code examples when needed."

        else:
            mode = "Behave like a helpful teacher. Explain concepts simply with examples."

        st.session_state.mode = mode
        st.session_state.history = [
            SystemMessage(content=mode)
        ]
        st.rerun()

else:
    model = ChatMistralAI(model="mistral-medium-latest")

    for message in st.session_state.history:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.write(message.content)

        elif isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.write(message.content)

    user_input = st.chat_input("Type your message...")

    if user_input:
        st.session_state.history.append(
            HumanMessage(content=user_input)
        )

        with st.chat_message("user"):
            st.write(user_input)

        response = model.invoke(st.session_state.history)

        st.session_state.history.append(
            AIMessage(content=response.content)
        )

        with st.chat_message("assistant"):
            st.write(response.content)

    if st.button("New Chat"):
        st.session_state.history = []
        st.session_state.mode = None
        st.rerun()