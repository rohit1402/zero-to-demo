def test_stream(client):
    with client.stream("POST", "/api/ai/stream", json={"messages": [{"role": "user", "content": "hi there"}]}) as r:
        text = "".join(r.iter_text())
    assert "[DONE]" in text and "delta" in text


def test_search_and_ask(client):
    hits = client.get("/api/ai/search", params={"q": "freeze clock"}).json()
    assert hits[0]["title"] == "Freeze rule"
    client.post("/api/ai/ingest", json=[{"title": "Pizza", "body": "pizza oven heat dough"}])
    assert client.get("/api/ai/search", params={"q": "pizza dough"}).json()[0]["title"] == "Pizza"
    body = client.post("/api/ai/ask", json={"question": "what is the freeze rule"}).json()
    assert body["sources"] and body["provider"] == "mock"
