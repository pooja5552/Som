from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import os

app = FastAPI()

API_KEY = os.getenv("soul90864321")

class AttackRequest(BaseModel):
    ip: str
    port: int
    duration: int

@app.get("/")
def home():
    return {"message": "API running"}

@app.get("/api/v1/health")
def health():
    return {"success": True, "status": "ok"}

@app.post("/api/v1/attack")
def attack(data: AttackRequest, x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    return {
        "success": True,
        "ip": data.ip,
        "port": data.port,
        "duration": data.duration
    }