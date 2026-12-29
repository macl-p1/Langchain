from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")

parser = StrOutputParser()

notes_prompt = PromptTemplate(
    template="Write short and simple notes on the following text:\n{text}",
    input_variables=["text"]
)

quiz_prompt = PromptTemplate(
    template="Write 5 question-answer pairs from the following text:\n{text}",
    input_variables=["text"]
)

merge_prompt = PromptTemplate(
    template="Merge these notes and quiz into a single study document.\n\nNotes:\n{notes}\n\nQuiz:\n{quiz}",
    input_variables=["notes", "quiz"]
)

# Parallel chain: both branches get the same input and run at the same time
# The output is a dict: {"notes": "...", "quiz": "..."}
parallel_chain = RunnableParallel(
    notes=notes_prompt | model | parser,
    quiz=quiz_prompt | model | parser,
)

# The dict fills {notes} and {quiz} in the merge prompt
merge_chain = merge_prompt | model | parser

chain = parallel_chain | merge_chain

text = """
A black hole is a region of space where gravity is so strong that nothing,
not even light, can escape. It forms when a massive star collapses under its
own weight at the end of its life. The boundary around a black hole is called
the event horizon. Black holes cannot be seen directly, but we can detect them
by their effect on nearby stars and gas.
"""

result = chain.invoke({"text": text})

print(result)
