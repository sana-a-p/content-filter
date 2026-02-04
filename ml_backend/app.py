from fastapi import FastAPI
from services.transcript_service import fetch_transcript
from models.bert_encoder import encode_text
from models.text_classifier import predict

app = FastAPI()

@app.get("/analyze/{video_id}")
def analyze_video(video_id: str):
    text = fetch_transcript(video_id)

    if not text:
        return {"status": "NO_CAPTIONS"}

    embedding = encode_text(text)
    label = predict(embedding)

    return {
        "status": "OK",
        "label": label
    }
    
