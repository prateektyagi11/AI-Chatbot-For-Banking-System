from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv

from rag import ingest_file, retrieve

import os
import shutil


load_dotenv()

client = Groq(
    api_key=os.getenv(
        "GROQ_API_KEY"
    )
)

app = FastAPI()
@app.get("/")
def home():

    return FileResponse(
        "static/index.html"
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


app.mount(
"/static",
StaticFiles(
directory="static"
),
name="static"
)


history = {}


class ChatRequest(BaseModel):
    session_id: str
    message: str


@app.get("/health")
def health():

    return {
        "status": "ok"
    }


@app.post("/upload")
async def upload(
    file: UploadFile = File(...)
):

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    path = (
        f"uploads/{file.filename}"
    )

    with open(
        path,
        "wb"
    ) as f:

        shutil.copyfileobj(
            file.file,
            f
        )

    ingest_file(path)

    return {
        "message":
        "uploaded"
    }


@app.post("/chat")
def chat(
    req: ChatRequest
):

    docs = retrieve(
        req.message
    )

    context = "\n".join(
        [
            d.page_content
            for d in docs
        ]
    )

    response = (
        client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {

                    "role":
                    "system",

                    "content":
                    f"""
Banking assistant.

Use only:

{context}
"""

                },

                {

                    "role":
                    "user",

                    "content":
                    req.message

                }

            ]

        )
    )

    reply = (
        response
        .choices[0]
        .message
        .content
    )

    return {
        "reply":
        reply
    }