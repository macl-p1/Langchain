from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    response = model.invoke(user_input)
    print(f"ChatGPT: {response.content}")