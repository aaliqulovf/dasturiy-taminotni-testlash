from playwright.sync_api import Page, expect


def test_muvaffaqiyatli_kirish(page: Page):
    page.goto("/")
    page.get_by_label("Telefon raqam").fill("901234567")
    page.get_by_label("Parol").fill("Hamyon2026")
    page.get_by_role("button", name="Kirish").click()
    expect(page.get_by_role("heading")).to_have_text(
        "Mening hamyonim")


def test_notogri_parol(page: Page):
    page.goto("/")
    page.get_by_label("Telefon raqam").fill("901234567")
    page.get_by_label("Parol").fill("123456")
    page.get_by_role("button", name="Kirish").click()
    expect(page.get_by_role("alert")).to_have_text(
        "Telefon yoki parol noto‘g‘ri")


def test_otkazma(page: Page):
    page.goto("/")
    page.get_by_label("Telefon raqam").fill("901234567")
    page.get_by_label("Parol").fill("Hamyon2026")
    page.get_by_role("button", name="Kirish").click()
    karta = page.get_by_label("Qabul qiluvchi karta")
    karta.fill("8600123412341234")
    page.get_by_label("Summa").fill("100000")
    page.get_by_role("button", name="O‘tkazish").click()
    expect(page.get_by_role("status")).to_have_text(
        "O‘tkazma bajarildi")
    expect(page.get_by_test_id("balans")).to_have_text(
        "399 000")
