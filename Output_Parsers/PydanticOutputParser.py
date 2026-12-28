from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")


# The schema: field names, types and validation rules
class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(gt=18, description="Age of the person, must be above 18")
    city: str = Field(description="City the person lives in")


# Parses the model's reply into a Person object and validates it
parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Generate the name, age and city of a fictional {nationality} person.\n{format_instructions}",
    input_variables=["nationality"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

chain = template | model | parser

result = chain.invoke({"nationality": "Indian"})

print(result)
print(type(result))  # <class '__main__.Person'>

# Access the values as attributes, not dictionary keys
print(result.name, result.age, result.city)
