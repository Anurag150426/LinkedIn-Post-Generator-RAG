from src.ingestion import load_posts,split_posts
from src.vectordb import store_chunks

def build_pipeline(posts_file:str):
    documents=load_posts(posts_file)
    chunks=split_posts(documents)
    store_chunks(chunks)
    print("Pipeline executed successfully!")