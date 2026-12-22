import io

from fastapi import FastAPI, File, HTTPException, UploadFile
from pypdf import PdfReader
from redact import redact

app = FastAPI()

MAX_BYTES = 5 * 1024 * 1024  # 5 MB


@app.get("/health")
def health():
    return {"status": "ok"}


def extract_text(filename: str, data: bytes) -> str:
    name = filename.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".txt"):
        return data.decode("utf-8", errors="ignore")
    raise HTTPException(status_code=415, detail="Upload a .pdf or .txt file")


@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    data = await file.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(status_code=413, detail="File too large (5 MB max)")
    text = extract_text(file.filename or "", data).strip()
    if not text:
        raise HTTPException(status_code=422, detail="No readable text found in this file")
    return {"characters": len(text), "text": redact(text)}