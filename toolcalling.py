from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage

from rich import print

# Tool function
def get_text_lenght(text: str) -> int:
    """Return the number in the given text."""
    return len(text)

tools = {
    "get_text_lenght": get_text_lenght
}

llm = ChatMistralAI(model="mistral-small-2506")

# Bind tool
llm_with_tools = llm.bind_tools([get_text_lenght])

messages = []

query = HumanMessage(content="Return the number of characters in the following text: 'Hello, how are you?'")
messages.append(query)

# First LLM call
result = llm_with_tools.invoke(messages)
messages.append(result)

# Tool execution
if result.tool_calls:
    tool_name = result.tool_calls[0]["name"]
    tool_args = result.tool_calls[0]["args"]

    tool_output = tools[tool_name](**tool_args)

    messages.append({
        "role": "tool",
        "content": str(tool_output),
        "name": tool_name,
        "tool_call_id": result.tool_calls[0]["id"]
    })

# Final LLM response
final_result = llm_with_tools.invoke(messages)
print(final_result.content)