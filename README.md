# 🧠 FastAPI Chatbot

A simple FastAPI-based chatbot that responds to user messages using text similarity matching with predefined intents.

---

## 📦 Requirements

- **Python 3.9+**
- **pip** (Python package manager)

---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/saqiba123/chatbot-using-fastapi.git
   cd chatbot
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv newenv
   newenv\Scripts\activate      # On Windows
   # or
   source newenv/bin/activate   # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn pytest
   ```

4. **Ensure required files exist**
   - `main.py` → main FastAPI app
   - `models.py` → contains `ChatRequest` model
   - `intents.json` → defines chatbot intents and patterns
   - `test_main.py` → contains unit tests

---

## 🚀 Running the API

Start the FastAPI server:
```bash
uvicorn main:app --reload
```

The API will be available at:
```
http://127.0.0.1:8000
```

---

## 🧩 Available Endpoints

| Method | Endpoint | Description |
|--------|-----------|-------------|
| `GET` | `/health` | Check API health |
| `POST` | `/chat` | Send a message to chatbot |
| `GET` | `/history` | Retrieve recent chat history |
| `POST` | `/train` | Reload intents file dynamically |

---

## 🧪 Running Tests

Run all unit tests:
```bash
python test_main.py
```

---

## 🗂 Example Chat Request

**POST** `/chat`

```json
{
  "user": "saqiba",
  "message": "hello there"
}
```

**Response**
```json
{
  "intent": "greeting",
  "response": "Hello! How can I help you today?",
  "confidence": 0.85
}
```
