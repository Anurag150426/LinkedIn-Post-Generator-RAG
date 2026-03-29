# main.py

from fastapi import FastAPI, UploadFile, File
from src.pipeline import build_pipeline
from src.generator import generate_response
import shutil
import os

app = FastAPI()

UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# ✅ 1. Upload + Build Vector DB
@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Run pipeline
    build_pipeline(file_path)

    return {"message": "File uploaded and indexed successfully"}


# ✅ 2. Ask Question
@app.get("/ask/")
def ask(query: str):
    answer = generate_response(query)
    return {"response": answer}