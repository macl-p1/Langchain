from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini-2026-03-17")

template = PromptTemplate.from_template(
    """Summarize the research topic: {topic}

Explanation style: {style}
Length: {length}

Include a simple analogy where it helps. If you are unsure about a fact, say so instead of guessing."""
)

st.header("Research Tool")

topic = st.text_input("Enter your research topic:")
style = st.selectbox("Explanation style", ["Beginner-friendly", "Technical", "Code-oriented", "Mathematical"])
length = st.selectbox("Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed)"])

if st.button("Generate Summary"):
    if topic.strip():
        prompt = template.invoke({"topic": topic, "style": style, "length": length})
        with st.spinner("Generating..."):
            result = model.invoke(prompt)
        st.write(result.content)
    else:
        st.warning("Enter a topic first.")
