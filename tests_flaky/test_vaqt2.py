from playwright.sync_api import expect
from pages import KirishSahifasi, HamyonSahifasi


def test_otkazma_xabari(page):
    kirish = KirishSahifasi(page)
    kirish.och()
    kirish.kir("901234567", "Hamyon2026")
    hamyon = HamyonSahifasi(page)
    hamyon.otkaz("8600123456789012", "100000")
    expect(hamyon.xabar).to_have_text("O‘tkazma bajarildi")
