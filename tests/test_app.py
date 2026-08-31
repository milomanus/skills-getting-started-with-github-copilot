from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_signup_rejects_duplicate_email():
    response = client.post("/activities/Chess Club/signup?email=michael@mergington.edu")
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"


def test_unregister_removes_participant():
    response = client.delete("/activities/Chess Club/participants?email=daniel@mergington.edu")
    assert response.status_code == 200
    assert "daniel@mergington.edu" not in client.get("/activities").json()["Chess Club"]["participants"]
