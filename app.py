import streamlit as st

st.title("Sentiment Analysis App")
st.write("Enter text below to analyze its sentiment:")

text = st.text_input("Your text:")
if text:
    st.write("🔍 Analyzing sentiment... (AI model coming soon!)")
