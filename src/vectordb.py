from langchain_community.vectorstores import Chroma
from src.embedding import get_embeddings

PERSIST_DIR="./chroma_db"

def store_chunks(chunks):
    embeddings=get_embeddings()
    vectordb=Chroma.from_documents(documents=chunks,embedding=embeddings,persist_directory=PERSIST_DIR)
    return vectordb

def get_vectordb():
    embeddings=get_embeddings()
    return Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings
    )
    return vectordb

def search(topic: str, k: int = 5):
    vectordb = get_vectordb()
    results = vectordb.similarity_search(topic, k=k)
    return [r.page_content for r in results]