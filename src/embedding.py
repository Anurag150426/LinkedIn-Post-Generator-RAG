from langchain_huggingface import HuggingFaceEmbeddings

def get_embeddings():
    # Initialize the HuggingFaceEmbeddings with the specified model
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    