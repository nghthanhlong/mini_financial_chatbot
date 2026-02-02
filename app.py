import streamlit as st
from chatbot import FinancialChatBot

DB_FILE='financial_chatbot.db'
THRESHOLD=0.5

st.set_page_config(page_title="Financial Chatbot",page_icon="💰", layout="wide")

@st.cache_resource
def load_chatbot():
    return FinancialChatBot(db_file=DB_FILE, threshold=THRESHOLD)

if 'messages' not in st.session_state:
    st.session_state.messages=[]
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hello! I'm FinLit, your financial literacy assistant. Ask me anything about personal finance, budgeting, saving, or investing!"
    })

try:
    chatbot = load_chatbot()
except Exception as e:
    st.error("Error loading chatbot.")
    st.info("Make sure 'financial_chatbot.db' exists. Run 'python database.py' to create it.")
    st.stop()

st.sidebar.header("FinLit")
st.sidebar.write("Your personal financial chatbot")

if st.sidebar.button("Clear Chat History"):
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Chat cleared! How can I help you today?"
    })
    st.rerun()

st.title("💬 FinLit Chatbot")
st.caption("Ask me anything about personal finance!")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything about personal finance!"):
    st.session_state.messages.append({
        "role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response, confidence = chatbot.get_response(prompt)
        st.markdown(response)

    with st.expander("Response Details"):
        st.write(f"**Confidence Score:** {confidence:.2%}")

        # Color-coded confidence indicator
        if confidence > 0.7:
            st.success("High confidence match!")
        elif confidence > chatbot.threshold:
            st.info("✓ Good match")
        else:
            st.warning("Low confidence - try rephrasing your question")

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

st.sidebar.markdown("___")
st.sidebar.caption("Built with love")