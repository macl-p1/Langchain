from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-mini")
# schema
class Review(TypedDict):

    key_themes: Annotated[list[str], "Write down all the key themes discussed in the review in a list"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[Literal["pos", "neg"], "Return sentiment of the review either negative, positive or neutral"]
    pros: Annotated[Optional[list[str]], "Write down all the pros inside a list"]
    cons: Annotated[Optional[list[str]], "Write down all the cons inside a list"]
    name: Annotated[Optional[str], "Write the name of the reviewer"]
    

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""# iPhone 16 Pro Max Review: A Powerful Flagship with a Few Caveats

I recently upgraded to the iPhone 16 Pro Max, and I must say, it's an absolute powerhouse! The A18 Pro chip makes everything lightning fast—whether I'm gaming, multitasking, or editing photos. The battery easily lasts a full day even with heavy use, and fast charging is a lifesaver when I'm in a pinch.

The Camera Control button is a great touch for quick shots and adjusting settings, though I don't use it often. What really blew me away is the 48MP Fusion camera—the night mode is stunning, capturing crisp, vibrant images even in low light. The 5x telephoto zoom actually works well for distant objects, but anything beyond that loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, iOS still comes with bloatware—why do I need five different Apple apps for things third-party services already provide? The $1,199+ price tag is also a hard pill to swallow.

**Pros:**
- Insanely powerful A18 Pro chip (great for gaming and productivity)
- Stunning 48MP Fusion camera with impressive zoom capabilities
- Long battery life with fast charging
- Camera Control button is unique and useful

**Cons:**
- Heavy and large—awkward for one-handed use
- Pre-installed Apple apps you may never use
- Expensive starting price

**Review by Gaurav**
""")

print(result)