
from fastapi.testclient import TestClient
from app.main import app
import json

client = TestClient(app)

def test_predict_missing():
    # missing required fields should return 422 (validation error)
    res = client.post('/predict', json={})
    assert res.status_code in (400, 422)
