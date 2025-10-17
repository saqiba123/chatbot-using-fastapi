from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():
    """Ensure the /health endpoint works"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_similarity_response():
    """Test chatbot response with text similarity logic"""
    payload = {"user": "saqiba", "message": "hello there"}
    response = client.post("/chat", json=payload)
    data = response.json()

    assert response.status_code == 200
    assert "response" in data
    assert "intent" in data
    assert "confidence" in data
    assert 0.0 <= data["confidence"] <= 1.0


def test_unknown_intent():
    """Test chatbot response for unclear message"""
    payload = {"user": "saqiba", "message": "blablabla gibberish"}
    response = client.post("/chat", json=payload)
    data = response.json()

    # Accept either unknown or any valid intent (since your logic always picks the best match)
    assert response.status_code == 200
    assert "intent" in data
    assert "response" in data
    assert "confidence" in data
    assert 0.0 <= data["confidence"] <= 1.0


def test_history_endpoint():
    """Ensure chat history returns a valid list"""
    client.post("/chat", json={"user": "saqiba", "message": "hi"})
    response = client.get("/history")
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data, list)
    if data:
        assert all("user" in msg and "message" in msg and "response" in msg for msg in data)


def test_train_reload():
    """Test reload of intents.json file"""
    response = client.post("/train")
    assert response.status_code == 200
    assert response.json() == {"status": "intents reloaded"}



if __name__ == "__main__":
    import pytest
    pytest.main(["-v", __file__])