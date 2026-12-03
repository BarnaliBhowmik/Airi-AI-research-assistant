from fastapi.testclient import TestClient

from app.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_research_endpoint_success(monkeypatch):
    def mock_run_research(question):
        return {
            "answer": "IRGAN combines generative and discriminative models.",
            "sources": [
                {
                    "filename": "research_paper.pdf",
                    "page": 5,
                    "similarity": 0.91,
                    "passage": "IRGAN combines generative and discriminative models.",
                }
            ],
        }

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

    data = response.json()

    assert data["question"] == "What is IRGAN?"
    assert "generative and discriminative" in data["answer"]

    assert len(data["sources"]) == 1
    assert data["sources"][0]["filename"] == "research_paper.pdf"
    assert data["sources"][0]["page"] == 5
    assert data["sources"][0]["similarity"] == 0.91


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