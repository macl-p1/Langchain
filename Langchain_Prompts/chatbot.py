from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")

chat_history = []

while True:
    user_input = input("User: ")
    chat_history.append({"role": "user", "content": user_input})
    if user_input.lower() == "exit":
        break
    response = model.invoke(chat_history)
    chat_history.append({"role": "assistant", "content": response.content})
    print(f"ChatGPT: {response.content}")

print(f"Chat session ended. {chat_history}")