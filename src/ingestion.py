from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter   
def load_posts(post_file:str):
    loader= TextLoader(post_file,encoding="utf-8")
    documents=loader.load()
    return documents

def split_posts(documents:list,chunk_size:int=500,chunk_overlap:int=50): 
    splitter=RecursiveCharacterTextSplitter(chunk_size=chunk_size,chunk_overlap=chunk_overlap)
    chunks=splitter.split_documents(documents)
    return chunks 
