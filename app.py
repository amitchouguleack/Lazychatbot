import streamlit as st
import random
from rag import get_response  # Make sure rag.py is in the same folder

# 💬 Lazychatbot UI
st.set_page_config(page_title="Lazychatbot 💬", page_icon="💡")
st.title("🧠 Lazychatbot: SoulFuel Edition")
st.caption("Comfort AI for curious minds — built with love, not latency 🍲✨")

# Affirmation engine
affirmations = [
    "You're doing great 💪",
    "Let's find clarity together 🌈",
    "Every question deserves a soulful answer ✨",
    "Healing starts with understanding 💬",
    "You're not alone — let's explore this together 🧠"
]
affirmation = random.choice(affirmations)

# Input field
query = st.text_input("Ask me anything:")

# Response logic
if query:
    with st.spinner("Thinking soulful thoughts..."):
        answer = get_response(query)
        st.markdown(f"{affirmation}\n\n{answer}")

# Footer
st.markdown("---")
st.caption("🛠️ Built by Amit Chougule • Remixable • MIT Licensed")
