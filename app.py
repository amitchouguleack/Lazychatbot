import streamlit as st
from rag import get_response

st.title("💬 Lazychatbot")
query = st.text_input("Ask me anything:")
if query:
    answer = get_response(query)
    st.write(answer)
