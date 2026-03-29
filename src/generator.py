# generator.py

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from src.vectordb import search
import os
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    return ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.1-8b-instant"
    )

def generate_response(query: str):
    # Step 1: Retrieve relevant chunks
    context_docs = search(query)
    context = "\n".join(context_docs)

    # Step 2: Prompt
    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""
You are a LinkedIn content writer.

Use the context below to generate a high-quality LinkedIn post.

Context:
{context}

Question:
{question}

Write an engaging LinkedIn post:
"""
    )

    # Step 3: LLM
    llm = get_llm()
    final_prompt = prompt.format(context=context, question=query)

    response = llm.invoke(final_prompt)

    return response.content