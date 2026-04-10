import streamlit as st
from backend import summarize_text
import json

st.set_page_config(page_title="AI Summarizer", layout="centered")

st.title("🧠 AI Text Summarizer ")

text = st.text_area("Enter your text:")

if st.button("Summarize"):
    if text.strip():
        output = summarize_text(text)

        try:
            data = json.loads(output)

            st.subheader("📌 Summary")
            st.write(data.get("summary"))

            st.subheader("🔑 Key Points")
            for point in data.get("key_points", []):
                st.write(f"- {point}")

            st.subheader("💬 Sentiment")
            st.write(data.get("sentiment"))

        except:
            st.error("Model did not return valid JSON. Raw output:")
            st.write(output)
    else:
        st.warning("Please enter some text.")