import os

from fastapi import FastAPI, UploadFile, File # type: ignore
from fastapi.middleware.cors import CORSMiddleware # type: ignore

from rag import build_vector_db, ask_question

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    return {"message": "Medical RAG API Running"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    print("Uploading:", file.filename)

    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        f.write(await file.read())

    print("Building vector DB...")

    build_vector_db(path)

    print("Done!")

    return {"message": "PDF uploaded and indexed"}


@app.post("/chat")
async def chat(data: dict):

    question = data["question"]

    answer = ask_question(question)

    return {"answer": answer}