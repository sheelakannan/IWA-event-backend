import argparse
import textwrap
from utils.document_loader import load_document
from utils.chunker import chunk_text
from utils.vectorstore import VectorStore
from utils.summarizer import groq_summarize
from utils.translator import translate_text
from utils.tts import text_to_speech

def pipeline_process(file, lang="en", tts_out=None, model="llama3-8b-8192"):
    print(f"[+] Loading document {file}")
    text = load_document(file)
    chunks = chunk_text(text)
    print(f"[+] {len(chunks)} chunks created")

    vs = VectorStore()
    vs.build(chunks)

    retrieved = vs.query("Summarize this document", top_k=5)
    context = "\n\n".join(retrieved)[:3000]

    print("[+] Summarizing with Groq...")
    summary = groq_summarize(context, model=model)

    print(f"[+] Translating summary to {lang}...")
    translated = summary if lang == "en" else translate_text(summary, lang)

    tts_path = None
    if tts_out:
        print("[+] Generating audio...")
        tts_path = text_to_speech(translated, tts_out, lang)

    return {"summary": summary, "translated": translated, "tts_path": tts_path, "chunks": retrieved}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--lang", default="en")
    parser.add_argument("--tts", default=None)
    parser.add_argument("--model", default="llama3-8b-8192")
    args = parser.parse_args()

    res = pipeline_process(args.file, lang=args.lang, tts_out=args.tts, model=args.model)

    print("\n=== Summary ===")
    print(textwrap.fill(res["summary"], width=100))
    print("\n=== Translated ===")
    print(textwrap.fill(res["translated"], width=100))
    if res["tts_path"]:
        print(f"\nAudio saved at {res['tts_path']}")

if __name__ == "__main__":
    main()
