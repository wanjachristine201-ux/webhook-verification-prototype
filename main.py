from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class WebhookPayload(BaseModel):
    event: str
    order_id: str


@app.get("/")
def home():
    return {"message": "Webhook verification prototype is running"}


@app.post("/webhook")
def receive_webhook(payload: WebhookPayload):
    return {
        "message": "Webhook received successfully",
        "payload": payload
    }