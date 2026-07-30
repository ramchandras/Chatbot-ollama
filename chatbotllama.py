import os

import streamlit as st
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM

# Load environment variables
load_dotenv()

# LangSmith Configuration
os.environ["LANGSMITH_TRACING"] = os.getenv("LANGSMITH_TRACING", "true")
os.environ["LANGSMITH_ENDPOINT"] = os.getenv(
    "LANGSMITH_ENDPOINT",
    "https://api.smith.langchain.com"
)
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGSMITH_PROJECT"] = os.getenv(
    "LANGSMITH_PROJECT",
    "Chatbotollama"
)

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful AI assistant. Answer the user's questions accurately and clearly."
        ),
        (
            "user",
            "Question: {question}"
        )
    ]
)

# Streamlit UI
st.set_page_config(page_title="LangChain + Ollama", page_icon="🤖")

st.title("🤖 LangChain + Ollama + LangSmith")

question = st.text_input("Ask your question")

# Ollama LLM
llm = OllamaLLM(model="llama2")

# Output Parser
output_parser = StrOutputParser()

# LCEL Chain
chain = prompt | llm | output_parser

if question:
    with st.spinner("Generating response..."):
        response = chain.invoke({"question": question})

    st.success("Done!")
    st.write(response)