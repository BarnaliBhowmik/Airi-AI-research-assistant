
from fastapi.testclient import TestClient

from app.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_research_endpoint_success(monkeypatch):
    def mock_run_research(question):
        return "IRGAN combines generative and discriminative models."

    monkeypatch.setattr(
        "app.api.main.run_research",
        mock_run_research,
    )

    response = client.post(
        "/research/ask",
        json={
            "question": "What is IRGAN?"
        },
    )

    assert response.status_code == 200
    assert response.json()["question"] == "What is IRGAN?"
    assert "generative and discriminative" in response.json()["answer"]


def test_research_endpoint_rejects_short_question():
    response = client.post(
        "/research/ask",
        json={
            "question": "Hi"
        },
    )

    assert response.status_code == 422


def test_research_endpoint_handles_agent_error(monkeypatch):
    def mock_run_research(question):
        raise ValueError("Research question cannot be empty.")

    monkeypatch.setattr(
        "app.api.main.run_research",
        mock_run_research,
    )

    response = client.post(
        "/research/ask",
        json={
            "question": "   "
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Research question cannot be empty."
