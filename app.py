import streamlit as st

st.title("AI Study Notes Generator")

text = st.text_area("Paste your notes")

if st.button("Generate Summary"):
    st.write("AI summary will appear here")