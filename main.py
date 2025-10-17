import json
import random
from typing import Dict, List
from fastapi import FastAPI, HTTPException
from models import ChatRequest
from difflib import SequenceMatcher

app = FastAPI(title="FastAPI Based Chatbot")

# In-memory chat history
chat_history: List[Dict[str, str]] = []

# Load intents file
def load_intents(file_path: str = "intents.json") -> List[Dict]:
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="intents.json not found")

intents = load_intents()

# --- Core chatbot logic ---
def get_bot_response(request: ChatRequest) -> Dict[str, str]:
    user_message = request.message.lower().strip()
    response = {"intent": "unknown", "response": "Sorry, I didn't understand that.", "confidence": 0.0}

    for intent in intents:
        for pattern in intent["patterns"]:
            score = SequenceMatcher(None, pattern.lower(), user_message.lower()).ratio()
            if score > response["confidence"]:
                response = {
                    "intent": intent["intent"],
                    "response": random.choice(intent["responses"]),
                    "confidence": round(score, 2)
                }

    chat_history.append({
        "user": request.user,
        "message": request.message,
        "response": response["response"]
    })

    return response

# --- Endpoints ---
@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    return get_bot_response(request)

@app.get("/history")
def get_history():
    return chat_history[-10:]

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/train")
def reload_intents():
    """Reload the intents.json file dynamically"""
    global intents
    intents = load_intents()
    return {"status": "intents reloaded"}
