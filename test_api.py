import pytest
import requests
from conftest import URL


def test_kirish_notogri_parol():
    javob = requests.post(f"{URL}/kirish", json={
        "telefon": "901234567", "parol": "12345"})
    assert javob.status_code == 401
    assert "xato" in javob.json()


def test_balans_kirmasdan():
    javob = requests.get(f"{URL}/balans")
    assert javob.status_code == 401


def test_balans(mijoz):
    javob = mijoz.get(f"{URL}/balans")
    assert javob.status_code == 200
    assert "json" in javob.headers["Content-Type"]
    assert javob.json() == {"balans": 500_000}


def test_otkazma(mijoz):
    javob = mijoz.post(f"{URL}/otkazma",
                       json={"summa": 100_000})
    assert javob.status_code == 200
    assert javob.json()["balans"] == 399_000
    qayta = mijoz.get(f"{URL}/balans").json()
    assert qayta["balans"] == 399_000


def test_mablag_yetarli_emas(mijoz):
    javob = mijoz.post(f"{URL}/otkazma",
                       json={"summa": 500_000})
    assert javob.status_code == 400
    xato = "Mablag‘ yetarli emas"
    assert javob.json() == {"xato": xato}


@pytest.mark.parametrize("summa", [
    "yuz ming", -1000, 0, None, "", 1.5])
def test_notogri_summa(mijoz, summa):
    javob = mijoz.post(f"{URL}/otkazma",
                       json={"summa": summa})
    assert javob.status_code == 400
