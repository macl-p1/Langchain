# LangChain practice

Small scripts from learning LangChain.

| Folder | What it covers |
|---|---|
| `Langchain_Models` | LLMs, chat models and embeddings, using Gemini and Hugging Face |
| `Langchain_Prompts` | Static and dynamic prompts, chat templates, message history and a simple chatbot, using OpenAI |
| `Structured_Outputs` | Getting structured data back, with `TypedDict` and Pydantic |

## Run one

```bash
pip install -r requirements.txt
```

Add the keys for the providers you want to use to a `.env` file, such as `OPENAI_API_KEY`. Then:

```bash
python Langchain_Prompts/chatbot.py
```

Most scripts call a paid API.
