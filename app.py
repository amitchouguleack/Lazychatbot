import streamlit as st
from rag import get_response  # Make sure rag.py is in the same folder

# 💬 Lazychatbot UI
st.set_page_config(page_title="Lazychatbot 💬", page_icon="💡")
st.title("💬 Lazychatbot")
st.caption("Diagnosing symptoms with love, not latency ✨")

# Input field
query = st.text_input("Ask me anything:")

# Response logic
if query:
    with st.spinner("Thinking soulful thoughts..."):
        answer = get_response(query)
        affirmation = "🌟 You're doing great. Here's what I found:"
        st.markdown(f"{affirmation}\n\n{answer}")
