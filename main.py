from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Webhook verification prototype is running"}
    
@app.post("/webhook")
def receive_webhook():
    return {"message": "Webhook received successfully"}
