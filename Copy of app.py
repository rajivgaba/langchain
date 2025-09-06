#https://python.langchain.com/v0.2/docs/tutorials/llm_chain/
#!/usr/bin/env python
from typing import List

from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_ollama.llms import OllamaLLM
from langserve import add_routes
import uvicorn
from config import api_key
import openai,os
openai.api_key = api_key
os.environ["OPENAI_API_KEY"] = api_key

# create config file which contains api_key

# 1. Create prompt template
system_template = "Translate the following into {language}:"
prompt_template = ChatPromptTemplate.from_messages([
    ('system', system_template),
    ('user', '{text}')
])

# 2. Create model
model = ChatOpenAI()
# model = OllamaLLM(model="llama3.2")

# 3. Create parser
parser = StrOutputParser()

# 4. Create chain
chain = prompt_template | model | parser


# 4. App definition
app = FastAPI(
  title="LangChain Server",
  version="1.0",
  description="A simple API server using LangChain's Runnable interfaces",
)

# 5. Adding chain route

add_routes(
    app,
    chain,
    path="/chain",
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)

#LangServe service comes with a simple built-in UI for configuring and invoking the application with streaming output and visibility into intermediate steps. 
#http://localhost:8000/chain/playground/

#we can interact with the served chain as if it were running client-side
#from langserve import RemoteRunnable
#remote_chain = RemoteRunnable("http://localhost:8000/chain/")
#remote_chain.invoke({"language": "italian", "text": "hi"})