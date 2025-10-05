from fastapi import FastAPI
from pydantic import BaseModel
from model import predict_sentiment

app = FastAPI(title="Sentiment Analysis API")

class TextInput(BaseModel):
    text: str

@app.post("/predict")
def predict(input_data: TextInput):
    return predict_sentiment(input_data.text)
