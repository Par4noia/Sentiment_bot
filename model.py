import os
from dotenv import load_dotenv
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline

# Загружаем переменные из .env
load_dotenv()

MODEL_NAME = os.getenv("MODEL", "cointegrated/rubert-tiny-sentiment-balanced")
TASK = os.getenv("TASK", "sentiment-analysis")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

sentiment_pipeline = pipeline(
    TASK,
    model=model,
    tokenizer=tokenizer
)

def predict_sentiment(text: str) -> dict:
    result = sentiment_pipeline(text)[0]
    return {"label": result["label"], "score": round(result["score"], 3)}
