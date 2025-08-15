
from fastapi import FastAPI, UploadFile
from modules.summarizer import summarize_text
from modules.encryption import encrypt_text

app = FastAPI(title="Secure Document Summarization Tool")

@app.post("/summarize")
async def summarize(file: UploadFile):
    text = (await file.read()).decode("utf-8", errors="ignore")
    summary = summarize_text(text)
    encrypted = encrypt_text(summary)
    return {"summary_encrypted": encrypted}
