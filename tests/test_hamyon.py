import pytest
from playwright.sync_api import expect
from pages import KirishSahifasi, HamyonSahifasi

KARTA = "8600123412341234"


@pytest.fixture
def hamyon(page):
    kirish = KirishSahifasi(page)
    kirish.och()
    kirish.kir("901234567", "Hamyon2026")
    return HamyonSahifasi(page)


def test_otkazma(hamyon):
    hamyon.otkaz(KARTA, 100_000)
    expect(hamyon.xabar).to_have_text(
        "O‘tkazma bajarildi")
    expect(hamyon.balans).to_have_text("399 000")


def test_mablag_yetarli_emas(hamyon):
    hamyon.otkaz(KARTA, 499_000)
    expect(hamyon.xabar).to_have_text(
        "Mablag‘ yetarli emas")
    expect(hamyon.balans).to_have_text("500 000")


def test_notogri_parol(page):
    kirish = KirishSahifasi(page)
    kirish.och()
    kirish.kir("901234567", "123456")
    expect(kirish.xato).to_have_text("Telefon yoki parol noto‘g‘ri")
