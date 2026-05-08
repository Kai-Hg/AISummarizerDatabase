import streamlit as st
from gemini import summarize_text
from db import *

st.title("AI-Summarizer")

uploaded_file=st.file_uploader("Upload .txt files",type=["txt"])

if uploaded_file is not None:
    st.success("File uploaded successfully!")
    st.write("Filename:",uploaded_file.name)
    text = uploaded_file.read().decode("utf-8")
    st.subheader("Docmment content")
    st.write(text)

if st.button("Generate Summary"):
    summary = summarize_text(text)
    st.subheader("Summary Text")
    st.write(summary)
    save_summaries(uploaded_file.name,text,summary)

st.divider()
st.subheader("History")
history = get_history()

for item in history:
    summary_id, file_name, summary, created_at = item

    with st.expander(f"{file_name} - {created_at}"):
        st.write(summary)