from pages import KirishSahifasi, HamyonSahifasi


def test_otkazma_xabari(page):
    kirish = KirishSahifasi(page)
    kirish.och()
    kirish.kir("901234567", "Hamyon2026")
    hamyon = HamyonSahifasi(page)
    hamyon.otkaz("8600123456789012", "100000")
    page.wait_for_timeout(800)
    xabar = hamyon.xabar.inner_text()
    assert xabar == "O‘tkazma bajarildi"
