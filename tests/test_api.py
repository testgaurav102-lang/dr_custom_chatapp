from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_summarize():
    response = client.post(
        "/api/v1/documents/process",
        json={
            "content": "LangGraph is a workflow framework. It helps build agents.",
            "task": "summarize"
        },
    )

    assert response.status_code == 200
    assert "result" in response.json()
