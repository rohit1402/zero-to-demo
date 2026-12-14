def test_health(client):
    body = client.get("/api/health").json()
    assert body["status"] == "ok"
    assert body["backend"] == "fastapi"
    assert body["llm_provider"] == "mock"


def test_items_seeded_and_create(client):
    assert len(client.get("/api/items").json()) >= 3
    created = client.post("/api/items", json={"title": "New"}).json()
    assert created["title"] == "New"
    assert client.get(f"/api/items/{created['id']}").status_code == 200
    assert client.get("/api/items/99999").status_code == 404


def test_ai_chat_mock(client):
    body = client.post("/api/ai/chat", json={"messages": [{"role": "user", "content": "hi"}]}).json()
    assert body == {"reply": "[mock] You said: hi", "provider": "mock"}
