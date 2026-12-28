from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")

# 1st Prompt
template1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)

# 2nd Prompt
template2 = PromptTemplate(
    template="Write a 5 line summary on the following text:\n{text}",
    input_variables=["text"]
)

# Converts the model's AIMessage into a plain string
parser = StrOutputParser()

# topic -> report -> summary
# The dict passes the report string into template2 as {text}
chain = (
    template1
    | model
    | parser
    | {"text": RunnablePassthrough()}
    | template2
    | model
    | parser
)

result = chain.invoke({"topic": "black hole"})

print(result)
