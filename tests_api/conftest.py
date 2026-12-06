import pytest
import requests

URL = "http://localhost:5000/api"


@pytest.fixture
def mijoz():
    s = requests.Session()
    s.post(f"{URL}/kirish", json={
        "telefon": "901234567", "parol": "Hamyon2026"})
    yield s
    s.close()
