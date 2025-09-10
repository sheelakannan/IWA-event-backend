import os
import shutil
import uuid
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse, FileResponse
from utils.document_loader import load_document
from utils.chunker import chunk_text
from utils.vectorstore import VectorStore
from utils.summarizer import groq_summarize
from utils.translator import translate_text
from utils.tts import text_to_speech

app = FastAPI(title="RAG + Groq API Service")

@app.post("/process")
async def process_document(
    file: UploadFile = File(...),
    lang: str = Form("en"),
    with_tts: bool = Form(False),
    model: str = Form("llama3-8b-8192"),
):
    temp_path = f"/tmp/{uuid.uuid4()}_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        text = load_document(temp_path)
        chunks = chunk_text(text)

        vs = VectorStore()
        vs.build(chunks)
        retrieved = vs.query("Summarize this document", top_k=5)
        context = "\n\n".join(retrieved)[:3000]

        summary = groq_summarize(context, model=model)
        translated = summary if lang == "en" else translate_text(summary, lang)

        audio_path = None
        if with_tts:
            audio_path = f"/tmp/{uuid.uuid4()}.mp3"
            text_to_speech(translated, audio_path, lang)

        result = {
            "summary": summary,
            "translated": translated,
            "audio_file": audio_path if with_tts else None,
        }

        if audio_path:
            return FileResponse(audio_path, headers={"X-Summary": summary, "X-Translated": translated})
        else:
            return JSONResponse(result)

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
