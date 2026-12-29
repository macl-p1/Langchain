from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")

# Converts the model's AIMessage into a plain string
parser = StrOutputParser()

# 1st Prompt
report_prompt = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)

# 2nd Prompt
summary_prompt = PromptTemplate(
    template="Give the 5 most important points from the following text:\n{text}",
    input_variables=["text"]
)

# Serial chain: each step runs after the previous one, using its output
# topic -> report -> 5 points
chain = (
    report_prompt
    | model
    | parser
    | (lambda report: {"text": report})  # name the report so summary_prompt can use it
    | summary_prompt
    | model
    | parser
)

result = chain.invoke({"topic": "black holes"})

print(result)
