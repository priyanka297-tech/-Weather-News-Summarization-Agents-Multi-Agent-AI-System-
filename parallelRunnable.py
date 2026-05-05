from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableLambda

model = ChatMistralAI(model = "mistral-small-2506")
parser = StrOutputParser()

# Two different prompts
short_prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in 1-2 lines")
long_prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in detail with examples")

# input 
topic = "Machine Learning"

# Parallel Runnable
chain  = RunnableParallel({
    "short": RunnableLambda(lambda x:x ["short"]) | short_prompt | model | parser,
    "long": RunnableLambda(lambda x:x ["long"]) | long_prompt | model | parser
})

result = chain.invoke({"short": {"topic": "MAchine Learning"},
                       "long": {"topic": "Deep Learning"}
                       })

print(result["short"])
print(result["long"])

