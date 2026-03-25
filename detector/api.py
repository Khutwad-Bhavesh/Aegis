from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from detector import detect, load_model
from masker import mask, regex_entities
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str
    mode: Optional[str] = "smart"  # smart or generic

@app.on_event("startup")
def startup():
    load_model()

@app.options("/analyze")
def options_analyze():
    return {}

@app.post("/analyze")
def analyze(inp: TextInput):
    entities    = detect(inp.text)
    regex_ents  = regex_entities(inp.text)
    all_entities = entities + regex_ents
    masked      = mask(inp.text, all_entities, mode=inp.mode)
    return {
        "original": inp.text,
        "masked":   masked,
        "entities": all_entities,
        "mode":     inp.mode
    }

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), mode: str = "smart"):
    content = await file.read()
    if file.filename.endswith((".txt", ".csv")):
        text = content.decode("utf-8", errors="ignore")
    elif file.filename.endswith(".pdf"):
        try:
            import pypdf
            reader = pypdf.PdfReader(io.BytesIO(content))
            text = "\n".join(p.extract_text() or "" for p in reader.pages)
        except Exception as e:
            return {"error": f"PDF read failed: {e}"}
    else:
        return {"error": "unsupported file type"}
    entities    = detect(text)
    regex_ents  = regex_entities(text)
    all_entities = entities + regex_ents
    masked      = mask(text, all_entities, mode=mode)
    return {
        "filename": file.filename,
        "original": text[:500] + "..." if len(text) > 500 else text,
        "masked":   masked[:500] + "..." if len(masked) > 500 else masked,
        "entities": all_entities,
        "mode":     mode
    }

@app.get("/health")
def health():
    return {"status": "ok"}
