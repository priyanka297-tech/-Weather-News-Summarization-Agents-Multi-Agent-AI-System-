from langchain.tools import tool


@tool
def get_greeting(name : str) -> str:
    """Generate a greeting message for the given name."""
    
    return f"Hello, {name}, Welcome to the world of programming."

result = get_greeting.invoke({"name": "Priyanka"})
print(result)