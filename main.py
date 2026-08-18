import hmac
import hashlib
import os
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException, status
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "my_super_secret_key_123")

class WebhookPayload(BaseModel):
    event: str
    order_id: str

@app.get("/")
def home():
    return {"message": "Webhook verification prototype is running"}

@app.post("/webhook")
def receive_webhook(
    payload: WebhookPayload,
    x_signature: str = Header(None)
):
    if not x_signature:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing X-Signature header"
        )

    raw_body = payload.model_dump_json().encode('utf-8')
    
    expected_signature = hmac.new(
        WEBHOOK_SECRET.encode('utf-8'),
        raw_body,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(x_signature, expected_signature):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid webhook signature"
        )

    return {
        "message": "Webhook received and verified successfully",
        "payload": payload
    }