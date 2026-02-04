from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.transcript_service import fetch_transcript
from models.bert_encoder import encode_text
from models.text_classifier import predict
from services.text_intervention import mask_unwanted_words

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/analyze/{video_id}")
def analyze_video(video_id: str):
    text = fetch_transcript(video_id)

    if not text.strip():
        return {"status": "NO_CAPTIONS"}

    embedding = encode_text(text)
    label = predict(embedding)

    # 🔹 TEXT INTERVENTION HERE
    masked_text = mask_unwanted_words(text, label)

    return {
        "status": "OK",
        "label": label,
        "masked_preview": masked_text[:500]  # limit size for UI
    }
