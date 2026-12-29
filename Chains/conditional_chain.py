from typing import Literal

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnablePassthrough
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")

parser = StrOutputParser()


# The schema forces the classifier to answer with one of these three words
class Feedback(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"] = Field(
        description="Sentiment of the feedback"
    )


classify_prompt = PromptTemplate(
    template="Classify the sentiment of this feedback:\n{feedback}",
    input_variables=["feedback"]
)

classify_chain = classify_prompt | model.with_structured_output(Feedback)

positive_prompt = PromptTemplate(
    template="Write a short thank-you reply to this positive feedback:\n{feedback}",
    input_variables=["feedback"]
)

negative_prompt = PromptTemplate(
    template="Write a short apology reply to this negative feedback:\n{feedback}",
    input_variables=["feedback"]
)

neutral_prompt = PromptTemplate(
    template="Write a short reply asking for more details about this feedback:\n{feedback}",
    input_variables=["feedback"]
)

# Conditional chain: only the first branch whose condition is True runs
# The last argument has no condition; it is the default
branch_chain = RunnableBranch(
    (lambda x: x["result"].sentiment == "positive", positive_prompt | model | parser),
    (lambda x: x["result"].sentiment == "negative", negative_prompt | model | parser),
    neutral_prompt | model | parser,
)

# assign() keeps the original {feedback} and adds the classification as "result"
chain = RunnablePassthrough.assign(result=classify_chain) | branch_chain

result = chain.invoke({"feedback": "The phone's battery drains within two hours."})

print(result)
