from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini-2026-03-17")  

st.header("Research Tool")

user_input = st.text_input("Enter your research topic:")

if st.button("Generate Summary"):
    if user_input.strip():
        result = model.invoke(f"Summarize the research topic: {user_input}")
        st.write(result.content)
    else:
        st.warning("Enter a topic first.")