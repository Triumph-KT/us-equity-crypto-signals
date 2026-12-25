# A tool that sends requests to your app without starting a server
from fastapi.testclient import TestClient

# The application we've created in api/main.py
from api.main import app

# pytest runs any function whose name starts with test_
def test_health():
    # Request the same address our current stub page asks for
    response = TestClient(app).get("/api/health")

    # assert means "this must be true, or the test fails"
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
