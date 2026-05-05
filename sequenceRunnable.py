from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Prompt Template
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple words"
)

# 2. Model
model = ChatMistralAI(model = "mistral-small-2506")

# 3. Output Parser
parser = StrOutputParser()

# # step by step  manual flow

# # Formate the prompt
# formatted_prompt = prompt.format(topic="Machine Learning")

# # call the model manually
# response = model(formatted_prompt)

# # parser the output manually 
# final_output = parser.parse(response.content)

chain = prompt | model | parser
result = chain.invoke("Machine Learning")
print(result)