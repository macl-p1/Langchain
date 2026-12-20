from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    response = model.invoke(user_input)
    print(f"ChatGPT: {response.content}")