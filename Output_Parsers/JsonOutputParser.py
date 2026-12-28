from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")

# Parses the model's reply (JSON text) into a Python dict
parser = JsonOutputParser()

template = PromptTemplate(
    template=(
        "Give me 5 facts about {topic}.\n"
        "Use the keys 'topic' and 'facts', where 'facts' is a list of strings.\n"
        "{format_instructions}"
    ),
    input_variables=["topic"],
    # Filled in once, so you don't pass it on every invoke
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

chain = template | model | parser

result = chain.invoke({"topic": "black hole"})

print(result)
print(type(result))  # <class 'dict'>

# Access the values like any dictionary
for fact in result["facts"]:
    print("-", fact)
